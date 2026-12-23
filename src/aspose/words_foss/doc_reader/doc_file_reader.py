"""
LDM builder for DOC files — extends DocFileReaderCore with to_light_document().
"""

import struct
from typing import Optional

# -- unit conversion constants ------------------------------------------------
_PT_PER_INCH = 72.0
_MM_PER_INCH = 25.4
_PT_TO_MM = _MM_PER_INCH / _PT_PER_INCH  # 1 pt ≈ 0.3528 mm
_EMU_PER_MM = 36000  # 1 mm = 36000 English Metric Units

# -- Word default page dimensions (points) ------------------------------------
_DEFAULT_PAGE_WIDTH_PT = 612.0  # US Letter width (8.5 in)
_DEFAULT_PAGE_HEIGHT_PT = 792.0  # US Letter height (11 in)
_DEFAULT_MARGIN_PT = 72.0  # 1 inch
_DEFAULT_HEADER_FOOTER_DIST_PT = 36.0  # 0.5 inch

# Paper size detection: (width_pt, height_pt, paper_size_id)
_LETTER_WIDTH_PT = 612.0
_LETTER_HEIGHT_PT = 792.0
_A4_WIDTH_PT = 595.28
_A4_HEIGHT_PT = 841.89

# -- default font size --------------------------------------------------------
_DEFAULT_FONT_SIZE_PT = 10.0

# -- list-paragraph defaults --------------------------------------------------
# Word's default bullet/number list uses 36pt left-indent per level and a
# 18pt hanging first-line indent — the same defaults Aspose.Words returns
# from a paragraph's ``paragraph_format`` when the PAPX has no explicit
# indent SPRMs but the paragraph is part of a list.
_LIST_DEFAULT_LEVEL_INDENT_PT = 36.0
_LIST_DEFAULT_HANGING_PT = 18.0


from aspose.words_foss.doc_reader.constants import (
    DOP_FLAG_DONT_USE_HTML_AUTO_SPACING,
    DOP_FLAG_FACING_PAGES,
    DOP_FLAG_SPLIT_PG_BREAK_AND_PARA_MARK,
    ESCHER_BLIP_JPEG,
    ESCHER_BLIP_JPEG2,
    MM_SHAPE,
    MM_SHAPEFILE,
    REL_H_MARGIN,
    REL_V_MARGIN,
    REL_V_PAGE,
    SPA_BX_PAGE,
    SPA_BX_TO_REL_H,
    SPA_BY_PAGE,
    SPA_BY_PARAGRAPH,
    SPA_BY_TO_REL_V,
    is_raster_blip,
)
from aspose.words_foss.doc_reader.bookmarks import BookmarkMarks
from aspose.words_foss.doc_reader.doc_file_reader_core import DocFileReaderCore
from aspose.words_foss.doc_reader.images import ShapeAnchor
from aspose.words_foss.doc_reader.properties import CharProps, ParaProps
from aspose.words_foss.doc_reader.table_builder import DOC_PARA_BORDER_SLOTS, DocTableBuilderMixin, ldm_borders
from aspose.words_foss.doc_reader.text import (
    COLUMN_BREAK, LINE_BREAK, clean_control_chars, evaluate_fields, has_page_number_field,
)
from aspose.words_foss.model.style_identifiers import (
    IDENTIFIER_TO_STYLE_ID,
    resolve_style_identifier,
)
from aspose.words_foss.model.wrap_type import FossWrapType
from aspose.words_foss.model.enums import FossImageType, FossNumberStyle, FossParagraphAlignment, FossSectionStart, FossStyleType
from aspose.words_foss import light_document_model as ldm

# Field characters in the text stream (MS-DOC 2.8.25 PlcFld / 2.9.71 FldCh: 0x13 begin, 0x14 separator,
# 0x15 end) and the LDM node each one becomes.
_FIELD_NODES = {"\x13": ldm.FossFieldStart, "\x14": ldm.FossFieldSeparator, "\x15": ldm.FossFieldEnd}
# Frame SPRMs (MS-DOC 2.6.2) → FossFrameFormat, with the enum values the DOCX reader gives ``w:framePr``.
_TWIPS_PER_PT = 20.0
_FRAME_FIELDS = (
    "frame_pc_vert", "frame_pc_horz", "frame_dxa_abs", "frame_dya_abs", "frame_dxa_width",
    "frame_height_abs", "frame_dxa_from_text", "frame_dya_from_text", "frame_wrap", "frame_locked",
)
# PositionCodeOperand pcHorz (0 column, 1 margin, 2 page) → RelativeHorizontalPosition as for hAnchor
# text / margin / page.
_PC_HORZ_TO_REL_H = {0: 3, 1: 0, 2: 1}
# pcVert (0 margin, 1 page, 2 paragraph) → RelativeVerticalPosition as for vAnchor margin / page / text.
_PC_VERT_TO_REL_V = {0: 0, 1: 1, 2: 2}
# XAS / YAS alignment codes (MS-DOC 2.9.355 XAS, 2.9.356 YAS) → Horizontal / VerticalAlignment
# (center, right|bottom, inside, outside; top for YAS).  XAS 0 ("left") is position 0, the same place.
_XAS_ALIGNMENT = {-4: 2, -8: 3, -12: 4, -16: 5}
_YAS_ALIGNMENT = {-4: 1, -8: 2, -12: 3, -16: 4, -20: 5}
# WHeightAbs (MS-DOC 2.9.346): dyaHeight in bits 0-14 (0 = auto), fMinHeight in bit 15 (at least, else exact).
_WHEIGHTABS_HEIGHT_MASK = 0x7FFF
_WHEIGHTABS_MIN_HEIGHT = 0x8000
_HEIGHT_RULE_EXACTLY, _HEIGHT_RULE_AUTO = 1, 2
# Wr (MS-DOC sprmPWr): 0 default (OOXML wrap "auto" = around), 1 notBeside, 2 around, 3 none, 4 tight,
# 5 through → WrapType as the DOCX reader maps those tokens.
_WR_TO_WRAP_TYPE = {0: 2, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5}
# StdfBase.stk (MS-DOC) → style type.
_STK_TO_STYLE_TYPE = {
    1: FossStyleType.PARAGRAPH, 2: FossStyleType.CHARACTER, 3: FossStyleType.TABLE, 4: FossStyleType.LIST,
}
# CharProps fields whose LDM font attribute has another name (the others have the same name).
_CHAR_PROP_FONT_ATTRS = {
    "strikethrough": ("strike_through",),
    "superscript": ("superscript", "subscript"),
    "font_index": ("name",),
    "font_index_far_east": ("name_far_east",),
    "font_size": ("size",),
}
# PlcfHdd (MS-DOC Plcfhdd): 6 footnote / endnote separator stories, then 6 stories per section in this order.
_HDD_SEPARATOR_STORIES = 6
_HDD_SECTION_STORIES = (
    ldm.HF_HEADER_EVEN, ldm.HF_HEADER_PRIMARY, ldm.HF_FOOTER_EVEN,
    ldm.HF_FOOTER_PRIMARY, ldm.HF_HEADER_FIRST, ldm.HF_FOOTER_FIRST,
)
# Run text cleanup in body paragraphs: a page break (0x0C) inside a paragraph stays "\f" in its run, as the
# DOCX reader keeps ``<w:br w:type="page"/>`` (the writers break the page there).
_BODY_RUN_TEXT = {**LINE_BREAK, **COLUMN_BREAK}
# ... in headers / footers and text boxes it is dropped.
_NOT_RUN_TEXT = {0x0C: None, **LINE_BREAK, **COLUMN_BREAK}


class DocFileReader(DocTableBuilderMixin, DocFileReaderCore):
    """Full DOC reader with LDM (Light Document Model) building capability."""

    def to_light_document(self) -> ldm.FossDocument:
        doc = ldm.FossDocument()
        doc.compatibility_options = self._build_compatibility_options()
        doc.styles = self._build_ldm_styles()
        doc.lists = self._build_ldm_lists()

        body_children = self._build_ldm_body_children()

        if self._ccp_txbx > 0:
            self._inject_textbox_content(body_children)

        if len(self._section_props) > 1 and len(self._section_cps) > 1:
            doc.sections = self._split_into_sections(body_children)
        else:
            sec = ldm.FossSection()
            sec.page_setup = self._build_ldm_page_setup(0)
            sec.body = ldm.FossBody(children=body_children)
            doc.sections = [sec]

        for sec, sec_stories in zip(doc.sections, self._build_ldm_headers_footers()):
            sec.headers_footers.extend(sec_stories)
        return doc

    def _split_into_sections(self, body_children: list) -> list[ldm.FossSection]:
        """Split body children into sections based on section boundary CPs."""
        sections: list[ldm.FossSection] = []
        n_sections = len(self._section_props)

        # Build CP→paragraph index mapping from the child paragraphs' CPs.
        child_cp_starts: list[int] = []
        for child in body_children:
            cp = getattr(child, "_cp_start", -1)
            child_cp_starts.append(cp)

        sec_boundaries = self._section_cps[1:]  # skip CP[0]=0

        child_idx = 0
        for sec_i in range(n_sections):
            sec = ldm.FossSection()
            sec.page_setup = self._build_ldm_page_setup(sec_i)
            sec_children: list = []

            if sec_i < len(sec_boundaries):
                boundary_cp = sec_boundaries[sec_i]
            else:
                boundary_cp = self._ccp_text + 1

            while child_idx < len(body_children):
                cp = child_cp_starts[child_idx]
                if cp >= 0 and cp >= boundary_cp:
                    break
                sec_children.append(body_children[child_idx])
                child_idx += 1

            sec.body = ldm.FossBody(children=sec_children)
            sections.append(sec)

        # Any remaining children go to the last section
        if child_idx < len(body_children) and sections:
            sections[-1].body.children.extend(body_children[child_idx:])

        return sections

    # -- page setup -----------------------------------------------------------

    def _build_ldm_page_setup(self, sec_index: int = 0) -> ldm.FossPageSetup:
        ps = ldm.FossPageSetup()
        props = self._section_props[sec_index] if sec_index < len(self._section_props) else {}

        ps.page_width = props.get("page_width", _DEFAULT_PAGE_WIDTH_PT)
        ps.page_height = props.get("page_height", _DEFAULT_PAGE_HEIGHT_PT)
        ps.top_margin = props.get("top_margin", _DEFAULT_MARGIN_PT)
        ps.bottom_margin = props.get("bottom_margin", _DEFAULT_MARGIN_PT)
        ps.left_margin = props.get("left_margin", _DEFAULT_MARGIN_PT)
        ps.right_margin = props.get("right_margin", _DEFAULT_MARGIN_PT)
        ps.header_distance = props.get("header_distance", _DEFAULT_HEADER_FOOTER_DIST_PT)
        ps.footer_distance = props.get("footer_distance", _DEFAULT_HEADER_FOOTER_DIST_PT)
        ps.gutter = props.get("gutter", 0.0)
        ps.different_first_page_header_footer = props.get("different_first_page", False)
        # Odd / even headers are a document setting (Dop), the LDM carries it on every section like the port.
        offset, mask = DOP_FLAG_FACING_PAGES
        ps.odd_and_even_pages_header_footer = offset < len(self._dop) and bool(self._dop[offset] & mask)
        ps.page_number_style = props.get("page_number_style", 0)
        if props.get("restart_page_numbering"):
            ps.restart_page_numbering = True
            # The Sep's pgnStart is 0 unless sprmSPgnStart97 is given: Word writes no sprm for "start at 0"
            # (a restart without it numbers the section from 0, as Word and Aspose.Words show it).
            ps.page_starting_number = props.get("page_starting_number", 0)

        col_count = props.get("columns_count", 1)
        if col_count > 1:
            tc = ldm.TextColumns()
            tc.count = col_count
            tc.spacing = props.get("columns_spacing", 36.0)
            tc.evenly_spaced = props.get("columns_evenly_spaced", True)
            tc.line_between = props.get("columns_line_between", False)
            ps.text_columns = tc

        # Section break type (sprmSBkc): 0=continuous, 1=newColumn,
        # 2=newPage, 3=evenPage, 4=oddPage
        sbt = props.get("section_break_type", -1)
        if sbt == 0:
            ps.section_start = FossSectionStart.CONTINUOUS
        elif sbt == 1:
            ps.section_start = FossSectionStart.NEW_COLUMN
        elif sbt == 2:
            ps.section_start = FossSectionStart.NEW_PAGE
        elif sbt == 3:
            ps.section_start = FossSectionStart.EVEN_PAGE
        elif sbt == 4:
            ps.section_start = FossSectionStart.ODD_PAGE

        w, h = min(ps.page_width, ps.page_height), max(ps.page_width, ps.page_height)
        if abs(w - _LETTER_WIDTH_PT) < 2 and abs(h - _LETTER_HEIGHT_PT) < 2:
            ps.paper_size = 1
        elif abs(w - _A4_WIDTH_PT) < 3 and abs(h - _A4_HEIGHT_PT) < 3:
            ps.paper_size = 9
        return ps

    # -- styles & lists -------------------------------------------------------

    def _build_ldm_styles(self) -> list[ldm.FossStyle]:
        styles: list[ldm.FossStyle] = []
        for istd, name in self._styles.items():
            s = ldm.FossStyle()
            s.name = name
            sd = self._style_data.get(istd)
            s.type = _STK_TO_STYLE_TYPE.get(sd.stk if sd else 0, FossStyleType.PARAGRAPH)
            # ``sti`` matches the OOXML StyleIdentifier enum 1:1; 0x0FFF
            # / 0x0FFE are sentinels with no identifier, fall back to a
            # name-based lookup.
            sid = -1
            if sd is not None and sd.sti not in (0x0FFF, 0x0FFE):
                if sd.sti in IDENTIFIER_TO_STYLE_ID:
                    sid = sd.sti
            if sid < 0:
                sid = resolve_style_identifier(name, name)
            if sid >= 0:
                s.style_identifier = sid
                s.built_in = True
            if sd and 1 <= sd.sti <= 9:
                s.is_heading = True
                pf = ldm.FossParagraphFormat()
                pf.style_name = name
                pf.is_heading = True
                pf.outline_level = sd.sti - 1
                if sid >= 0:
                    pf.style_identifier = sid
                s.paragraph_format = pf
            if sd is not None and sd.stk in (0, 1, 2):
                resolved_cp = self._resolve_char_props(istd)
                font = self._build_ldm_font(resolved_cp)
                if sd.stk == 2:
                    # A character style holds only the properties its chain sets (the rest come from the
                    # paragraph the run is in), like the DOCX reader's raw ``w:rPr`` of a character style.
                    font = self._style_set_font(font, istd)
                    if font != ldm.FossFont():
                        s.font = font
                elif (font.name or font.size or font.bold or font.italic
                        or font.underline or font.color):
                    s.font = font
            if sd is not None and sd.stk == 3:
                s.base_style_name = self._styles.get(sd.istd_base, "")
                if sd.default_padding:
                    s.table_style_format = ldm.TableStyleFormat(
                        **{f"{side}_padding": value for side, value in sd.default_padding.items()}
                    )
            styles.append(s)
        return styles

    def _style_set_font(self, font: ldm.FossFont, istd: int) -> ldm.FossFont:
        """*font* reduced to the properties set by the style chain of *istd*."""
        set_fields = set().union(*(sd.char_props_set for sd in self._get_style_chain(istd)))
        return ldm.FossFont(**{
            attr: getattr(font, attr)
            for field in set_fields
            for attr in _CHAR_PROP_FONT_ATTRS.get(field, (field,))
            if attr in ldm.FossFont.model_fields
        })

    # LVLF.nfc → LDM NumberStyle (matches the OOXML w:numFmt enum).
    _NFC_TO_NUMBER_STYLE = {
        0: FossNumberStyle.ARABIC,
        1: FossNumberStyle.UPPERCASE_ROMAN,
        2: FossNumberStyle.LOWERCASE_ROMAN,
        3: FossNumberStyle.UPPERCASE_LETTER,
        4: FossNumberStyle.LOWERCASE_LETTER,
        5: FossNumberStyle.ORDINAL,
        22: FossNumberStyle.LEADING_ZERO,
        23: FossNumberStyle.BULLET,
        255: FossNumberStyle.NONE,
    }

    # LVLF.ixchFollow → OOXML <w:suff>: 0=tab, 1=space, 2=nothing.
    _FOLLOW_TO_TRAILING = {0: 0, 1: 1, 2: 2}

    def _build_ldm_lists(self) -> list[ldm.DocList]:
        lists: list[ldm.DocList] = []
        for lsid, list_def in self._list_defs.items():
            dl = ldm.DocList()
            dl.list_id = lsid
            dl.is_multi_level = not list_def.is_simple and len(list_def.levels) > 1
            if list_def.levels:
                dl.list_levels = [self._level_data_to_ldm(lvl) for lvl in list_def.levels]
            else:
                ll = ldm.FossListLevel()
                ll.number_style = (
                    FossNumberStyle.BULLET if list_def.is_hybrid else FossNumberStyle.ARABIC
                )
                if ll.number_style == FossNumberStyle.ARABIC:
                    ll.number_format = "%1."
                dl.list_levels = [ll]
            lists.append(dl)
        return lists

    def _level_data_to_ldm(self, lvl) -> ldm.FossListLevel:
        """Convert a binary ``ListLevelData`` into an LDM ``ListLevel``."""
        ll = ldm.FossListLevel()
        ll.number_style = self._NFC_TO_NUMBER_STYLE.get(lvl.nfc, FossNumberStyle.ARABIC)
        ll.number_format = lvl.lvl_text
        ll.start_at = max(1, lvl.start_at)
        ll.alignment = lvl.alignment
        ll.text_position = lvl.left_indent_pt
        ll.number_position = lvl.left_indent_pt + lvl.first_line_indent_pt
        ll.trailing_character = self._FOLLOW_TO_TRAILING.get(lvl.follow, 0)

        if lvl.font_index >= 0 or lvl.font_size_pt > 0 or lvl.bold or lvl.italic:
            f = ldm.FossFont()
            if lvl.font_index >= 0 and lvl.font_index in self._fonts:
                f.name = self._fonts[lvl.font_index]
            if lvl.font_size_pt > 0:
                f.size = lvl.font_size_pt
            f.bold = lvl.bold
            f.italic = lvl.italic
            ll.font = f
        return ll

    def _resolve_list_level(self, ilfo: int, ilvl: int):
        """Look up the binary ``ListLevelData`` for an (ilfo, ilvl) pair.

        Returns ``None`` if the LFO doesn't resolve to a known list,
        the list has no parsed levels, or the requested level is out
        of range — the caller then falls back to Word's defaults.
        """
        lsid = self._lfo_map.get(ilfo)
        if lsid is None:
            return None
        list_def = self._list_defs.get(lsid)
        if list_def is None or not list_def.levels:
            return None
        # Simple (single-level) lists collapse every ilvl onto the
        # single LVL block.
        if list_def.is_simple:
            return list_def.levels[0]
        if 0 <= ilvl < len(list_def.levels):
            return list_def.levels[ilvl]
        return None

    def _build_compatibility_options(self) -> ldm.FossCompatibilityOptions:
        """Compatibility options stored in the Dop (Copts).

        A DOC file is laid out by the pre-2013 rules, so the options apply as
        stored.  A Word 97 Dop has no Copts: Word 97 had neither HTML paragraph
        auto spacing nor a page break apart from its paragraph mark, so both
        options are on (the Word 97 set, as the port's
        ``CompatibilityOptions.init_word_97_options`` / ``init_word_2003_options``).
        """
        opts = ldm.FossCompatibilityOptions()
        flags = (
            ("do_not_use_html_paragraph_auto_spacing", DOP_FLAG_DONT_USE_HTML_AUTO_SPACING),
            ("split_pg_break_and_para_mark", DOP_FLAG_SPLIT_PG_BREAK_AND_PARA_MARK),
        )
        for name, (offset, mask) in flags:
            on = bool(self._dop[offset] & mask) if offset < len(self._dop) else True
            setattr(opts, name, on)
        return opts

    # -- coordinate helpers ----------------------------------------------------

    def _spa_to_page_mm(self, anchor: ShapeAnchor) -> tuple[float, float]:
        """Convert SPA anchor left/top to absolute page position in mm.

        ``bx`` / ``by`` = 1 means the coordinate is already page-absolute;
        anything else is treated as margin-relative.
        """
        props = self._section_props[0] if self._section_props else {}
        ml = props.get("left_margin", _DEFAULT_MARGIN_PT)
        mt = props.get("top_margin", _DEFAULT_MARGIN_PT)
        x_pt = anchor.left if anchor.bx == SPA_BX_PAGE else ml + anchor.left
        y_pt = anchor.top if anchor.by == SPA_BY_PAGE else mt + anchor.top
        return x_pt * _PT_TO_MM, y_pt * _PT_TO_MM

    @staticmethod
    def _keep_anchor_frame(shape: ldm.FossShape, anchor: ShapeAnchor) -> None:
        """Carry the SPA's anchor frame (``bx`` / ``by``) and its raw offsets (points).

        The offsets are measured from that frame; a paragraph's top is known only
        to layout, so the frame is kept instead of a page position:
        ``relativeFrom`` when written to DOCX, and the PDF writer adds a
        paragraph-relative ``top`` to the paragraph's top.
        """
        shape.relative_vertical_position = SPA_BY_TO_REL_V.get(anchor.by, REL_V_MARGIN)
        shape.relative_horizontal_position = SPA_BX_TO_REL_H.get(anchor.bx, REL_H_MARGIN)
        shape.left = anchor.left
        shape.top = anchor.top

    @classmethod
    def _keep_paragraph_anchor(cls, shape: ldm.FossShape, anchor: ShapeAnchor) -> None:
        """:meth:`_keep_anchor_frame` for an SPA anchored to its paragraph (``by``);
        positioned shapes (text boxes, header bars) anchored to the page or margin
        keep their page position in millimetres instead."""
        if anchor.by == SPA_BY_PARAGRAPH:
            cls._keep_anchor_frame(shape, anchor)

    # -- image shapes ---------------------------------------------------------

    # SPA wr → LDM WrapType mapping.
    _SPA_WR_MAP = {
        0: FossWrapType.TIGHT,  # around both sides
        1: FossWrapType.TOP_BOTTOM,  # no wrapping (text above/below)
        2: FossWrapType.SQUARE,  # left side only
        3: FossWrapType.NONE,  # closest side
        4: FossWrapType.SQUARE,  # right side only
        5: FossWrapType.THROUGH,  # through
    }

    def _build_image_shape(
        self, anchor: ShapeAnchor, positioned: bool = False
    ) -> Optional[ldm.FossShape]:
        pib = self._shape_blip_map.get(anchor.spid)
        if not pib or pib < 1 or pib > len(self._blips):
            return None
        blip = self._blips[pib - 1]
        img_bytes = self._wd_bytes[blip.img_offset : blip.img_offset + blip.img_size]
        # BLIPSTORE can hold WMF/EMF/PICT/placeholder bytes the writers
        # can't decode — drop anything that isn't a real raster.
        if not is_raster_blip(blip.blip_type, img_bytes):
            return None

        img_type = FossImageType.PNG
        if blip.blip_type in (ESCHER_BLIP_JPEG, ESCHER_BLIP_JPEG2):
            img_type = FossImageType.JPEG

        shape = ldm.FossShape()
        shape.has_image = True
        shape.width = anchor.width
        shape.height = anchor.height
        shape._page_left_mm = anchor.left * _PT_TO_MM
        shape._page_top_mm = anchor.top * _PT_TO_MM
        img_data = ldm.FossImageData(image_type=img_type, image_bytes=img_bytes)
        crop = self._shape_crop_map.get(anchor.spid)
        if crop:
            img_data.crop_left = crop.crop_left
            img_data.crop_top = crop.crop_top
            img_data.crop_right = crop.crop_right
            img_data.crop_bottom = crop.crop_bottom
        shape.image_data = img_data
        if positioned:
            shape._is_positioned = True
            shape.is_inline = False
            shape.wrap_type = FossWrapType.NONE
            # Positioned shapes carry their dimensions in millimetres
            # (the writer routes ``_is_positioned`` through ``mm_to_emu``);
            # the SPA anchor gives points, so convert.
            shape.width = anchor.width * _PT_TO_MM
            shape.height = anchor.height * _PT_TO_MM
        else:
            shape.is_inline = False
            shape.wrap_type = self._SPA_WR_MAP.get(anchor.wr, FossWrapType.SQUARE)
        return shape

    # -- inline pictures (fSpec + PicLocation in Data stream) -----------------

    def _parse_inline_picture(self, pic_location: int) -> Optional[ldm.FossShape]:
        data = self._data_stream_bytes
        if not data or pic_location < 0:
            return None
        offset = pic_location
        if offset + 68 > len(data):
            return None

        lcb = struct.unpack_from("<I", data, offset)[0]
        cb_header = struct.unpack_from("<H", data, offset + 4)[0]
        if cb_header < 68 or offset + lcb > len(data):
            return None

        pic_data_start = offset + cb_header
        pic_data_end = offset + lcb
        # MS-DOC PICFAndOfficeArtData: a linked picture has the name of its file (cchPicName,
        # stPicName) before the OfficeArt records; the other kinds have no OfficeArt records.
        mfp_mm = struct.unpack_from("<h", data, offset + 6)[0]
        if mfp_mm == MM_SHAPEFILE:
            if pic_data_start >= pic_data_end:
                return None
            pic_data_start += 1 + data[pic_data_start]
        elif mfp_mm != MM_SHAPE:
            return None

        # Prefer the blip embedded directly in the PICF data — it carries
        # the actual inline image.  Fall back to the BSE blip table only
        # when no embedded blip exists (some DOC files store a pib
        # reference without an inline copy).
        img_bytes = self._find_blip_in_picf(data, pic_data_start, pic_data_end)
        if not img_bytes:
            pib = self._find_pib_in_picf(data, pic_data_start, pic_data_end)
            if pib is not None and 1 <= pib <= len(self._blips):
                blip = self._blips[pib - 1]
                img_bytes = self._wd_bytes[blip.img_offset:blip.img_offset + blip.img_size]

        # ``blip_type=0`` here means "unknown / signature only" — let
        # the magic-byte sniff inside ``is_raster_blip`` decide.  PICF
        # blocks for WMF / EMF inline pictures land here too, and the
        # writers can't draw them.
        if not is_raster_blip(0, img_bytes):
            return None

        img_type = FossImageType.PNG
        if img_bytes[:2] == b"\xff\xd8":
            img_type = FossImageType.JPEG

        # PICF.picmid (the same for both kinds): dxaGoal, dyaGoal
        dxa_goal, dya_goal = struct.unpack_from("<HH", data, offset + 28)
        if dxa_goal > 0 and dya_goal > 0:
            width_pt = dxa_goal / 20.0
            height_pt = dya_goal / 20.0
        else:
            width_pt = self._get_image_width_pt(img_bytes)
            height_pt = self._get_image_height_pt(img_bytes)

        shape = ldm.FossShape()
        shape.has_image = True
        shape.is_inline = True
        shape.width = width_pt
        shape.height = height_pt
        shape.image_data = ldm.FossImageData(image_type=img_type, image_bytes=img_bytes)
        return shape

    @staticmethod
    def _officeart_records(data: bytes, start: int, end: int):
        """Yield (verInstance, type, body start, body end) of the OfficeArt records in [start, end).

        A record lies within its parent (MS-ODRAW OfficeArtRecordHeader.recLen): one that does not means
        damaged data, and nothing from there on is read.
        """
        pos = start
        while pos + 8 <= end:
            ver_inst, fbt, rec_len = struct.unpack_from("<HHI", data, pos)
            body, body_end = pos + 8, pos + 8 + rec_len
            if body_end > end:
                return
            yield ver_inst, fbt, body, body_end
            pos = body_end

    @staticmethod
    def _find_pib_in_picf(data: bytes, start: int, end: int) -> Optional[int]:
        for ver_inst, fbt, body, body_end in DocFileReader._officeart_records(data, start, end):
            if ver_inst & 0xF == 0xF:
                result = DocFileReader._find_pib_in_picf(data, body, body_end)
                if result is not None:
                    return result
            elif fbt == 0xF00B:
                num_props = ver_inst >> 4
                for prop_offset in range(body, min(body + num_props * 6, body_end - 5), 6):
                    pid_flags, val = struct.unpack_from("<HI", data, prop_offset)
                    if pid_flags & 0x3FFF == 0x0104:
                        return val
        return None

    @staticmethod
    def _find_blip_in_picf(data: bytes, start: int, end: int) -> Optional[bytes]:
        for ver_inst, fbt, body, body_end in DocFileReader._officeart_records(data, start, end):
            if ver_inst & 0xF == 0xF:
                result = DocFileReader._find_blip_in_picf(data, body, body_end)
                if result is not None:
                    return result
            elif fbt == 0xF007:
                bse_body_start = body + 36
                if bse_body_start + 8 <= body_end:
                    return DocFileReader._find_blip_in_picf(data, bse_body_start, body_end)
            elif 0xF01D <= fbt <= 0xF021:
                uid_size = 32 if (ver_inst >> 4) & 1 else 16
                tag_size = 1
                img_start = body + uid_size + tag_size
                if img_start < body_end:
                    return data[img_start:body_end]
        return None

    @staticmethod
    def _get_image_width_pt(img_bytes: bytes) -> float:
        if len(img_bytes) > 24 and img_bytes[:4] == b"\x89PNG":
            w_px = struct.unpack_from(">I", img_bytes, 16)[0]
            return w_px * 72.0 / 96.0
        if len(img_bytes) > 2 and img_bytes[:2] == b"\xff\xd8":
            return DocFileReader._jpeg_dimension(img_bytes, width=True)
        return 200.0

    @staticmethod
    def _get_image_height_pt(img_bytes: bytes) -> float:
        if len(img_bytes) > 24 and img_bytes[:4] == b"\x89PNG":
            h_px = struct.unpack_from(">I", img_bytes, 20)[0]
            return h_px * 72.0 / 96.0
        if len(img_bytes) > 2 and img_bytes[:2] == b"\xff\xd8":
            return DocFileReader._jpeg_dimension(img_bytes, width=False)
        return 150.0

    @staticmethod
    def _jpeg_dimension(img_bytes: bytes, width: bool) -> float:
        pos = 2
        while pos + 4 < len(img_bytes):
            if img_bytes[pos] != 0xFF:
                break
            marker = img_bytes[pos + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                if pos + 9 <= len(img_bytes):
                    h = struct.unpack_from(">H", img_bytes, pos + 5)[0]
                    w = struct.unpack_from(">H", img_bytes, pos + 7)[0]
                    val = w if width else h
                    return val * 72.0 / 96.0
                break
            length = struct.unpack_from(">H", img_bytes, pos + 2)[0]
            if length < 2:
                break
            pos += 2 + length
        return 200.0 if width else 150.0

    # -- body children --------------------------------------------------------

    def _build_ldm_body_children(self) -> list:
        children: list = []
        text = self._text
        if not text:
            return children

        body_end = self._ccp_text if self._ccp_text > 0 else len(text)
        self._bookmark_marks = BookmarkMarks(self._bookmarks, 0, body_end)

        self._cp_to_image_anchor: dict[int, ShapeAnchor] = {}
        for anchor in self._body_shape_anchors:
            if anchor.spid in self._shape_blip_map:
                self._cp_to_image_anchor[anchor.cp] = anchor

        # Section boundary CPs: the character before each one is its section's section mark.
        sec_boundary_set = set(self._section_cps[1:]) if len(self._section_cps) > 1 else set()

        # A paragraph ends at its paragraph mark (0x0D); the last paragraph of a section ends at the
        # section mark (the 0x0C just before a section boundary CP of PlcfSed, MS-DOC) instead.  Every
        # other 0x0C is a page break inside its paragraph and stays in the paragraph's text.
        # A table is one block, with the paragraph marks inside its cells.
        tables = dict(self._table_regions(body_end))
        blocks: list[tuple[int, int]] = []
        start = 0
        for i, ch in enumerate(text[:body_end]):
            if i < start:
                continue  # inside a table
            if i in tables:
                if start < i:
                    blocks.append((start, i))
                start = tables[i]
                blocks.append((i, start))
            elif ch == "\r" or (ch == "\x0c" and i + 1 in sec_boundary_set):
                blocks.append((start, i))
                start = i + 1

        for p_start, p_end in blocks:
            # Bookmark markers the previous paragraph's builder did not place
            # (empty, page-break or structural paragraphs) go to the last one built.
            self._place_leftover_bookmarks(children, p_start)
            if p_start in tables:
                tbl = self._build_ldm_table(p_start, p_end)
                tbl._cp_start = p_start  # type: ignore[attr-defined]
                if tbl.rows:
                    children.append(tbl)
                continue

            para_text = text[p_start:p_end]
            n_page_breaks = para_text.count("\x0c")

            # A paragraph with field characters only (e.g. the end of a TOC field) still holds those nodes.
            has_field_chars = any(ch in _FIELD_NODES for ch in para_text)
            if not clean_control_chars(para_text.replace("\x0c", "")).strip() and not has_field_chars:
                # Empty paragraphs may still carry image anchors
                # or inline pictures (fSpec 0x01 characters).
                img_shapes = []
                n_before_break = None  # shapes anchored before the page break
                for pos in range(p_start, p_end):
                    if text[pos] == "\x0c" and n_before_break is None:
                        n_before_break = len(img_shapes)
                    anchor = self._cp_to_image_anchor.get(pos)
                    if anchor:
                        shape = self._build_image_shape(anchor)
                        if shape:
                            shape._page_left_mm, shape._page_top_mm = self._spa_to_page_mm(anchor)
                            self._keep_anchor_frame(shape, anchor)
                            img_shapes.append(shape)
                    elif text[pos] == "\x01":
                        char_ranges = self._get_char_props_in_range(pos, pos + 1)
                        for _cs, _ce, cp in char_ranges:
                            if cp.is_special and not cp.is_field_data and cp.pic_location >= 0:
                                shape = self._parse_inline_picture(cp.pic_location)
                                if shape:
                                    img_shapes.append(shape)

                if n_page_breaks:
                    pb = ldm.FossParagraph()
                    pb._children = [ldm.FossRun(text="\f" * n_page_breaks)]
                    pb._cp_start = p_start  # type: ignore[attr-defined]
                    # This break is a whole DOC paragraph of its own: keep its
                    # style, spacing and mark font (pre-2013 layout puts that
                    # mark on the new page as an empty line).
                    self._apply_own_paragraph_format(pb, p_start, p_end)
                    # Shapes anchored before the break belong to the page the
                    # paragraph starts on.
                    pb._children[:0] = img_shapes[:n_before_break]
                    pb._children.extend(img_shapes[n_before_break:])
                    children.append(pb)
                elif img_shapes:
                    holder = ldm.FossParagraph()
                    holder._cp_start = p_start  # type: ignore[attr-defined]
                    holder._children.extend(img_shapes)
                    children.append(holder)
                elif "\x07" not in para_text:
                    children.append(self._build_empty_paragraph(p_start))
                continue

            if "\x07" in para_text:
                tbl, trailing = self._build_ldm_table_from_text_legacy(p_start, p_end)
                tbl._cp_start = p_start  # type: ignore[attr-defined]
                if tbl.rows:
                    children.append(tbl)
                    # DOCX requires a paragraph after a table; only emit a
                    # stub when no trailing text already serves as one.
                    if not trailing.strip():
                        post_tbl = self._build_empty_paragraph(p_end - 1)
                        children.append(post_tbl)
                if trailing.strip():
                    trail_start = p_end - len(trailing)
                    para = self._build_ldm_paragraph(trail_start, p_end)
                    para._cp_start = trail_start  # type: ignore[attr-defined]
                    children.append(para)
                continue

            para = self._build_ldm_paragraph(p_start, p_end)
            # Tag with CP for the section split.
            para._cp_start = p_start  # type: ignore[attr-defined]

            self._place_shapes(para, p_start, p_end)
            children.append(para)

        self._place_leftover_bookmarks(children, body_end + 1)
        return children

    def _place_shapes(self, para: ldm.FossParagraph, p_start: int, p_end: int) -> None:
        """Put the floating and inline pictures of the text [*p_start*, *p_end*) into its paragraph *para*."""
        text = self._text
        for pos in range(p_start, p_end):
            shapes = []
            anchor = self._cp_to_image_anchor.get(pos)
            if anchor:
                # A floating picture keeps the SPA's own anchor frame and
                # wrap on every page (MS-DOC Spa bx / by / wr).
                shape = self._build_image_shape(anchor)
                if shape:
                    # Convert SPA coords to absolute page mm.
                    shape._page_left_mm, shape._page_top_mm = self._spa_to_page_mm(anchor)
                    self._keep_anchor_frame(shape, anchor)
                    shapes.append(shape)
            elif text[pos] == "\x01":
                char_ranges = self._get_char_props_in_range(pos, pos + 1)
                for _cs, _ce, cp in char_ranges:
                    if cp.is_special and not cp.is_field_data and cp.pic_location >= 0:
                        shape = self._parse_inline_picture(cp.pic_location)
                        if shape:
                            shapes.append(shape)
            if shapes:
                # A shape stays on the page of its anchor: before the first page break after it.
                at = self._page_break_index(para, text.count("\x0c", p_start, pos))
                para._children[at:at] = shapes

    # -- bookmarks ------------------------------------------------------------

    def _place_leftover_bookmarks(self, children: list, before_cp: int) -> None:
        """Append the still unplaced bookmark markers with CP < *before_cp* to the
        last paragraph of *children* (they stand after its content)."""
        target = self._last_paragraph(children)
        if target is not None:
            target._children.extend(self._bookmark_marks.take_before(before_cp))

    @staticmethod
    def _last_paragraph(children: list) -> Optional[ldm.FossParagraph]:
        for node in reversed(children):
            if isinstance(node, ldm.FossParagraph):
                return node
            if isinstance(node, ldm.FossTable) and node.rows and node.rows[-1].cells:
                paras = node.rows[-1].cells[-1].paragraphs
                if paras:
                    return paras[-1]
        return None

    # -- paragraph format -----------------------------------------------------

    # Paragraph fields that follow the simple "use direct, else style" rule.
    _PARA_FORMAT_FIELDS = (
        "alignment",
        "left_indent",
        "right_indent",
        "first_line_indent",
        "space_before",
        "space_after",
        "space_before_auto",
        "space_after_auto",
        "keep_with_next",
        "keep_together",
        "widow_control",
        "suppress_auto_hyphens",
        "suppress_line_numbers",
        "add_space_between_far_east_and_alpha",
        "add_space_between_far_east_and_digit",
        "auto_adjust_right_indent",
        "no_space_between_paragraphs_of_same_style",
        "page_break_before",
        "baseline_alignment",
    )

    def _resolve_ldm_paragraph_format(self, props: ParaProps) -> ldm.FossParagraphFormat:
        style_name = self._styles.get(props.istd, "Normal")
        style_pp = self._resolve_para_props(props.istd)
        pf = ldm.FossParagraphFormat()
        pf.style_name = style_name

        for field in self._PARA_FORMAT_FIELDS:
            if field in props._set_fields:
                setattr(pf, field, getattr(props, field))
            else:
                setattr(pf, field, getattr(style_pp, field))

        cnf_src = props if "conditional_style" in props._set_fields else style_pp
        if cnf_src.conditional_style:
            pf.conditional_style = ldm.ConditionalStyleMask.from_val(cnf_src.conditional_style)

        if "line_spacing" in props._set_fields:
            pf.line_spacing = props.line_spacing
            pf.line_spacing_rule = props.line_spacing_rule
        else:
            pf.line_spacing = style_pp.line_spacing
            pf.line_spacing_rule = style_pp.line_spacing_rule

        if "outline_level" in props._set_fields:
            pf.outline_level = props.outline_level
        else:
            pf.outline_level = style_pp.outline_level

        sd = self._style_data.get(props.istd)
        if sd and 1 <= sd.sti <= 9:
            pf.is_heading = True
            pf.outline_level = sd.sti - 1
        elif pf.outline_level < 9:
            pf.is_heading = True

        if props.ilfo > 0:
            pf.is_list_item = True
            # Bullet/number paragraphs inherit indent from the list
            # level's npos / tpos unless the PAPX overrides them.
            li_from_papx = "left_indent" in props._set_fields
            fli_from_papx = "first_line_indent" in props._set_fields
            level = self._resolve_list_level(props.ilfo, props.ilvl)
            if level is not None and (level.left_indent_pt or level.first_line_indent_pt):
                if not li_from_papx:
                    pf.left_indent = level.left_indent_pt
                if not fli_from_papx:
                    pf.first_line_indent = level.first_line_indent_pt
            else:
                if not li_from_papx:
                    pf.left_indent = (props.ilvl + 1) * _LIST_DEFAULT_LEVEL_INDENT_PT
                if not fli_from_papx:
                    pf.first_line_indent = -_LIST_DEFAULT_HANGING_PT

        raw_tabs = props.tab_stops if props.tab_stops else style_pp.tab_stops
        if raw_tabs:
            tc = ldm.FossTabStopCollection()
            for pos_pt, align, leader in raw_tabs:
                tc.tab_stops.append(ldm.FossTabStop(
                    position=pos_pt, alignment=align, leader=leader,
                ))
            pf.tab_stops = tc

        # Paragraph borders — merge direct over style on a per-side basis.
        merged_borders = list(style_pp.borders)
        for i, b in enumerate(props.borders):
            if b is not None:
                merged_borders[i] = b
        if any(b is not None for b in merged_borders):
            # DOC side order (top, left, bottom, right, between) → LDM BorderType slots.
            pf.borders = ldm_borders(merged_borders, DOC_PARA_BORDER_SLOTS)

        shading_back = (
            props.shading_back
            if "shading_back" in props._set_fields
            else style_pp.shading_back
        )
        if shading_back:
            pf.shading = ldm.FossShading(background_pattern_color=shading_back)

        pf.frame_format = self._frame_format(props, style_pp)
        return pf

    def _frame_format(self, props: ParaProps, style_pp: ParaProps) -> Optional[ldm.FossFrameFormat]:
        """The paragraph's frame from its frame SPRMs (direct over the style chain), None when it has none.

        Same units and enums as the DOCX reader's ``w:framePr`` (points; FrameFormat enum values).
        """
        style_set = set().union(*(sd.para_props_set for sd in self._get_style_chain(props.istd)))
        if not any(f in props._set_fields or f in style_set for f in _FRAME_FIELDS):
            return None
        pap = ParaProps()
        for field in _FRAME_FIELDS:
            setattr(pap, field, getattr(props if field in props._set_fields else style_pp, field))
        ff = ldm.FossFrameFormat(
            width=pap.frame_dxa_width / _TWIPS_PER_PT,
            relative_horizontal_position=_PC_HORZ_TO_REL_H.get(pap.frame_pc_horz, 0),
            relative_vertical_position=_PC_VERT_TO_REL_V.get(pap.frame_pc_vert, 0),
            horizontal_distance_from_text=pap.frame_dxa_from_text / _TWIPS_PER_PT,
            vertical_distance_from_text=pap.frame_dya_from_text / _TWIPS_PER_PT,
            wrap_type=_WR_TO_WRAP_TYPE.get(pap.frame_wrap, 0),
            anchor_locked=pap.frame_locked,
        )
        if pap.frame_dxa_abs in _XAS_ALIGNMENT:
            ff.horizontal_alignment = _XAS_ALIGNMENT[pap.frame_dxa_abs]
        else:
            ff.horizontal_position = pap.frame_dxa_abs / _TWIPS_PER_PT
        if pap.frame_dya_abs in _YAS_ALIGNMENT:
            ff.vertical_alignment = _YAS_ALIGNMENT[pap.frame_dya_abs]
        else:
            ff.vertical_position = pap.frame_dya_abs / _TWIPS_PER_PT
        height = pap.frame_height_abs & _WHEIGHTABS_HEIGHT_MASK
        ff.height = height / _TWIPS_PER_PT
        if not height:
            ff.height_rule = _HEIGHT_RULE_AUTO
        elif not pap.frame_height_abs & _WHEIGHTABS_MIN_HEIGHT:
            ff.height_rule = _HEIGHT_RULE_EXACTLY
        return ff

    # -- paragraph & run builders ---------------------------------------------

    def _build_empty_paragraph(self, cp: int) -> ldm.FossParagraph:
        """Build an empty paragraph whose format is resolved through the style chain at *cp*."""
        para = ldm.FossParagraph()
        para._cp_start = cp  # type: ignore[attr-defined]
        props = self._get_para_props_at(cp)
        para.paragraph_format = self._resolve_ldm_paragraph_format(props)

        return para

    def _font_at(self, style_cp: CharProps, cp: int) -> ldm.FossFont:
        """LDM font of the character at *cp*: its CHPX over the paragraph style's character properties."""
        for _cs, _ce, direct in self._get_char_props_in_range(cp, cp + 1):
            style_cp = self._merge_char_props(style_cp, direct, direct._set_fields)
        return self._build_ldm_font(style_cp)

    def _apply_own_paragraph_format(self, para: ldm.FossParagraph, p_start: int, p_end: int) -> None:
        """Give *para* the format of the DOC paragraph [p_start, p_end): style chain, its runs'
        fonts and the paragraph-mark font (the CHPX of the closing ``\\r`` at *p_end*)."""
        props = self._get_para_props_at(p_start)
        para.paragraph_format = self._resolve_ldm_paragraph_format(props)
        style_cp = self._resolve_char_props(props.istd)
        para.paragraph_format.paragraph_break_font = self._font_at(style_cp, p_end)
        break_cp = self._text.find("\x0c", p_start, p_end)
        for node in para._children:
            if isinstance(node, ldm.FossRun) and "\f" in (node.text or "") and break_cp >= 0:
                node.font = self._font_at(style_cp, break_cp)

    def _build_ldm_paragraph(
        self, p_start: int, p_end: int, cleanup: dict = _BODY_RUN_TEXT
    ) -> ldm.FossParagraph:
        para = ldm.FossParagraph()
        props = self._get_para_props_at(p_start)
        para.paragraph_format = self._resolve_ldm_paragraph_format(props)

        if props.ilfo > 0:
            lf = ldm.FossListFormat()
            lf.is_list_item = True
            lf.list_level_number = props.ilvl
            lsid = self._lfo_map.get(props.ilfo)
            lf.list_id = lsid if lsid is not None else props.ilfo
            para.list_format = lf

        style_cp = self._resolve_char_props(props.istd)
        para.paragraph_format.paragraph_break_font = self._font_at(style_cp, p_end)
        self._append_inline_nodes(para, p_start, p_end, style_cp, cleanup)
        return para

    def _append_inline_nodes(
        self, para: ldm.FossParagraph, start: int, end: int, style_cp: CharProps, cleanup: dict = _NOT_RUN_TEXT
    ) -> None:
        """Append the runs, field markers and bookmark markers of the text [start, end) to *para*.

        Runs follow the CHPX ranges (each over the paragraph style's character properties) and are
        split where a bookmark marker stands.  The field characters (MS-DOC 2.8.25 PlcFld: 0x13 begin,
        0x14 separator, 0x15 end) become FieldStart / FieldSeparator / FieldEnd nodes, so a field keeps
        its code runs and its result runs like the DOCX reader's ``w:fldChar`` / ``w:instrText`` runs;
        nested fields (TOC > HYPERLINK > PAGEREF) and fields spanning paragraphs stay as they are.
        Other control characters (pictures, field data ``0x01``) are no text; *cleanup* is applied to the
        run text (``str.translate`` table).
        """
        marks = self._bookmark_marks
        text = self._text
        # A kept page break is a run of its own (as Word writes ``<w:br w:type="page"/>``), so that
        # a shape can be placed on either side of it.
        keeps_page_break = 0x0C not in cleanup
        # Text without CHPX takes the paragraph style's character properties.
        for cs, ce, cp in self._get_char_props_in_range(start, end) or [(start, end, None)]:
            font = self._build_ldm_font(self._merge_char_props(style_cp, cp, cp._set_fields) if cp else style_cp)
            fields = [i for i in range(cs, ce) if text[i] in _FIELD_NODES]
            breaks = [i for i in range(cs, ce) if text[i] == "\x0c"] if keeps_page_break else []
            singles = fields + breaks  # one-character nodes / runs
            bounds = sorted({cs, ce, *marks.cuts(cs, ce), *singles, *(i + 1 for i in singles)})
            for seg_s, seg_e in zip(bounds, bounds[1:]):
                para._children.extend(node for _cp, node in marks.take(start, seg_s + 1))
                node_type = _FIELD_NODES.get(text[seg_s]) if seg_e - seg_s == 1 else None
                if node_type is not None:
                    para._children.append(node_type())
                    continue
                # (*cleanup* first: it keeps the column break that ``clean_control_chars`` drops)
                run_text = clean_control_chars(text[seg_s:seg_e].translate(cleanup))
                if run_text:
                    para._children.append(ldm.FossRun(text=run_text, font=font))
        # Markers before the paragraph mark.
        para._children.extend(node for _cp, node in marks.take(start, end + 1))

    def _build_ldm_font(self, cp: CharProps) -> ldm.FossFont:
        font = ldm.FossFont()
        font.bold = cp.bold
        font.italic = cp.italic
        font.strike_through = cp.strikethrough
        font.underline = cp.underline
        font.superscript = cp.superscript
        font.subscript = cp.subscript
        font.all_caps = cp.all_caps
        font.small_caps = cp.small_caps
        font.hidden = cp.hidden
        font.emboss = cp.emboss
        font.engrave = cp.engrave
        font.outline = cp.outline
        font.shadow = cp.shadow
        font.kerning = cp.kerning
        font.bold_bi = cp.bold_bi
        font.italic_bi = cp.italic_bi
        font.no_proofing = cp.no_proofing

        if cp.font_index >= 0 and cp.font_index in self._fonts:
            font.name = self._fonts[cp.font_index]
        elif self._default_font_index in self._fonts:
            font.name = self._fonts[self._default_font_index]
        if cp.font_index_far_east >= 0 and cp.font_index_far_east in self._fonts:
            fe_name = self._fonts[cp.font_index_far_east]
            if fe_name != font.name:
                font.name_far_east = fe_name
        font.size = cp.font_size if cp.font_size > 0 else _DEFAULT_FONT_SIZE_PT
        font.color = cp.color if cp.color else "Color [Empty]"
        font.highlight_color = cp.highlight_color if cp.highlight_color else "Color [Empty]"
        if cp.locale_id:
            font.locale_id = cp.locale_id
        if cp.locale_id_bi:
            font.locale_id_bi = cp.locale_id_bi
        if cp.locale_id_far_east:
            font.locale_id_far_east = cp.locale_id_far_east

        if cp.style_index >= 0 and cp.style_index in self._styles:
            font.style_name = self._styles[cp.style_index]
            sid = resolve_style_identifier(font.style_name, font.style_name)
            if sid >= 0:
                font.style_identifier = sid
        else:
            font.style_name = "Default Paragraph Font"
        return font

    # -- textbox injection (cover page) ---------------------------------------

    def _inject_textbox_content(self, body_children: list) -> None:
        """Inject textbox and fill-shape content using structural data.

        Uses FTXBXS (PlcftxbxTxt) to map shape IDs to textbox text
        ranges, and Escher ChildAnchor/Spgr records for child shape
        positions.  No font-size or position-ratio heuristics.

        Known approximation (not Word's rule; kept because no test document
        has a text box elsewhere): only text boxes anchored before the first
        page break are injected ("cover page"), each is positioned in mm with
        wrap ``NONE`` whatever its SPA ``wr`` says, a page/margin-anchored one
        goes into the first body paragraph, and a box wider than the page
        (less 5 mm) and taller than the page width is dropped as a background.
        The general rule would place every text box like a picture: its SPA
        frame (:meth:`_keep_anchor_frame`), its wrap and its anchor paragraph.
        """
        txbx_start = self._ccp_text + self._ccp_ftn + self._ccp_hdd
        txbx_end = txbx_start + self._ccp_txbx
        if txbx_end > len(self._text):
            return

        # SPA lookup by shape ID
        spa_by_spid = {a.spid: a for a in self._body_shape_anchors}

        # Page dimensions
        sec = self._section_props[0] if self._section_props else {}
        page_w_mm = sec.get("page_width", _DEFAULT_PAGE_WIDTH_PT) * _PT_TO_MM

        # Find page-break CP for cover page boundary
        pb_cp = -1
        for i, ch in enumerate(self._text[: self._ccp_text]):
            if ch == "\x0c":
                pb_cp = i
                break

        # Find attachment paragraphs
        first_para = None
        pb_para = None
        cover_paras: list = []
        for child in body_children:
            if child.type != "Paragraph":
                continue
            if first_para is None:
                first_para = child
            cover_paras.append(child)
            if any("\f" in (r.text or "") for r in child.runs):
                pb_para = child
                break

        attach_para = first_para
        if attach_para is None:
            return

        # Build a unified shape→(cp_start, cp_end) mapping from
        # PlcftxbxTxt if available, otherwise from FOpt txid.
        # A PlcftxbxTxt story ends with one more paragraph mark that only terminates the story (MS-DOC 2.3.6
        # Textboxes); the range handed on stops before it, as a txid block does.
        story_map = {spid: (s, e - 1) for spid, (s, e) in self._textbox_stories.items()}
        if not story_map and self._shape_txid_map:
            story_map = self._build_stories_from_txid(txbx_start, txbx_end)

        # --- Phase 1: Fill shapes using Escher ChildAnchor positions ---
        # Emitted first so textbox content renders on top.
        fill_shapes = [
            (spid, props)
            for spid, props in self._shape_line_map.items()
            if props.fill_color_rgb and spid not in spa_by_spid
        ]
        handled_spids: set[int] = set()
        if fill_shapes:
            handled_spids = self._inject_fill_shapes_from_escher(
                fill_shapes,
                spa_by_spid,
                txbx_start,
                page_w_mm,
                attach_para,
                story_map,
            )

        # --- Phase 2: Textbox shapes (skip those handled as fill shapes) ---
        for shape_id, (cp_start, cp_end) in story_map.items():
            if shape_id in handled_spids:
                continue
            # Position: use SPA if the shape has an entry, otherwise
            # use ChildAnchor + group transform for group children.
            anchor = spa_by_spid.get(shape_id)

            if anchor:
                # Only process cover-page shapes
                if pb_cp >= 0 and anchor.cp > pb_cp:
                    continue
                # Skip full-page background shapes
                w_mm = anchor.width * _PT_TO_MM
                h_mm = anchor.height * _PT_TO_MM
                if w_mm > page_w_mm - 5 and h_mm > page_w_mm:
                    continue
                left_mm, top_mm = self._spa_to_page_mm(anchor)
            else:
                # Child shape — compute position from ChildAnchor
                child_anchor = self._child_anchors.get(shape_id)
                parent_spid = self._child_to_parent.get(shape_id)
                if not child_anchor or not parent_spid:
                    continue
                group = self._group_info.get(parent_spid)
                parent_spa = spa_by_spid.get(parent_spid)
                if not group or not parent_spa:
                    continue
                grp_w = group.coord_right - group.coord_left
                grp_h = group.coord_bottom - group.coord_top
                if grp_w <= 0 or grp_h <= 0:
                    continue
                abs_l, abs_t = self._spa_to_page_mm(parent_spa)
                pw = parent_spa.width * _PT_TO_MM
                ph = parent_spa.height * _PT_TO_MM
                left_mm = abs_l + (child_anchor.left - group.coord_left) / grp_w * pw
                top_mm = abs_t + (child_anchor.top - group.coord_top) / grp_h * ph
                w_mm = (child_anchor.right - child_anchor.left) / grp_w * pw
                h_mm = (child_anchor.bottom - child_anchor.top) / grp_h * ph

            abs_start = txbx_start + cp_start
            abs_end = txbx_start + cp_end
            if abs_end > len(self._text):
                continue

            tb_paras = self._build_textbox_paragraphs(abs_start, abs_end)
            if not tb_paras:
                continue

            shape = ldm.FossShape()
            shape.has_image = False
            shape.is_inline = False
            shape._is_positioned = True
            # Cover-page textboxes are absolutely positioned and must not
            # reflow the body text they sit over (Word renders them
            # ``position:absolute``).  ``SQUARE`` wrap would push the
            # cover heading paragraph down the page; use ``NONE``.
            shape.wrap_type = FossWrapType.NONE
            shape._page_left_mm = left_mm
            shape._page_top_mm = top_mm
            shape.width = w_mm
            shape.height = h_mm
            text_box: dict = {"paragraphs": tb_paras}
            # Carry the textbox's internal text margins (Escher FOpt
            # dxTextLeft/Top/Right/Bottom) so the writer reproduces the
            # cover banner's indent instead of falling back to Word's
            # default 0.1" inset.
            insets_emu = self._shape_textbox_insets.get(shape_id)
            if insets_emu is not None:
                text_box["insets_mm"] = tuple(v / _EMU_PER_MM for v in insets_emu)
            shape.text_box = text_box

            host = attach_para
            if anchor is not None and anchor.by == SPA_BY_PARAGRAPH:
                # Offsets from the anchor paragraph: put the shape in it.
                self._keep_paragraph_anchor(shape, anchor)
                host = self._paragraph_at_cp(cover_paras, anchor.cp) or attach_para
            if host is pb_para:
                # Before the break: the shape belongs to the cover page.
                host._children.insert(self._page_break_index(host), shape)
            else:
                host._children.append(shape)

    @staticmethod
    def _paragraph_at_cp(paras: list, cp: int) -> Optional[ldm.FossParagraph]:
        """The paragraph of *paras* (in document order) that holds *cp*: the last one
        starting at or before it; of several starting there the first."""
        found, found_cp = None, -1
        for para in paras:
            start = getattr(para, "_cp_start", -1)
            if found_cp < start <= cp:
                found, found_cp = para, start
        return found

    @staticmethod
    def _page_break_index(para: ldm.FossParagraph, n_before: int = 0) -> int:
        """Index of the page-break run in *para* that follows its first *n_before* page breaks
        (its length if there is none)."""
        for i, node in enumerate(para._children):
            if isinstance(node, ldm.FossRun) and "\f" in (node.text or ""):
                if n_before <= 0:
                    return i
                n_before -= node.text.count("\f")
        return len(para._children)

    def _build_stories_from_txid(
        self, txbx_start: int, txbx_end: int
    ) -> dict[int, tuple[int, int]]:
        """Build shape→(cp_start, cp_end) mapping using FOpt txid.

        When PlcftxbxTxt is absent, split the textbox text stream into
        stories by finding content blocks separated by empty paragraphs.
        Each content block maps to a story index from ``_shape_txid_map``.
        """
        text = self._text[txbx_start:txbx_end]
        if not text:
            return {}

        # Split into paragraphs and find content block boundaries.
        # A content block is a maximal run of paragraphs containing
        # at least one non-empty paragraph, separated from other blocks
        # by one or more empty paragraphs.
        paragraphs: list[tuple[int, int, str]] = []  # (cp_start, cp_end, text)
        pos = 0
        for line in text.split("\r"):
            cp_end = pos + len(line)
            paragraphs.append((pos, cp_end, clean_control_chars(line).strip()))
            pos = cp_end + 1  # +1 for the \r

        # Identify content blocks
        blocks: list[tuple[int, int]] = []  # (cp_start, cp_end) for each block
        block_start = -1
        block_end = -1
        for cp_start, cp_end, txt in paragraphs:
            if txt:
                if block_start < 0:
                    block_start = cp_start
                block_end = cp_end
            else:
                if block_start >= 0:
                    blocks.append((block_start, block_end))
                    block_start = -1
                    block_end = -1
        if block_start >= 0:
            blocks.append((block_start, block_end))

        # Map blocks to shapes via txid story indices
        # Sort shapes by story index to align with block order
        sorted_shapes = sorted(self._shape_txid_map.items(), key=lambda x: x[1])

        result: dict[int, tuple[int, int]] = {}
        for i, (spid, _story_idx) in enumerate(sorted_shapes):
            if i < len(blocks):
                result[spid] = blocks[i]
        return result

    def _build_textbox_paragraphs(self, abs_start: int, abs_end: int) -> list:
        """Build LDM paragraphs from a textbox text range (empty paragraphs included, as in the story)."""
        paras: list[ldm.FossParagraph] = []
        line_pos = abs_start
        lines = self._text[abs_start:abs_end].split("\r")
        if len(lines) > 1 and not lines[-1]:
            lines.pop()  # nothing after the last paragraph mark
        for line in lines:
            line_end = line_pos + len(line)
            para = ldm.FossParagraph()
            props = self._get_para_props_at(line_pos)
            para.paragraph_format = self._resolve_ldm_paragraph_format(props)
            style_cp = self._resolve_char_props(props.istd)
            para.paragraph_format.paragraph_break_font = self._font_at(style_cp, line_end)
            self._append_inline_nodes(para, line_pos, line_end, style_cp)
            paras.append(para)
            line_pos = line_end + 1
        if not any(p.runs for p in paras):
            return []
        return paras

    def _inject_fill_shapes_from_escher(
        self,
        fill_shapes: list,
        spa_by_spid: dict,
        txbx_start: int,
        page_w_mm: float,
        attach_para: object,
        story_map: dict[int, tuple[int, int]],
    ) -> set[int]:
        """Inject fill shapes using ChildAnchor + Spgr coordinate transform.

        Each fill shape is a child of a group shape.  Its page position
        is computed by mapping ChildAnchor coordinates through the parent
        group's Spgr coordinate system and SPA page extent.

        Returns set of shape IDs handled (so Phase 2 can skip them).
        """
        handled: set[int] = set()

        for spid, props in fill_shapes:
            r, g, b = props.fill_color_rgb
            color_str = f"Color [A=255, R={r}, G={g}, B={b}]"

            # Compute position from ChildAnchor + parent group transform
            child_anchor = self._child_anchors.get(spid)
            parent_spid = self._child_to_parent.get(spid)
            if not child_anchor or not parent_spid:
                continue

            group = self._group_info.get(parent_spid)
            parent_spa = spa_by_spid.get(parent_spid)
            if not group or not parent_spa:
                continue

            grp_w = group.coord_right - group.coord_left
            grp_h = group.coord_bottom - group.coord_top
            if grp_w <= 0 or grp_h <= 0:
                continue

            abs_left, abs_top = self._spa_to_page_mm(parent_spa)
            parent_w_mm = parent_spa.width * _PT_TO_MM
            parent_h_mm = parent_spa.height * _PT_TO_MM

            bar = ldm.FossShape()
            bar.is_inline = False
            bar._is_positioned = True
            bar.wrap_type = FossWrapType.NONE
            bar.fill_color = color_str
            bar._page_left_mm = abs_left + (child_anchor.left - group.coord_left) / grp_w * parent_w_mm
            bar._page_top_mm = abs_top + (child_anchor.top - group.coord_top) / grp_h * parent_h_mm
            bar.width = (child_anchor.right - child_anchor.left) / grp_w * parent_w_mm
            bar.height = (child_anchor.bottom - child_anchor.top) / grp_h * parent_h_mm

            # Attach textbox text if this fill shape has a story entry
            if spid in story_map:
                cp_start, cp_end = story_map[spid]
                abs_s = txbx_start + cp_start
                abs_e = txbx_start + cp_end
                if abs_e <= len(self._text):
                    tb_paras = self._build_textbox_paragraphs(abs_s, abs_e)
                    if tb_paras:
                        bar.text_box = {"paragraphs": tb_paras}
                        # Cover-page banner text sits at the top of its fill
                        # rectangle (the band extends solid below the text),
                        # matching Word's default top text-anchor — not the
                        # page-bottom.
                        bar.text_box_anchor = 0  # top-anchored
                        # Its own text margins (FOpt dxTextLeft/...), as for
                        # the free-standing textboxes below.
                        insets_emu = self._shape_textbox_insets.get(spid)
                        if insets_emu is not None:
                            bar.text_box["insets_mm"] = tuple(v / _EMU_PER_MM for v in insets_emu)
                handled.add(spid)

            attach_para._children.append(bar)

        return handled

    # -- headers & footers ----------------------------------------------------

    def _build_hf_line_nodes(self, line_start: int, line_end: int, style_cp: CharProps):
        """Build the run / field nodes of one header or footer text line (see :meth:`_append_inline_nodes`)."""
        holder = ldm.FossParagraph()
        self._append_inline_nodes(holder, line_start, line_end, style_cp)
        return holder._children

    def _build_ldm_headers_footers(self) -> list[list[ldm.FossHeaderFooter]]:
        """The header / footer stories of every section (one list per section, PlcfHdd order).

        A zero-length story is absent: the section continues the previous section's story of that type
        (Word's "Link to Previous"), so no HeaderFooter is made for it. A story holding only paragraph marks
        is the section's own blank story.
        """
        stories: list[list[ldm.FossHeaderFooter]] = [[] for _ in self._section_props] or [[]]
        if not self._hdd_cps or self._ccp_hdd == 0:
            return stories

        hdd_base = self._ccp_text + self._ccp_ftn
        # The last CP pair closes the header text (a guard paragraph mark), it is not a story.
        n_stories = len(self._hdd_cps) - 2
        # Header paragraphs by the CP of the shape anchors they hold (PlcSpaHdr CPs
        # count from the start of the header/footer text).
        anchor_cps = {hdd_base + anchor.cp for anchor in self._hdr_shape_anchors}
        anchor_paras: dict[int, ldm.FossParagraph] = {}
        # (story CP range, section index, story) to place the shapes anchored in the header text
        ranges: list[tuple[int, int, int, ldm.FossHeaderFooter]] = []
        for sec_i, sec_stories in enumerate(stories):
            for k, hf_type in enumerate(_HDD_SECTION_STORIES):
                idx = _HDD_SEPARATOR_STORIES + sec_i * len(_HDD_SECTION_STORIES) + k
                if idx >= n_stories:
                    break
                region_start = hdd_base + self._hdd_cps[idx]
                region_end = min(hdd_base + self._hdd_cps[idx + 1], len(self._text))
                if region_start >= region_end:
                    continue
                hf = ldm.FossHeaderFooter(
                    header_footer_type=hf_type,
                    children=self._build_hf_story(region_start, region_end, anchor_cps, anchor_paras),
                )
                sec_stories.append(hf)
                ranges.append((region_start, region_end, sec_i, hf))

        for anchor in self._hdr_shape_anchors:
            cp = hdd_base + anchor.cp
            owner = next(((sec_i, hf) for lo, hi, sec_i, hf in ranges if lo <= cp < hi), None)
            if owner is None:
                continue
            sec_i, hf = owner
            # SPA coords are relative to the text column / header band
            # — convert to absolute page positions (mm).
            props = self._section_props[sec_i] if sec_i < len(self._section_props) else {}
            margin_left_pt = props.get("left_margin", 54.0)
            hdr_dist_pt = props.get("header_distance", 36.0)

            shape = self._build_image_shape(anchor, positioned=True)
            if shape:
                if not hf.children:
                    continue
                shape._page_left_mm = (margin_left_pt + anchor.left) * _PT_TO_MM
                shape._page_top_mm = (hdr_dist_pt + anchor.top) * _PT_TO_MM
                # Anchor vertically to the page edge so the logo lands in
                # the header band (header_distance from the page top), not
                # the body top margin.
                shape.relative_vertical_position = REL_V_PAGE
                hf.children[0]._children.append(shape)
                continue

            # Non-image shape: check for line/border properties
            # (e.g. decorative bars under the header text).
            line_props = self._shape_line_map.get(anchor.spid)
            if line_props and line_props.line_color_rgb:
                r, g, b = line_props.line_color_rgb
                color_str = f"Color [A=255, R={r}, G={g}, B={b}]"
                bar = ldm.FossShape()
                bar.has_image = False
                bar.is_inline = False
                bar.width = anchor.width * _PT_TO_MM  # pt -> mm
                bar.height = anchor.height * _PT_TO_MM
                bar._page_left_mm = (margin_left_pt + anchor.left) * _PT_TO_MM
                bar._page_top_mm = (hdr_dist_pt + anchor.top) * _PT_TO_MM
                bar.wrap_type = FossWrapType.NONE
                bar._is_positioned = True
                bar.stroke = ldm.FossBorder(
                    line_style=1,
                    line_width=line_props.line_width_pt,
                    color=color_str,
                )
                host = anchor_paras.get(cp)
                if host is not None:
                    # In its own paragraph the bar stays under the header
                    # text wherever that ends.
                    self._keep_paragraph_anchor(bar, anchor)
                    host._children.append(bar)
                    continue
                # Place in a new empty paragraph, matching the DOCX
                # layout where the bar lives in its own paragraph.
                bar_para = ldm.FossParagraph()
                bar_para.paragraph_format = ldm.FossParagraphFormat(
                    alignment=FossParagraphAlignment.RIGHT
                )
                bar_para._children.append(bar)
                hf.children.append(bar_para)

        return stories

    def _build_hf_story(
        self, region_start: int, region_end: int, anchor_cps: set[int], anchor_paras: dict[int, ldm.FossParagraph]
    ) -> list[ldm.FossParagraph]:
        """Paragraphs of one header / footer story (CP range); blank lines are left out unless they anchor a
        shape. ``anchor_paras`` gets the paragraph of each shape anchor CP the story holds."""
        paras: list[ldm.FossParagraph] = []
        line_pos = region_start
        for raw_line in self._text[region_start:region_end].split("\r"):
            line_start = line_pos
            line_end = line_pos + len(raw_line)
            line_pos = line_end + 1
            hosted = [cp for cp in anchor_cps if line_start <= cp < line_end]
            if not clean_control_chars(evaluate_fields(raw_line)).strip() and not has_page_number_field(raw_line):
                if hosted:
                    # An empty paragraph that only anchors a shape (e.g. the line under
                    # the header text) still takes its place in the header band.
                    para = ldm.FossParagraph()
                    self._apply_own_paragraph_format(para, line_start, line_end)
                    paras.append(para)
                    anchor_paras.update(dict.fromkeys(hosted, para))
                continue
            para = ldm.FossParagraph()
            props = self._get_para_props_at(line_start)
            para.paragraph_format = self._resolve_ldm_paragraph_format(props)
            style_cp = self._resolve_char_props(props.istd)
            children = self._build_hf_line_nodes(line_start, line_end, style_cp)
            if children:
                para._children = children
                paras.append(para)
                anchor_paras.update(dict.fromkeys(hosted, para))
        return paras
