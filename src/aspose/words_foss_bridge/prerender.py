"""Pre-render bridge: port document model -> LDM (FOSS light document model).

LDM is the input of the FOSS renderers (pdf_writer). It is a *projection* of the port model:
only what is rendered, formatting already resolved.

How it works
------------
* Scalar fields are copied generically: for every field of an LDM pydantic model the same-named
  property of the port object is read (``type`` -> ``type_`` in the port) and converted by the
  LDM annotation: ``Color`` -> ``"Color [A=.., R=.., G=.., B=..]"`` / ``"Color [Empty]"``,
  ``IntEnum`` -> ``int``, nested LDM models -> recursive copy.
* Tree structure (sections, body, paragraphs, runs, tables, headers/footers, styles, lists) is
  built explicitly (``STRUCTURAL`` fields are skipped by the generic copier).
* Values LDM needs but the port does not store directly are computed here: list labels,
  effective tab stops, floating-shape page positions (formula moved from
  ``docx_reader/shapes.py::_anchor_page_origin_mm``).
* Containers LDM does not know (inline/block SDT, SmartTag, CustomXmlMarkup) are unwrapped.

Known gaps are marked ``TODO`` and listed in PLAN.md (stage 3).
"""
from __future__ import annotations

import contextvars
import dataclasses
import enum
import re
import types
import typing
from typing import Any

import aspose.words_foss as aw  # noqa: E402  (port)
from aspose.words_foss.model.fields.fieldtype import FieldType  # noqa: E402  (port, not public)
from aspose.words_foss.model.borders.textureindex import TextureIndex  # noqa: E402  (port, not public)
from aspose.words_foss.model.borders.bordertype import BorderType  # noqa: E402  (port, not public)
from aspose.words_foss.model.formatting import cellattr, tableattr  # noqa: E402  (port, not public)
from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags  # noqa: E402  (port, not public)
from aspose.words_foss.model.text.font import Font as PortFont  # noqa: E402  (port, not public)
from aspose.words_foss.model.drawing.imagetype import ImageType  # noqa: E402  (port, not public)
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition as RelH  # noqa: E402
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition as RelV  # noqa: E402
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment as HAlign  # noqa: E402
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment as VAlign  # noqa: E402
from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor  # noqa: E402  (port, not public)
from aspose.words_foss.model.drawing.wraptype import WrapType  # noqa: E402  (port, not public)
from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType  # noqa: E402  (port, not public)
from aspose.words_foss import light_document_model as ldm  # noqa: E402  (FOSS)
from aspose.words_foss.model.enums.table import FossPreferredWidthType  # noqa: E402  (FOSS, LDM enum)
from aspose.words_foss._visible_runs import HORIZONTAL_RULE_SHAPE_TYPE  # noqa: E402  (FOSS)
from pydantic import BaseModel  # noqa: E402
from aspose.words_foss._conversion_cache import conversion  # noqa: E402  (cache of the port's lookups for one conversion)
from .ldm_fields import UNREAD, Writer  # noqa: E402

COLOR_EMPTY = "Color [Empty]"
COLOR_FORMAT = "Color [A={a}, R={r}, G={g}, B={b}]"
OPAQUE = 255
AUTO_FOREGROUND = (0, 0, 0)
AUTO_BACKGROUND = (255, 255, 255)
BORDER_SLOTS = 6
SRC_RECT_SCALE = 100000  # OOXML srcRect units (1/1000 %) per port crop fraction
PORT_LINE_BREAK = "\x0b"
PORT_COLUMN_BREAK = "\x0e"
LDM_LINE_BREAK = "\n"
LDM_COLUMN_BREAK = "\v"
MM_PER_PT = 25.4 / 72.0
DEFAULT_PAGE_HEIGHT_MM = 297.0
DEFAULT_LEFT_MARGIN_MM = 19.05
DEFAULT_TOP_MARGIN_MM = 25.4

# port HeaderFooterType -> LDM header_footer_type (``ldm.HF_*``: 0 / 1 primary header / footer, then first, even)
HF_TYPE = {
    HeaderFooterType.HEADER_PRIMARY: ldm.HF_HEADER_PRIMARY, HeaderFooterType.FOOTER_PRIMARY: ldm.HF_FOOTER_PRIMARY,
    HeaderFooterType.HEADER_FIRST: ldm.HF_HEADER_FIRST, HeaderFooterType.FOOTER_FIRST: ldm.HF_FOOTER_FIRST,
    HeaderFooterType.HEADER_EVEN: ldm.HF_HEADER_EVEN, HeaderFooterType.FOOTER_EVEN: ldm.HF_FOOTER_EVEN,
}

# port RelativeHorizontalPosition / RelativeVerticalPosition values (same numbering as LDM)
H_REL_ADD_MARGIN = {RelH.MARGIN, RelH.COLUMN, RelH.CHARACTER, RelH.LEFT_MARGIN}
V_REL_ADD_MARGIN = {RelV.MARGIN, RelV.PARAGRAPH, RelV.LINE, RelV.TOP_MARGIN}
H_REL_PAGE = RelH.PAGE

# Floating table (port TablePr key -> w:tblpPr attribute, value -> attribute text). Default values are
# not written, as in the port's DOCX writer: horzAnchor Column(2), vertAnchor TableDefault(0), Spec None(0).
_TWIPS = str
_ANCHOR_H = {RelH.MARGIN: "margin", RelH.PAGE: "page"}.get
_ANCHOR_V = {RelV.PAGE: "page", RelV.PARAGRAPH: "text"}.get
_SPEC_X = {HAlign.LEFT: "left", HAlign.CENTER: "center", HAlign.RIGHT: "right", HAlign.INSIDE: "inside",
           HAlign.OUTSIDE: "outside"}.get
_SPEC_Y = {VAlign.INLINE: "inline", VAlign.TOP: "top", VAlign.CENTER: "center", VAlign.BOTTOM: "bottom",
           VAlign.INSIDE: "inside", VAlign.OUTSIDE: "outside"}.get
TBLP_PR_ATTRS = (
    (tableattr.FrameDistanceFromLeft, "leftFromText", _TWIPS),
    (tableattr.FrameDistanceFromRight, "rightFromText", _TWIPS),
    (tableattr.FrameDistanceFromTop, "topFromText", _TWIPS),
    (tableattr.FrameDistanceFromBottom, "bottomFromText", _TWIPS),
    (tableattr.RelativeVerticalPosition, "vertAnchor", _ANCHOR_V),
    (tableattr.RelativeHorizontalPosition, "horzAnchor", _ANCHOR_H),
    (tableattr.HorizontalAlignment, "tblpXSpec", _SPEC_X),
    (tableattr.FrameLeft, "tblpX", lambda v: str(v + 1)),
    (tableattr.VerticalAlignment, "tblpYSpec", _SPEC_Y),
    (tableattr.FrameTop, "tblpY", lambda v: str(v + 1)),
)
# LDM border slot (BorderType: Bottom, Left, Right, Top) -> the cell attribute that sets that side
CELL_BORDER_ATTRS = ((int(BorderType.BOTTOM), cellattr.BorderBottom), (int(BorderType.LEFT), cellattr.BorderLeft),
                     (int(BorderType.RIGHT), cellattr.BorderRight), (int(BorderType.TOP), cellattr.BorderTop))

# port TextBoxAnchor -> LDM text_box_anchor (FOSS reader: wps:bodyPr/@anchor t/ctr/b -> 0/1/2); the rest are top
LDM_ANCHOR_TOP, LDM_ANCHOR_MIDDLE, LDM_ANCHOR_BOTTOM = 0, 1, 2
TEXT_BOX_ANCHOR = {TextBoxAnchor.MIDDLE: LDM_ANCHOR_MIDDLE, TextBoxAnchor.MIDDLE_CENTERED: LDM_ANCHOR_MIDDLE,
                   TextBoxAnchor.BOTTOM: LDM_ANCHOR_BOTTOM, TextBoxAnchor.BOTTOM_CENTERED: LDM_ANCHOR_BOTTOM,
                   TextBoxAnchor.BOTTOM_BASELINE: LDM_ANCHOR_BOTTOM,
                   TextBoxAnchor.BOTTOM_CENTERED_BASELINE: LDM_ANCHOR_BOTTOM}
# Frame (w:framePr) values the FOSS reader stores differently from the port (docx_reader field_mappings
# FRAME_HANCHOR_MAP / FRAME_WRAP_MAP): hAnchor="text" is the port's Column, the reader's 3; wrap="auto" (and no
# wrap) is the port's Inline, the reader's 2 (around).
FRAME_H_REL = {RelH.COLUMN: 3}
FRAME_WRAP = {WrapType.INLINE: 2}
# Anchor fields of a top-level GroupShape that the FOSS reader copies onto every flattened child.
GROUP_ANCHOR_FIELDS = ("wrap_type", "relative_horizontal_position", "relative_vertical_position",
                       "horizontal_alignment", "vertical_alignment", "behind_text", "allow_overlap",
                       "is_layout_in_cell", "anchor_locked")

# port ImageType values pdf_writer (fpdf2/Pillow) cannot draw
UNRENDERABLE_IMAGE_TYPES = {ImageType.EMF, ImageType.WMF, ImageType.PICT, ImageType.EPS}

# Fields filled explicitly (tree structure / special conversions), never by the generic copier.
STRUCTURAL = {
    "sections", "body", "headers_footers", "children", "paragraphs", "tables", "rows", "cells",
    "styles", "lists", "list_levels", "overrides", "borders", "tab_stops", "image_data",
    "text_box", "list_format", "list_label", "text_columns", "columns", "doc_defaults_font",
    "table_style_format", "table_style_properties", "frame_format", "conditional_style",
    "paragraph_break_font", "stroke", "type",
}

_PORT_NAME = {"type": "type_"}

# port PreferredWidthType (AUTO / PERCENT / POINTS = 1 / 2 / 3) -> LDM FossPreferredWidthType (0 / 1 / 2). The generic
# copier cannot do it: ``type`` is STRUCTURAL (node type names) and the two enums are numbered differently.
PREFERRED_WIDTH_TYPE = {aw.tables.PreferredWidthType.AUTO: FossPreferredWidthType.AUTO,
                        aw.tables.PreferredWidthType.PERCENT: FossPreferredWidthType.PERCENT,
                        aw.tables.PreferredWidthType.POINTS: FossPreferredWidthType.POINTS}

# Port node classes whose children are lifted into the parent (containers LDM does not model).
INLINE_CONTAINERS = {"StructuredDocumentTag", "SmartTag", "CustomXmlMarkup", "StructuredDocumentTagRangeStart"}
BLOCK_CONTAINERS = {"StructuredDocumentTag", "CustomXmlMarkup"}


# ---------------------------------------------------------------- context

@dataclasses.dataclass
class Ctx:
    page_setup: Any = None          # port PageSetup of the current section
    mode: str = "body"              # body | header | footer
    first_section: bool = True
    # open fields of the story: [FieldType, result reached] (fields - e.g. TOC - span paragraphs)
    fields: list = dataclasses.field(default_factory=list)
    math_as_text: bool = False      # OfficeMath as its runs (Markdown OfficeMathExportMode.Text), else dropped


# ---------------------------------------------------------------- value conversion

def color_str(c: Any) -> str:
    if c is None or getattr(c, "is_empty", False):
        return COLOR_EMPTY
    return COLOR_FORMAT.format(a=c.a, r=c.r, g=c.g, b=c.b)


def _is_color(v: Any) -> bool:
    return type(v).__name__ == "Color" and hasattr(v, "is_empty")


def _unwrap(ann: Any) -> Any:
    """Optional[X] / X | None -> X."""
    args = [a for a in typing.get_args(ann) if a is not type(None)]
    if typing.get_origin(ann) in (typing.Union, types.UnionType) and len(args) == 1:
        return args[0]
    return ann


_MISSING = object()
_FIELDS: dict[type, list[tuple[str, str, Any, bool, Any]]] = {}


def preferred_width(pw) -> "ldm.FossPreferredWidth":
    """LDM preferred width (table ``w:tblW``, cell ``w:tcW``) of a port PreferredWidth: unit and value (percent or
    points)."""
    return ldm.FossPreferredWidth(type=PREFERRED_WIDTH_TYPE.get(pw.type_, FossPreferredWidthType.AUTO),
                                  value=float(pw.value))


def _make_converter(ann: Any, is_model: bool):
    if ann is ldm.FossPreferredWidth:
        return preferred_width
    if is_model:
        return lambda v, a=ann: copy_model(a, v)
    if ann is str:
        return lambda v: color_str(v) if _is_color(v) else str(v)
    if ann is bool:
        return bool
    if ann is int:
        return int
    if ann is float:
        return float
    if ann is bytes:
        return bytes
    return None


def _get_fields(cls: type[BaseModel]) -> list[tuple[str, str, Any, bool, Any]]:
    fields = _FIELDS.get(cls)
    if fields is None:
        hints = typing.get_type_hints(cls, vars(ldm))
        fields = []
        for name in cls.model_fields:
            if name in STRUCTURAL:
                continue
            ann = _unwrap(hints[name])
            is_model = isinstance(ann, type) and issubclass(ann, BaseModel)
            conv = _make_converter(ann, is_model)
            fields.append((name, _PORT_NAME.get(name, name), ann, is_model, conv))
        _FIELDS[cls] = fields
    return fields


def convert(value: Any, ann: Any, is_model: bool = False) -> Any:
    if value is None:
        return None
    if ann is ldm.FossPreferredWidth:
        return preferred_width(value)
    if is_model:
        return copy_model(ann, value)
    if ann is str:
        return color_str(value) if _is_color(value) else str(value)
    if ann is bool:
        return bool(value)
    if ann is int:
        return int(value)
    if ann is float:
        return float(value)
    if ann is bytes:
        return bytes(value)
    return value


# Style names the LDM being built refers to (filled by copy_model inside to_ldm).
_STYLE_NAMES: contextvars.ContextVar[set | None] = contextvars.ContextVar("bridge_style_names", default=None)


# Writer of the save the LDM is built for (None: every field), set by to_ldm.
_WRITER: contextvars.ContextVar[Writer | None] = contextvars.ContextVar("bridge_writer", default=None)
# to_ldm(link_local_images=...)
_LINK_LOCAL_IMAGES: contextvars.ContextVar[bool] = contextvars.ContextVar("bridge_link_local_images", default=False)
_WRITER_FIELDS: dict[tuple[type, Writer], list] = {}


def _fields_for(cls: type[BaseModel]) -> list:
    """Fields of ``cls`` to copy, less those the current save's writer never reads."""
    writer = _WRITER.get()
    if writer is None:
        return _get_fields(cls)
    fields = _WRITER_FIELDS.get((cls, writer))
    if fields is None:
        unread = UNREAD[writer].get(cls.__name__, ())
        fields = _WRITER_FIELDS[(cls, writer)] = [f for f in _get_fields(cls) if f[0] not in unread]
    return fields


def _reads(cls: type[BaseModel], name: str) -> bool:
    """Whether the current save's writer reads field ``name`` of ``cls``."""
    writer = _WRITER.get()
    return writer is None or name not in UNREAD[writer].get(cls.__name__, ())


def copy_model(cls: type[BaseModel], src: Any, **explicit: Any) -> BaseModel:
    """Build an LDM model of type ``cls`` from port object ``src`` (generic scalar copy)."""
    data: dict[str, Any] = {}
    for name, port_name, _ann, _is_model, conv in _fields_for(cls):
        if name in explicit:
            continue
        try:
            v = getattr(src, port_name, _MISSING)
        except Exception:  # noqa: BLE001 - missing / throwing port property: keep LDM default
            continue
        if v is _MISSING:
            continue
        if v is None:  # as convert(None, ...): the field gets None explicitly
            data[name] = None
            continue
        if callable(v) and not isinstance(v, enum.Enum):  # a port method of the same name: not a value
            continue
        try:
            data[name] = conv(v) if conv is not None else v
        except (TypeError, ValueError):
            continue
    if explicit:
        data.update(explicit)
    names = _STYLE_NAMES.get()
    if names is not None and data.get("style_name"):
        names.add(data["style_name"])
    return cls(**data)


# ---------------------------------------------------------------- tree helpers

def kids(node):
    c = node.first_child
    while c is not None:
        yield c
        c = c.next_sibling


def _name(n) -> str:
    return type(n).__name__


def borders(coll, slots: int = BORDER_SLOTS) -> list:
    out = []
    for i in range(slots):
        try:
            b = coll[i]
        except Exception:  # noqa: BLE001
            b = None
        while b is not None and getattr(b, "is_inherited", False):
            b = b.inherited
        out.append(copy_model(ldm.FossBorder, b) if b is not None else ldm.FossBorder(color=COLOR_EMPTY))
    return out


# Percent patterns (and solid = 100 %) of TextureIndex: the share of the foreground colour in the pattern.
TEXTURE_PERCENT = {int(TextureIndex.TEXTURE_SOLID): 100.0}
for _n, _v in TextureIndex.__members__.items():
    _m = re.fullmatch(r"TEXTURE_(\d+)(?:PT(\d))?_PERCENT", _n)
    if _m:
        TEXTURE_PERCENT[int(_v)] = int(_m[1]) + int(_m[2] or 0) / 10


def shading(sh) -> "ldm.FossShading":
    while sh is not None and getattr(sh, "is_inherited", False):
        sh = sh.inherited
    out = copy_model(ldm.FossShading, sh)
    pct = TEXTURE_PERCENT.get(int(sh.texture))
    if pct is not None:
        # APPROXIMATION (flat average of a pattern): LDM has no pattern, so hand over the colour Word shows - the
        # foreground (auto = black) mixed over the background (auto = white) by the pattern's percentage, the
        # ST_Shd pctNN value (pct20 on auto/auto = #CCCCCC, as AW draws it). Hatch patterns are not drawn.
        fg, bg = sh.foreground_pattern_color, sh.background_pattern_color
        fg = AUTO_FOREGROUND if fg.is_empty else (fg.r, fg.g, fg.b)
        bg = AUTO_BACKGROUND if bg.is_empty else (bg.r, bg.g, bg.b)
        r, g, b = (round(f * pct / 100 + k * (1 - pct / 100)) for f, k in zip(fg, bg, strict=True))
        out.background_pattern_color = COLOR_FORMAT.format(a=OPAQUE, r=r, g=g, b=b)
    return out


def _shading_of(cls: type[BaseModel], fmt) -> "ldm.FossShading":
    """Shading of port format ``fmt``; the default one when the current save's writer does not read it."""
    return shading(fmt.shading) if _reads(cls, "shading") else ldm.FossShading()


def font(f) -> "ldm.FossFont":
    return copy_model(ldm.FossFont, f, shading=_shading_of(ldm.FossFont, f))


def tab_stops(stops) -> "ldm.FossTabStopCollection":
    out = ldm.FossTabStopCollection()
    for t in stops:
        out.tab_stops.append(copy_model(ldm.FossTabStop, t))
    return out


def _iter_coll(coll):
    for i in range(coll.count):
        yield coll[i]


def para_format(pf, effective_tabs=None) -> "ldm.FossParagraphFormat":
    stops = effective_tabs if effective_tabs is not None else _iter_coll(pf.tab_stops)
    return copy_model(
        ldm.FossParagraphFormat, pf,
        shading=_shading_of(ldm.FossParagraphFormat, pf),
        borders=borders(pf.borders),
        tab_stops=tab_stops(stops),
    )


# ---------------------------------------------------------------- shapes

def page_origin_mm(sh, ctx: Ctx) -> tuple[float, float]:
    """Page position (mm) of a floating shape - the formula of FOSS ``_anchor_page_origin_mm``."""
    ps = ctx.page_setup
    left_margin = ps.left_margin * MM_PER_PT if ps else DEFAULT_LEFT_MARGIN_MM
    top_margin = ps.top_margin * MM_PER_PT if ps else DEFAULT_TOP_MARGIN_MM
    header_distance = ps.header_distance * MM_PER_PT if ps and ps.header_distance else top_margin / 2.0
    footer_distance = ps.footer_distance * MM_PER_PT if ps and ps.footer_distance else top_margin / 2.0
    page_height = ps.page_height * MM_PER_PT if ps and ps.page_height else DEFAULT_PAGE_HEIGHT_MM

    x = float(sh.left) * MM_PER_PT
    y = float(sh.top) * MM_PER_PT
    if int(sh.relative_horizontal_position) in H_REL_ADD_MARGIN:
        x += left_margin
    if int(sh.relative_vertical_position) in V_REL_ADD_MARGIN:
        if ctx.mode == "header":
            y += header_distance
        elif ctx.mode == "footer":
            y += page_height - footer_distance
        else:
            y += top_margin
    return x, y


def picture_name(sh) -> str:
    """<pic:cNvPr name> of a DrawingML picture (the FOSS reader names images by it), '' for VML/other."""
    try:
        return str(sh.dml_node.non_visual_pr.nv_drawing_properties.name or "")
    except AttributeError:
        return ""


def is_local_image(sh) -> bool:
    """A picture embedded from a relative address of a Markdown source."""
    link = sh.image_data.source_full_name
    if not link or sh.document.original_load_format != aw.LoadFormat.MARKDOWN:
        return False
    from .local_images import is_relative_path
    return is_relative_path(link)


def image_data(sh) -> "ldm.FossImageData | None":
    idata = sh.image_data
    raw = idata.image_bytes
    link = str(idata.source_full_name or "")
    is_local = bool(raw) and is_local_image(sh)
    if not raw or is_local and _LINK_LOCAL_IMAGES.get():
        if not link:
            return None
        # Linked picture ("Link to File", INCLUDEPICTURE \d): FOSS keeps it with empty bytes and the link as source;
        # md_writer writes ![alt](link), pdf_writer the text; no bytes, so no type (port derives it via UriUtil).
        return ldm.FossImageData(source_full_name=link, image_bytes=b"")
    return ldm.FossImageData(
        # why: files in images_folder would overwrite each other if named after a/logo.png and b/logo.png
        source_full_name=("" if is_local else link) or picture_name(sh) or str(sh.name or ""),
        image_type=int(idata.image_type),
        image_bytes=bytes(raw),
        crop_left=float(idata.crop_left) * SRC_RECT_SCALE, crop_top=float(idata.crop_top) * SRC_RECT_SCALE,
        crop_right=float(idata.crop_right) * SRC_RECT_SCALE, crop_bottom=float(idata.crop_bottom) * SRC_RECT_SCALE,
    )


def shape(sh, ctx: Ctx, group_rect: "tuple | None" = None) -> "ldm.FossShape | None":
    """LDM shape for a port Shape; ``group_rect`` = page (left, top, width, height) in mm of a GroupShape child."""
    hr = getattr(sh, "horizontal_rule", None)
    if hr is not None and hr.on:
        # Horizontal rule (<v:rect o:hr="t">): FOSS models it as a plain rectangle (shape_type 1, no picture, no
        # text box) - md_writer writes "---" for it (_visible_runs.is_horizontal_rule_shape).
        out = ldm.FossShape()
        out.shape_type = HORIZONTAL_RULE_SHAPE_TYPE
        out.has_image = False
        out.is_inline = bool(sh.is_inline)
        out.width, out.height = float(sh.width), float(sh.height)
        return out
    has_image = bool(sh.has_image) or bool(sh.image_data is not None and sh.image_data.is_link_only
                                           and sh.image_data.source_full_name)
    if has_image and sh.image_data.image_bytes and int(sh.image_data.image_type) in UNRENDERABLE_IMAGE_TYPES \
            and not (_LINK_LOCAL_IMAGES.get() and is_local_image(sh)):
        has_image = False  # TODO: rasterize metafiles (FOSS reader skips OLE previews entirely)
    # The text box story: its paragraphs and tables in document order (block containers - SDT, CustomXml - are
    # unwrapped, as in the body). LDM ``text_box["paragraphs"]`` is that ordered block list, as ``FossBody.children``
    # (a text box can hold a table; the FOSS reader kept only the paragraphs).
    text_paras = block_children(sh, ctx)
    fill = color_str(sh.fill_color) if sh.filled else COLOR_EMPTY
    # FOSS reader (wps): a floating shape with neither picture nor text is kept when it has a fill or an outline
    # (cover-page bands, separator lines) and drawn by pdf_writer as a rectangle / line. Shapes that had a
    # picture pdf_writer cannot draw stay dropped.
    drawn = not has_image and not sh.has_image and not (sh.is_inline and group_rect is None) \
        and (fill != COLOR_EMPTY or bool(sh.stroked))
    if not has_image and not text_paras and not drawn:
        return None  # FOSS reader drops shapes that have neither a picture, nor text, nor fill/outline
    out = copy_model(ldm.FossShape, sh)
    out.has_image = has_image
    out.is_inline = bool(sh.is_inline) and group_rect is None
    out.width = float(sh.width)
    out.height = float(sh.height)
    if has_image:
        out.image_data = image_data(sh)
    else:
        out.fill_color = fill
        if sh.stroked:
            out.stroke = ldm.FossBorder(line_style=1, line_width=float(sh.stroke_weight),
                                        color=color_str(sh.stroke_color))
    if text_paras:
        out.text_box = {"paragraphs": text_paras}
        if not has_image:  # FOSS reader (wps text box): insets in mm, used by pdf_writer
            tb = sh.text_box
            out.text_box["insets_mm"] = tuple(float(getattr(tb, f"internal_margin_{s}")) * MM_PER_PT
                                              for s in ("left", "top", "right", "bottom"))
            out.text_box_anchor = TEXT_BOX_ANCHOR.get(int(tb.vertical_anchor), LDM_ANCHOR_TOP)
    if group_rect is not None:
        # child of a flattened GroupShape: always page-positioned, size in mm (FOSS convention)
        out._page_left_mm, out._page_top_mm, out.width, out.height = group_rect
        out._is_positioned = True
    elif out.is_inline:
        # FOSS leaves anchor metadata at defaults for inline pictures
        out.relative_horizontal_position = out.relative_vertical_position = 0
        out.left = out.top = 0.0
    else:
        out._page_left_mm, out._page_top_mm = page_origin_mm(sh, ctx)
        # FOSS reader: DrawingML shapes and text boxes (wps) are always page-positioned; pictures only in
        # headers/footers and page-relative anchors on the first page.
        promote = ctx.mode != "body" or not has_image or (
            # FOSS promotes page-relative body anchors on the first page only; "first page" is
            # approximated by "first section" (TODO: needs pagination info)
            ctx.first_section and int(sh.relative_horizontal_position) == H_REL_PAGE)
        if promote:
            out.width = out.width * MM_PER_PT   # FOSS convention: promoted shapes carry mm
            out.height = out.height * MM_PER_PT
            out._is_positioned = True
    return out


def group_shapes(g, ctx: Ctx, out: list, rect: "tuple | None" = None, anchor: "tuple | None" = None) -> None:
    """Flatten a GroupShape into page-positioned LDM shapes, as the FOSS reader does (``shapes.py::_walk_group``).

    Children are laid out in the group's own coordinate space: ``coord_origin`` / ``coord_size`` map onto the
    group's bounds ``rect`` (page left, top, width, height in mm). Nested groups are walked with their mapped
    bounds; children are emitted in document order (= z-order). Every child takes the anchor metadata of the
    top-level group (``anchor`` = (fields, group page origin mm, group left/top pt)); its ``left`` / ``top``
    become the child's offset from the group anchor in pt, which pdf_writer uses for paragraph-relative shapes.
    """
    if rect is None:
        if g.is_inline:
            return  # TODO: inline groups (FOSS reader flattens only anchored wpg groups)
        x, y = page_origin_mm(g, ctx)
        rect = (x, y, float(g.width) * MM_PER_PT, float(g.height) * MM_PER_PT)
        fields = copy_model(ldm.FossShape, g).model_dump(include=set(GROUP_ANCHOR_FIELDS))
        anchor = (fields, (x, y), (float(g.left), float(g.top)))
    x, y, w, h = rect
    origin, size = g.coord_origin, g.coord_size
    sx = w / size.width if size.width else 0.0
    sy = h / size.height if size.height else 0.0
    fields, (ax, ay), (left_pt, top_pt) = anchor
    for c in kids(g):
        n = _name(c)
        if n not in ("Shape", "GroupShape"):
            continue
        # TODO: rotation / flip of children
        r = (x + (float(c.left) - origin.x) * sx, y + (float(c.top) - origin.y) * sy,
             float(c.width) * sx, float(c.height) * sy)
        if n == "GroupShape":
            group_shapes(c, ctx, out, r, anchor)
            continue
        s = shape(c, ctx, r)
        if s is None:
            continue
        for k, v in fields.items():
            setattr(s, k, v)
        s.left, s.top = left_pt + (r[0] - ax) / MM_PER_PT, top_pt + (r[1] - ay) / MM_PER_PT
        out.append(s)


# ---------------------------------------------------------------- nodes

# Port control chars -> the FOSS reader's breaks.
_BREAKS = str.maketrans({PORT_LINE_BREAK: LDM_LINE_BREAK, PORT_COLUMN_BREAK: LDM_COLUMN_BREAK})


def _in_toc_result(ctx: Ctx) -> bool:
    return any(ft == int(FieldType.FIELD_TOC) and in_result for ft, in_result in ctx.fields)


# Run formatting as the port's layout expands it (document and global defaults included).
_LAYOUT_EXPAND = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.GlobalDefaults


def run_font(r, ctx: Ctx) -> "ldm.FossFont":
    """Font of a run; in a TOC field the built-in Hyperlink character style (sti 85) is not applied.

    Word rule, as the port models it: "font attributes defined by Hyperlink style are ignored by MS Word in TOC;
    Reveal formatting shows these attributes, but the text does not get them" (port TocHyperlinkEntryAttributeModifier,
    WORDSNET-16276 in TableFormattingExpander). The port expands such runs with
    ``RunPrExpandFlags.IgnoreHyperlinkCharStyle`` (inlinehelper.expand_run_pr: the style is skipped, except its
    font names and caps - WORDSNET-24506 / -14332); the bridge reads the font from that expansion.
    The TOC entries are not regenerated: AW 26.4 keeps rStyle Hyperlink on the runs after ``update_fields`` and
    draws them without it whether ``PdfSaveOptions.update_fields`` is on or off; the user's ideal (Word) PDF of
    TestPrivateFile.docx (page 2) shows the TOC entries black and not underlined.
    For any other run the expansion gives the same font as ``r.font`` (checked on all test documents).
    """
    if not (ctx.fields and _in_toc_result(ctx)) or int(r.font.style_identifier) != int(aw.StyleIdentifier.HYPERLINK):
        return font(r.font)
    expanded = r.get_expanded_run_pr(_LAYOUT_EXPAND | RunPrExpandFlags.IgnoreHyperlinkCharStyle)
    return font(PortFont(expanded, r.document))


def resolve_auto_color(r, f: "ldm.FossFont") -> "ldm.FossFont":
    """"Auto" text colour on a dark background (run / paragraph / cell shading, e.g. a table style's dark
    header row) is shown white by Word and AW (``Font.auto_color``); pdf_writer draws auto as black. Only a
    non-black result is handed over, so auto text elsewhere stays auto as the FOSS reader keeps it."""
    if f.color != COLOR_EMPTY:
        return f
    try:
        if not r.font.color.is_empty:
            return f  # run_font() ignored the colour of a style (TOC "Hyperlink"): auto_color would bring it back
        c = r.font.auto_color
    except Exception:  # noqa: BLE001 - port: NotSupported for DML shape / page background shading
        return f
    if (c.r, c.g, c.b) != (0, 0, 0):
        f.color = color_str(c)
    return f


def run(r, ctx: "Ctx | None" = None) -> "ldm.FossRun":
    f = run_font(r, ctx) if ctx is not None else font(r.font)
    return ldm.FossRun(text=r.text.translate(_BREAKS), font=resolve_auto_color(r, f))


def separatorless_field_text(start) -> "tuple[object, str | None] | None":
    """For a field WITHOUT a separator whose end is in the same container: (end node, what Word displays).

    Such fields (XE, TC, RD, TA, MACROBUTTON, SYMBOL, ...) have no stored result; Word shows nothing for index
    and TOC entries, the display text for MACROBUTTON and the character for SYMBOL. The LDM is a pre-render
    model, so the bridge hands over the displayed text instead of the field code (writers would otherwise print
    the code: defects/DEF-09). Returns None when the field has a separator or spans containers.
    """
    try:
        field = start.get_field()
        end = field.end
    except Exception:  # noqa: BLE001  unknown/broken field: leave it to the writers
        return None
    if end is None or end.has_separator or end.parent_node is not start.parent_node:
        return None
    ft = int(start.field_type)
    if ft == int(FieldType.FIELD_MACRO_BUTTON):
        return end, str(getattr(field, "display_text", "") or "")
    if ft == int(FieldType.FIELD_SYMBOL):
        code = getattr(field, "character_code", None)
        try:
            return end, chr(int(code)) if code else ""
        except (TypeError, ValueError):
            return end, ""
    return end, None


# Fields whose result is a page number or a page count (``_visible_runs.PAGE_NUMBER_FIELD_NAMES``).
PAGE_NUMBER_FIELD_TYPES = {
    int(FieldType.FIELD_PAGE), int(FieldType.FIELD_NUM_PAGES), int(FieldType.FIELD_SECTION_PAGES),
}


def inline_children(container, ctx: Ctx, out: list) -> None:
    skip_until = None
    for c in kids(container):
        if skip_until is not None:
            if c is skip_until:
                skip_until = None
            continue
        n = _name(c)
        if n == "FieldStart":
            resolved = separatorless_field_text(c)
            if resolved is not None:
                skip_until, text = resolved
                if text:
                    nxt = c.next_sibling
                    fnt = font(nxt.font) if nxt is not None and _name(nxt) == "Run" else ldm.FossFont()
                    out.append(ldm.FossRun(text=text, font=fnt))
                continue
        if n == "Run":
            out.append(run(c, ctx))
        elif n == "BookmarkStart":
            out.append(ldm.FossBookmarkStart(name=c.name))
        elif n == "BookmarkEnd":
            out.append(ldm.FossBookmarkEnd(name=c.name))
        elif n == "FieldStart":
            ctx.fields.append([int(c.field_type), False])
            out.append(ldm.FossFieldStart(field_type=int(c.field_type)))
        elif n == "FieldSeparator":
            if ctx.fields:
                ctx.fields[-1][1] = True
            out.append(ldm.FossFieldSeparator(field_type=int(c.field_type)))
            if int(c.field_type) in PAGE_NUMBER_FIELD_TYPES and _name(c.next_sibling) == "FieldEnd":
                # A PAGE / NUMPAGES / SECTIONPAGES field saved without a result (generated documents) still shows
                # its number: Word updates these fields at layout. The result run the update makes is handed
                # over empty, with the separator's formatting; the writers put the live number in its place
                # (pdf_writer) or write the stored result, i.e. nothing (Markdown, as Aspose.Words).
                out.append(ldm.FossRun(text="", font=font(c.font)))
        elif n == "FieldEnd":
            if ctx.fields:
                ctx.fields.pop()
            out.append(ldm.FossFieldEnd(field_type=int(c.field_type), has_separator=bool(c.has_separator)))
        elif n == "Shape":
            s = shape(c, ctx)
            if s is not None:
                out.append(s)
        elif n == "GroupShape":
            group_shapes(c, ctx, out)
        elif n in INLINE_CONTAINERS or (n == "OfficeMath" and ctx.math_as_text):
            inline_children(c, ctx, out)
        # TODO: OfficeMath (PDF), Comment/Footnote


def paragraph(p, ctx: Ctx) -> "ldm.FossParagraph":
    try:
        eff_tabs = list(p.get_effective_tab_stops())
    except Exception:  # noqa: BLE001
        eff_tabs = None
    out = ldm.FossParagraph(paragraph_format=para_format(p.paragraph_format, eff_tabs))
    out.paragraph_format.frame_format = frame_format(p)
    mark = p.paragraph_break_run_pr
    if p.is_in_cell:
        # In a table cell the mark's formatting chain has the table style (with the cell's conditional formats)
        # between the document defaults and the paragraph style, as for the cell's runs (inlinehelper
        # expand_run_pr). The port's ``paragraph_break_font`` (Paragraph.fetch_inherited_run_attr) and the
        # writer's style fallback skip it, so the bridge hands over the mark's font as the port's layout
        # expands it.
        expanded = p.get_expanded_paragraph_break_run_pr(_LAYOUT_EXPAND)
        out.paragraph_format.paragraph_break_font = font(PortFont(expanded, p.document))
    elif mark is not None and mark.count:
        # As the FOSS reader: only a mark with its own formatting (w:pPr/w:rPr) has a font; it sizes the line
        # of an empty paragraph (pdf_writer empty_line_height_mm). The port's font is already resolved.
        out.paragraph_format.paragraph_break_font = font(p.paragraph_break_font)
    if p.is_list_item:
        lf = p.list_format
        out.list_format = ldm.FossListFormat(
            is_list_item=True, list_level_number=int(lf.list_level_number),
            list_id=int(lf.list.list_id) if lf.list is not None else 0)
        lab = p.list_label
        out.list_label = ldm.FossListLabel(label_string=lab.label_string or "",
                                           label_value=int(lab.label_value), font=font(lab.font))
    children: list = []
    inline_children(p, ctx, children)
    out._children = children
    return out


def frame_format(p) -> "ldm.FossFrameFormat | None":
    """The paragraph's text frame (w:framePr), or ``None`` for a paragraph in the flow.

    The port resolves the frame through the style chain (a paragraph's own ``w:framePr w:wrap="auto"`` keeps
    the style's size and position); the FOSS reader stores only the paragraph's own attributes.
    """
    ff = p.frame_format
    if not ff.is_frame:
        return None
    pf = p.paragraph_format
    return copy_model(
        ldm.FossFrameFormat, ff,
        relative_horizontal_position=FRAME_H_REL.get(ff.relative_horizontal_position,
                                                     int(ff.relative_horizontal_position)),
        wrap_type=FRAME_WRAP.get(pf.wrap_type, int(pf.wrap_type)),
        anchor_locked=bool(pf.frame_lock_anchor),
    )


def cell(c, ctx: Ctx) -> "ldm.FossCell":
    cf = c.cell_format
    # The diagonal borders (tl2br / tr2bl) follow the six sides as slots 6 / 7 (the collection's
    # count and integer index leave them out).
    cell_borders = borders(cf.borders) + [
        copy_model(ldm.FossBorder, cf.borders[bt]) for bt in (BorderType.DIAGONAL_DOWN, BorderType.DIAGONAL_UP)
    ]
    t = c.parent_table
    if t is not None and t.allow_cell_spacing:
        # Separated borders: Word draws a side the cell takes from the table (w:tblBorders: neither the cell's
        # tcBorders nor the table style's conditional formats set it) as the table's frame / insideH-V, not as
        # the cell's box; hand over only the cell's own sides (pdf_writer resolves the rest from Table.borders).
        # (Reading a border through the collection stores an "inherited" placeholder as the direct attribute.)
        for slot, key in CELL_BORDER_ATTRS:
            direct = c.cell_pr.get_direct_attr(key)
            if (direct is None or getattr(direct, "is_inherited_complex_attr", False)) \
                    and c.get_inherited_cell_attr(key) is None:
                cell_borders[slot] = ldm.FossBorder(color=COLOR_EMPTY)
    return ldm.FossCell(
        cell_format=copy_model(ldm.FossCellFormat, cf, shading=_shading_of(ldm.FossCellFormat, cf),
                               borders=cell_borders, grid_span=c.cell_pr.grid_span),
        children=block_children(c, ctx),
    )


def row(r, ctx: Ctx) -> "ldm.FossRow":
    # Table-level borders are not handed over: the port's cell borders are already effective (direct cell >
    # table style with its conditional formats for the cell's position > table borders: outer side or
    # insideH / insideV). pdf_writer draws a visible cell side as is and falls back to row_format.borders for
    # an invisible one, which would bring back sides a conditional format removes (e.g. "Grid Table 7
    # Colorful": header row has only a bottom line, no box).
    out = ldm.FossRow(row_format=copy_model(ldm.FossRowFormat, r.row_format, borders=[]))
    for c in kids(r):
        if _name(c) == "Cell":
            out.cells.append(cell(c, ctx))
    return out


def table(t, ctx: Ctx) -> "ldm.FossTable":
    out = copy_model(ldm.FossTable, t)
    # Table-level borders (table style resolved, as the port's row format has them): the frame Word draws
    # around the cells of a table with cell spacing.
    if t.first_row is not None:
        out.borders = borders(t.first_row.row_format.borders)
    for r in kids(t):
        if _name(r) == "Row":
            out.rows.append(row(r, ctx))
    if t.is_floating:
        out._tblp_pr_attrs = tblp_pr_attrs(t.first_row.table_pr)
    return out


def tblp_pr_attrs(tp) -> dict[str, str]:
    """Raw ``w:tblpPr`` attributes of a floating table, as the FOSS DOCX reader stores them.

    Mirrors the port's own DOCX writer (``NrxRowPrAttrContainer`` / ``write_table_attributes``):
    only direct attributes of the first row, distances in twips; FrameLeft/FrameTop are stored
    decremented by the readers (WORDSNET-3623), so tblpX/tblpY get the +1 back.
    """
    out: dict[str, str] = {}
    for key, name, conv in TBLP_PR_ATTRS:
        if tp.contains_key(key):
            v = conv(int(tp[key]))
            if v:
                out[name] = v
    return out


def block_nodes(container):
    """Paragraphs and tables of a story, block-level containers unwrapped."""
    for c in kids(container):
        n = _name(c)
        if n in ("Paragraph", "Table"):
            yield c
        elif n in BLOCK_CONTAINERS:
            yield from block_nodes(c)


def block_children(container, ctx: Ctx) -> list:
    return [paragraph(c, ctx) if _name(c) == "Paragraph" else table(c, ctx) for c in block_nodes(container)]


def text_columns(ps) -> "ldm.TextColumns":
    tc = ps.text_columns
    out = ldm.TextColumns(count=int(tc.count), evenly_spaced=bool(tc.evenly_spaced),
                              spacing=float(tc.spacing), line_between=bool(tc.line_between))
    if not tc.evenly_spaced:
        for col in _iter_coll(tc):
            out.columns.append(ldm.FossTextColumn(width=float(col.width), space_after=float(col.space_after)))
    return out


def section(s, first: bool, math_as_text: bool = False) -> "ldm.FossSection":
    ps = s.page_setup
    out = ldm.FossSection(page_setup=copy_model(ldm.FossPageSetup, ps, text_columns=text_columns(ps)))
    out.body = ldm.FossBody(children=block_children(s.body, Ctx(ps, "body", first, math_as_text=math_as_text)))
    for hf in kids(s):
        if _name(hf) != "HeaderFooter":
            continue
        t = HF_TYPE.get(int(hf.header_footer_type))
        if t is None:
            continue
        ctx = Ctx(ps, "header" if t % 2 == 0 else "footer", first, math_as_text=math_as_text)
        out.headers_footers.append(ldm.FossHeaderFooter(header_footer_type=t, children=block_children(hf, ctx)))
    return out


def style(st) -> "ldm.FossStyle":
    out = copy_model(ldm.FossStyle, st)
    try:
        out.type = int(st.type)
    except Exception:  # noqa: BLE001
        pass
    for attr, conv in (("font", font), ("paragraph_format", para_format)):
        try:
            v = getattr(st, attr)
        except Exception:  # noqa: BLE001
            continue
        if v is not None:
            setattr(out, attr, conv(v))
    # TODO: table_style_format / table_style_properties from TableStyle / ConditionalStyle
    return out


def _style_attr(st, attr: str, default):
    try:
        return getattr(st, attr)
    except Exception:  # noqa: BLE001 - as copy_model: a throwing port property keeps the LDM default
        return default


def _is_default_paragraph_style(st) -> bool:
    """The style a paragraph without a style name has (pdf_writer looks it up by kind, not by name): a built-in
    paragraph style with the Normal identifier - the LDM values of ``style()``, defaults where the port throws."""
    return (int(_style_attr(st, "type", 0)) == int(aw.StyleType.PARAGRAPH)
            and bool(_style_attr(st, "built_in", False))
            and int(_style_attr(st, "style_identifier", 0)) == int(aw.StyleIdentifier.NORMAL))


def used_styles(styles, names: set[str]) -> list:
    """The port styles the writers can reach, in document order: the styles named in the LDM, the default paragraph
    style, and the styles these are based on (``base_style_name``, transitively). The writers find a style only by
    a name from the LDM (``FossDocument.find_style``, then along ``base_style_name``) or, for the default paragraph
    style, by kind; a style nothing refers to does not change the output. All styles that share a wanted name are
    kept, and the order is the document's, so name and kind lookups find the same style as in the full list."""
    all_styles = list(styles)
    by_name: dict[str, list] = {}
    for st in all_styles:
        by_name.setdefault(str(st.name), []).append(st)
    todo = list(names) + [str(st.name) for st in all_styles if _is_default_paragraph_style(st)]
    wanted: set[str] = set()
    while todo:
        name = todo.pop()
        if name in wanted:
            continue
        wanted.add(name)
        for st in by_name.get(name, ()):
            base = _style_attr(st, "base_style_name", "")
            if base:
                todo.append(str(base))
    return [st for st in all_styles if str(st.name) in wanted]


def doc_list(lst) -> "ldm.DocList":
    out = ldm.DocList(list_id=int(lst.list_id), is_multi_level=bool(lst.is_multi_level))
    for lv in _iter_coll(lst.list_levels):
        out.list_levels.append(copy_model(ldm.FossListLevel, lv, font=font(lv.font)))
    return out


# Built-in properties a PDF names in its document information dictionary.
_INFO_PROPERTIES = ("title", "author", "subject", "keywords", "name_of_application")


def built_in_properties(doc) -> dict[str, str]:
    if not _reads(ldm.FossDocument, "built_in_properties"):
        return {}
    props = doc.built_in_document_properties
    return {name: value for name in _INFO_PROPERTIES if (value := str(getattr(props, name) or ""))}


def compatibility_options(co) -> "ldm.FossCompatibilityOptions":
    """The compat options as the layout applies them: Word 2013+ layout (compatibilityMode 15+) ignores
    splitPgBreakAndParaMark, as the port's DocumentBuilder checks it with ``is_word_2013_or_later_compatible``
    (the FOSS DOCX reader applies the same rule)."""
    out = copy_model(ldm.FossCompatibilityOptions, co)
    out.split_pg_break_and_para_mark = out.split_pg_break_and_para_mark and not co.is_word_2013_or_later_compatible
    return out


def to_ldm(doc, math_as_text: bool = False, writer: Writer | None = None,
           link_local_images: bool = False) -> "ldm.FossDocument":
    """Project a port Document onto LDM; ``writer``: leave out the fields it never reads (ldm_fields);
    ``link_local_images``: only the address of a picture a Markdown source names by a relative path.

    The port's formatting lookups are cached for this one conversion (``aspose.words_foss._conversion_cache``); the
    model must not change while it is read, so list labels are updated before.
    """
    doc.update_list_labels()
    # why: DocumentValidator's Section.EnsureMinimum, which a port save runs first (a body never ends with a table)
    for s in kids(doc):
        if _name(s) == "Section":
            s.ensure_minimum()
    names: set[str] = set()
    writer_token = _WRITER.set(writer)
    link_token = _LINK_LOCAL_IMAGES.set(link_local_images)
    try:
        return _to_ldm(doc, math_as_text, names)
    finally:
        _LINK_LOCAL_IMAGES.reset(link_token)
        _WRITER.reset(writer_token)


def _to_ldm(doc, math_as_text: bool, names: set[str]) -> "ldm.FossDocument":
    with conversion():
        token = _STYLE_NAMES.set(names)
        try:
            out = ldm.FossDocument(default_tab_stop=float(doc.default_tab_stop), page_color=color_str(doc.page_color),
                                   compatibility_options=compatibility_options(doc.compatibility_options),
                                   built_in_properties=built_in_properties(doc))
            out.sections = [section(s, i == 0, math_as_text)
                            for i, s in enumerate(x for x in kids(doc) if _name(x) == "Section")]
            out.lists = [doc_list(lst) for lst in doc.lists]
        finally:
            _STYLE_NAMES.reset(token)
        # Only the styles the writers can reach (resolving a style through the port is most of the conversion time
        # of a document made from a Word template, which carries ~160-500 styles and uses a few).
        out.styles = [style(st) for st in used_styles(doc.styles, names)]
        return out
