"""
Core DOC file reader — loading, parsing, property resolution, Markdown iteration.
"""

import struct
from io import BytesIO
from pathlib import Path
from typing import Union, BinaryIO

import olefile

from aspose.words_foss.doc_reader.constants import (
    IDX_CLX,
    IDX_DOP,
    IDX_DGGINFO,
    IDX_PLCFBTECHPX,
    IDX_PLCFBTEPAPX,
    IDX_PLCFSED,
    IDX_PLCFBKF,
    IDX_PLCFBKL,
    IDX_PLCFHDD,
    IDX_PLCFTXBXTXT,
    IDX_PLFLFO,
    IDX_PLFLST,
    IDX_PLCSPAHDR,
    IDX_PLCSPAMOM,
    IDX_STSHF,
    IDX_STTBFBKMK,
    IDX_STTBFFFN,
)
from aspose.words_foss.doc_reader.bookmarks import BookmarkMarks, BookmarkRange, parse_bookmarks
from aspose.words_foss.doc_reader.fib import FibData, parse_fib, get_fc_lcb
from aspose.words_foss.doc_reader.fonts import parse_font_table
from aspose.words_foss.doc_reader.images import (
    BlipInfo,
    ChildAnchorInfo,
    GroupShapeInfo,
    ShapeAnchor,
    ShapeCropInfo,
    ShapeLineProps,
    parse_blip_store,
    parse_escher_child_positions,
    parse_plc_spa,
    parse_plcf_txbx_txt,
    parse_shape_blip_map,
    parse_shape_crop_map,
    parse_shape_line_map,
    parse_shape_textbox_insets,
    parse_shape_txid_map,
)
from aspose.words_foss.doc_reader.lists import FossListDef, parse_list_defs, parse_lfo_map
from aspose.words_foss.doc_reader.properties import (
    CharProps,
    ParaProps,
    char_ranges_to_cp,
    paragraph_ranges_to_cp,
    parse_chpx_fkp,
    parse_papx_fkp,
    parse_sepx_sprms,
)
from aspose.words_foss.doc_reader.styles import StyleData, parse_stsh_full
from aspose.words_foss.doc_reader.text import NO_CLX_TEXT_FC, extract_text_via_piece_table


class DocFileReaderCore:
    """
    Core reader for Word 97-2003 (.doc) files.

    Loads the OLE2 container, parses binary structures, and provides
    property resolution and Markdown-oriented iteration.
    """

    def __init__(self):
        self._text: str = ""
        self._para_props: list[tuple[int, int, ParaProps]] = []
        self._char_props: list[tuple[int, int, CharProps]] = []
        self._styles: dict[int, str] = {}
        self._style_data: dict[int, StyleData] = {}
        self._fonts: dict[int, str] = {}
        self._dop: bytes = b""
        self._default_font_index: int = 0
        self._list_defs: dict[int, FossListDef] = {}
        self._lfo_map: dict[int, int] = {}
        # Piece table: per-piece (cp_start, cp_end, fc_start, f_compressed); fc_start is the byte offset of
        # the piece's text in the WordDocument stream (1 byte per character when compressed, else 2).
        self._pieces: list[tuple[int, int, int, bool]] = []
        self._ccp_text: int = 0
        self._ccp_ftn: int = 0
        self._ccp_hdd: int = 0
        self._ccp_txbx: int = 0
        self._section_props: list[dict] = []
        self._section_cps: list[int] = []  # CP boundaries between sections
        self._hdd_cps: list[int] = []
        # OfficeArt image data
        self._blips: list[BlipInfo] = []
        self._shape_blip_map: dict[int, int] = {}
        self._shape_crop_map: dict[int, ShapeCropInfo] = {}
        self._shape_line_map: dict[int, ShapeLineProps] = {}
        self._shape_textbox_insets: dict[int, tuple[int, int, int, int]] = {}
        self._body_shape_anchors: list[ShapeAnchor] = []
        self._hdr_shape_anchors: list[ShapeAnchor] = []
        self._wd_bytes: bytes = b""
        self._table_bytes: bytes = b""
        self._data_stream_bytes: bytes = b""
        # FTXBXS: shape ID → (cp_start, cp_end) in textbox text stream
        self._textbox_stories: dict[int, tuple[int, int]] = {}
        # Escher child shape positions and group coordinate systems
        self._child_anchors: dict[int, ChildAnchorInfo] = {}
        self._group_info: dict[int, GroupShapeInfo] = {}
        self._child_to_parent: dict[int, int] = {}  # child spid → group spid
        # FOpt txid: shape ID → textbox story index (0-based)
        self._shape_txid_map: dict[int, int] = {}
        # Bookmarks (SttbfBkmk + PlcfBkf + PlcfBkl) in document CPs.
        self._bookmarks: list[BookmarkRange] = []
        # Their LDM markers still to be placed while the body is built.
        self._bookmark_marks = BookmarkMarks()

    def load_file(self, filepath: Union[str, Path]) -> None:
        """Load .doc from file path."""
        ole = olefile.OleFileIO(str(filepath))
        try:
            self._load_from_ole(ole)
        finally:
            ole.close()

    def load_stream(self, stream: BinaryIO) -> None:
        """Load .doc from stream."""
        ole = olefile.OleFileIO(stream)
        try:
            self._load_from_ole(ole)
        finally:
            ole.close()

    def load_bytes(self, data: bytes) -> None:
        """Load .doc from bytes."""
        ole = olefile.OleFileIO(BytesIO(data))
        try:
            self._load_from_ole(ole)
        finally:
            ole.close()

    def _load_from_ole(self, ole: olefile.OleFileIO) -> None:
        """Parse the OLE2 container and extract document data."""
        wd = ole.openstream("WordDocument").read()
        fib = parse_fib(wd)

        table_name = "1Table" if fib.f_which_tbl_stm else "0Table"
        table = ole.openstream(table_name).read()

        # Extract text
        self._text = extract_text_via_piece_table(wd, table, fib)
        self._ccp_text = fib.ccp_text
        self._ccp_ftn = fib.ccp_ftn
        self._ccp_hdd = fib.ccp_hdd
        self._ccp_txbx = fib.ccp_txbx

        # The pieces that map the FCs of the FKP pages to the text
        fc_clx, lcb_clx = get_fc_lcb(wd, fib, IDX_CLX)
        if lcb_clx > 0:
            self._pieces = self._parse_piece_table(table[fc_clx : fc_clx + lcb_clx])
        else:
            # One piece, as ``extract_text_via_piece_table`` reads the text then.
            self._pieces = [(0, len(self._text), NO_CLX_TEXT_FC, False)]

        # Parse styles (full parse with UPX property data)
        fc_stsh, lcb_stsh = get_fc_lcb(wd, fib, IDX_STSHF)
        self._styles, self._style_data, self._default_font_index = parse_stsh_full(
            table, fc_stsh, lcb_stsh
        )

        # Parse font table
        fc_ffn, lcb_ffn = get_fc_lcb(wd, fib, IDX_STTBFFFN)
        self._fonts = parse_font_table(table, fc_ffn, lcb_ffn)

        # Document properties (compatibility options)
        fc_dop, lcb_dop = get_fc_lcb(wd, fib, IDX_DOP)
        self._dop = table[fc_dop : fc_dop + lcb_dop]

        # Load Data stream first — PAPX may reference it via sprmPHugePapx.
        if ole.exists("Data"):
            self._data_stream_bytes = ole.openstream("Data").read()

        # Parse paragraph properties
        self._para_props = self._collect_papx(wd, table, fib)

        # Parse character properties
        self._char_props = self._collect_chpx(wd, table, fib)

        # Parse list definitions
        fc_lst, lcb_lst = get_fc_lcb(wd, fib, IDX_PLFLST)
        self._list_defs = parse_list_defs(table, fc_lst, lcb_lst)

        fc_lfo, lcb_lfo = get_fc_lcb(wd, fib, IDX_PLFLFO)
        self._lfo_map = parse_lfo_map(table, fc_lfo, lcb_lfo)

        # Parse section properties (page setup)
        fc_sed, lcb_sed = get_fc_lcb(wd, fib, IDX_PLCFSED)
        self._section_props, self._section_cps = self._parse_plcf_sed(wd, table, fc_sed, lcb_sed)

        self._bookmarks = parse_bookmarks(
            table,
            *get_fc_lcb(wd, fib, IDX_STTBFBKMK),
            *get_fc_lcb(wd, fib, IDX_PLCFBKF),
            *get_fc_lcb(wd, fib, IDX_PLCFBKL),
        )

        # Parse header/footer CP positions
        fc_hdd, lcb_hdd = get_fc_lcb(wd, fib, IDX_PLCFHDD)
        if lcb_hdd > 0:
            hdd_data = table[fc_hdd : fc_hdd + lcb_hdd]
            n_cp = lcb_hdd // 4
            self._hdd_cps = [struct.unpack_from("<I", hdd_data, i * 4)[0] for i in range(n_cp)]

        # Parse OfficeArt images and shapes
        self._wd_bytes = wd
        self._table_bytes = table
        fc_dgg, lcb_dgg = get_fc_lcb(wd, fib, IDX_DGGINFO)
        if lcb_dgg > 0:
            self._blips = parse_blip_store(table, wd, fc_dgg, lcb_dgg)
            self._shape_blip_map = parse_shape_blip_map(table, fc_dgg, lcb_dgg)
            self._shape_crop_map = parse_shape_crop_map(table, fc_dgg, lcb_dgg)
            self._shape_line_map = parse_shape_line_map(table, fc_dgg, lcb_dgg)
            self._shape_textbox_insets = parse_shape_textbox_insets(table, fc_dgg, lcb_dgg)
            ca, gi, ctp = parse_escher_child_positions(table, fc_dgg, lcb_dgg)
            self._child_anchors = ca
            self._group_info = gi
            self._child_to_parent = ctp
            self._shape_txid_map = parse_shape_txid_map(table, fc_dgg, lcb_dgg)

        fc_spa, lcb_spa = get_fc_lcb(wd, fib, IDX_PLCSPAMOM)
        self._body_shape_anchors = parse_plc_spa(table, fc_spa, lcb_spa)

        fc_spa_h, lcb_spa_h = get_fc_lcb(wd, fib, IDX_PLCSPAHDR)
        self._hdr_shape_anchors = parse_plc_spa(table, fc_spa_h, lcb_spa_h)

        # Parse textbox story → shape mapping (FTXBXS)
        fc_txbx, lcb_txbx = get_fc_lcb(wd, fib, IDX_PLCFTXBXTXT)
        if lcb_txbx > 0:
            self._textbox_stories = parse_plcf_txbx_txt(table, fc_txbx, lcb_txbx)

    @staticmethod
    def _parse_plcf_sed(
        wd: bytes, table: bytes, fc_sed: int, lcb_sed: int
    ) -> tuple[list[dict], list[int]]:
        """Parse PlcfSed and SEPX records to extract section properties and CPs."""
        if lcb_sed == 0:
            return [], []

        sed_data = table[fc_sed : fc_sed + lcb_sed]
        n = (lcb_sed - 4) // 16
        if n <= 0:
            return [], []

        # Read CP boundaries (n+1 uint32 values)
        cps: list[int] = []
        for i in range(n + 1):
            cps.append(struct.unpack_from("<I", sed_data, i * 4)[0])

        sections: list[dict] = []
        sed_start = (n + 1) * 4
        for i in range(n):
            off = sed_start + i * 12
            fc_sepx = struct.unpack_from("<I", sed_data, off + 2)[0]
            props: dict = {}

            if fc_sepx > 0 and fc_sepx != 0xFFFFFFFF and fc_sepx + 2 <= len(wd):
                cb = struct.unpack_from("<H", wd, fc_sepx)[0]
                if cb > 0 and fc_sepx + 2 + cb <= len(wd):
                    sepx = wd[fc_sepx + 2 : fc_sepx + 2 + cb]
                    props = parse_sepx_sprms(sepx)

            sections.append(props)

        return sections, cps

    @staticmethod
    def _parse_piece_table(clx: bytes) -> list[tuple[int, int, int, bool]]:
        """Return per-piece (cp_start, cp_end, fc_real, f_compressed) tuples.

        DOC text can split across pieces with mixed compression — Word
        sometimes packs Hebrew/Asian runs as UTF-16 next to ASCII runs
        in cp1252.  PAPX FCs reference the byte stream, so converting
        an FC to a CP needs the right piece's compression flag, not a
        global "is_compressed".
        """
        pos = 0
        while pos < len(clx):
            clxt = clx[pos]
            if clxt == 0x02:
                pos += 1
                pcdt_size = struct.unpack_from("<I", clx, pos)[0]
                pos += 4
                pt = clx[pos : pos + pcdt_size]
                n = (pcdt_size - 4) // 12
                if n <= 0:
                    return []
                cps = [struct.unpack_from("<I", pt, i * 4)[0] for i in range(n + 1)]
                pieces: list[tuple[int, int, int, bool]] = []
                for i in range(n):
                    pcd_start = (n + 1) * 4 + i * 8
                    fc_val = struct.unpack_from("<I", pt, pcd_start + 2)[0]
                    f_compressed = bool(fc_val & 0x40000000)
                    fc_real = fc_val & 0x3FFFFFFF
                    if f_compressed:
                        fc_real //= 2
                    pieces.append((cps[i], cps[i + 1], fc_real, f_compressed))
                return pieces
            elif clxt == 0x01:
                pos += 1
                cb = struct.unpack_from("<H", clx, pos)[0]
                pos += 2 + cb
            else:
                pos += 1
        return []

    def _collect_papx(
        self, wd: bytes, table: bytes, fib: FibData
    ) -> list[tuple[int, int, ParaProps]]:
        """Collect all paragraph properties from PAPX FKP pages."""
        fc_papx, lcb_papx = get_fc_lcb(wd, fib, IDX_PLCFBTEPAPX)
        if lcb_papx == 0:
            return []

        papx_data = table[fc_papx : fc_papx + lcb_papx]
        n = (lcb_papx - 4) // 8
        if n <= 0:
            return []

        all_props: list[tuple[int, int, ParaProps]] = []

        for i in range(n):
            bte_offset = (n + 1) * 4 + i * 4
            pn = struct.unpack_from("<I", papx_data, bte_offset)[0]
            all_props.extend(
                parse_papx_fkp(
                    wd,
                    pn,
                    self._data_stream_bytes,
                )
            )

        return paragraph_ranges_to_cp(all_props, self._pieces)

    def _collect_chpx(
        self, wd: bytes, table: bytes, fib: FibData
    ) -> list[tuple[int, int, CharProps]]:
        """Collect all character properties from CHPX FKP pages."""
        fc_chpx, lcb_chpx = get_fc_lcb(wd, fib, IDX_PLCFBTECHPX)
        if lcb_chpx == 0:
            return []

        chpx_data = table[fc_chpx : fc_chpx + lcb_chpx]
        n = (lcb_chpx - 4) // 8
        if n <= 0:
            return []

        all_props: list[tuple[int, int, CharProps]] = []

        for i in range(n):
            bte_offset = (n + 1) * 4 + i * 4
            pn = struct.unpack_from("<I", chpx_data, bte_offset)[0]
            all_props.extend(parse_chpx_fkp(wd, pn))

        return char_ranges_to_cp(all_props, self._pieces)

    def _get_para_props_at(self, char_pos: int) -> ParaProps:
        """Find paragraph properties for a character position."""
        for start, end, props in self._para_props:
            if start <= char_pos < end:
                self._inherit_style_list(props)
                return props
        return ParaProps()

    def _inherit_style_list(self, props: ParaProps) -> None:
        """Take the list (ilfo/ilvl) from the paragraph style chain unless the paragraph sets it itself.

        Word links numbering to styles ("List Bullet", "List Number", headings): the style's PAPX carries
        sprmPIlfo/sprmPIlvl and the paragraphs only reference the style. A direct sprmPIlfo of 0 still means
        "no list". Resolved once per ParaProps (they are shared by all lookups of that paragraph).
        """
        if getattr(props, "_list_inherited", False):
            return
        props._list_inherited = True
        missing = {"ilfo", "ilvl"} - props._set_fields
        if not missing:
            return
        style_pp = self._resolve_para_props(props.istd)
        if "ilfo" in missing:
            props.ilfo = style_pp.ilfo
        if "ilvl" in missing:
            props.ilvl = style_pp.ilvl

    def _get_char_props_in_range(self, start: int, end: int) -> list[tuple[int, int, CharProps]]:
        """Get all character property ranges overlapping [start, end)."""
        result = []
        for cs, ce, cp in self._char_props:
            if ce <= start:
                continue
            if cs >= end:
                break
            result.append((max(cs, start), min(ce, end), cp))
        return result

    def _resolve_para_props(self, istd: int) -> ParaProps:
        """Resolve paragraph properties by walking the style chain."""
        result = ParaProps()
        chain = self._get_style_chain(istd)
        for sd in reversed(chain):
            for field in sd.para_props_set:
                setattr(result, field, getattr(sd.para_props, field))
                if field == "line_spacing":
                    result.line_spacing_rule = sd.para_props.line_spacing_rule
                elif field == "borders":
                    # Walk the four-slot border list in parallel; preserve
                    # base-style borders for slots the derived style left
                    # at None (matches Word's per-side border merge).
                    for i, b in enumerate(sd.para_props.borders):
                        if b is not None:
                            result.borders[i] = b
        return result

    def _resolve_char_props(self, istd: int) -> CharProps:
        """Resolve character properties by walking the style chain."""
        result = CharProps()
        chain = self._get_style_chain(istd)
        for sd in reversed(chain):
            for field in sd.char_props_set:
                setattr(result, field, getattr(sd.char_props, field))
                if field == "superscript":
                    result.subscript = sd.char_props.subscript
        return result

    def _get_style_chain(self, istd: int) -> list[StyleData]:
        """Walk the style base chain and return list from derived to base."""
        chain: list[StyleData] = []
        visited: set[int] = set()
        current = istd
        while current in self._style_data and current not in visited:
            visited.add(current)
            sd = self._style_data[current]
            chain.append(sd)
            if sd.istd_base == 0x0FFF:
                break
            current = sd.istd_base
        return chain

    def _merge_char_props(
        self, style_cp: CharProps, direct_cp: CharProps, direct_sprms: set[str]
    ) -> CharProps:
        """Merge direct character properties over style-resolved ones.

        Toggle SPRMs (operand 0x81) must be re-applied against the *style*
        value rather than using the CHPX result which was computed from
        defaults.  E.g. a style with bold=True and a toggle SPRM yields
        bold=False, not bold=True.
        """
        result = CharProps()
        for field in (
            "bold",
            "italic",
            "underline",
            "strikethrough",
            "font_index",
            "font_size",
            "color",
            "highlight_color",
            "superscript",
            "subscript",
            "all_caps",
            "small_caps",
            "hidden",
            "emboss",
            "engrave",
            "outline",
            "shadow",
            "kerning",
            "style_index",
            "bold_bi",
            "italic_bi",
            "no_proofing",
            "font_index_far_east",
            "locale_id",
            "locale_id_bi",
            "locale_id_far_east",
        ):
            setattr(result, field, getattr(style_cp, field))
        for field in direct_sprms:
            if field in direct_cp._toggle_fields:
                # Toggle SPRM: flip the style's value instead of
                # blindly copying the CHPX value.
                style_val = getattr(style_cp, field)
                setattr(result, field, not style_val)
            else:
                setattr(result, field, getattr(direct_cp, field))
            if field == "superscript":
                result.subscript = direct_cp.subscript
        return result

