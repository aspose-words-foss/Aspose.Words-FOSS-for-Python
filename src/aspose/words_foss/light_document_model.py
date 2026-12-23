"""
Lightweight document model for PDF rendering via fpdf2.

The model is genuinely recursive (Cell → list[Table] → list[Row] →
list[Cell]), so this is one of the rare modules that legitimately
needs ``from __future__ import annotations`` to keep all field
type-hints lazy — pydantic's ``model_rebuild`` then stitches the
forward references at the bottom of the file.
"""

from __future__ import annotations

from typing import Annotated, Any, Literal, Optional, Union

from pydantic import BaseModel, BeforeValidator, Field, PrivateAttr, model_serializer, model_validator

from aspose.words_foss.model.enums.image import FossImageType as _IT, _IMAGE_TYPE_TO_MIME, _MIME_TO_IMAGE_TYPE
from aspose.words_foss.model.enums.table import FossPreferredWidthType as _PWT


class FossNodeType:
    """Node type discriminators, valued as in ``aspose.words``."""

    ANY = 0
    DOCUMENT = 1
    SECTION = 2
    BODY = 3
    HEADER_FOOTER = 4
    TABLE = 5
    ROW = 6
    CELL = 7
    PARAGRAPH = 8
    BOOKMARK_START = 9
    BOOKMARK_END = 10
    SHAPE = 18
    RUN = 21
    FIELD_START = 22
    FIELD_SEPARATOR = 23
    FIELD_END = 24


_NODE_TYPE_BY_CLASS = {
    "FossBody": FossNodeType.BODY,
    "FossBookmarkEnd": FossNodeType.BOOKMARK_END,
    "FossBookmarkStart": FossNodeType.BOOKMARK_START,
    "FossCell": FossNodeType.CELL,
    "FossDocument": FossNodeType.DOCUMENT,
    "FossFieldEnd": FossNodeType.FIELD_END,
    "FossFieldSeparator": FossNodeType.FIELD_SEPARATOR,
    "FossFieldStart": FossNodeType.FIELD_START,
    "FossHeaderFooter": FossNodeType.HEADER_FOOTER,
    "FossParagraph": FossNodeType.PARAGRAPH,
    "FossRow": FossNodeType.ROW,
    "FossRun": FossNodeType.RUN,
    "FossSection": FossNodeType.SECTION,
    "FossShape": FossNodeType.SHAPE,
    "FossTable": FossNodeType.TABLE,
}


def _node_type_of(node: object) -> int:
    """Return the :class:`NodeType` of an LDM node, or ``-1`` if unmapped."""
    return _NODE_TYPE_BY_CLASS.get(type(node).__name__, -1)


def _walk_children(node: object):
    """Yield a node's direct child *nodes*, in declaration order.

    Walks declared model fields, not a hand-written attribute list, so every
    container is covered. Derived properties (``Body.paragraphs``) are skipped
    deliberately: they are views over ``children`` and would double-count.
    """
    for child in getattr(node, "_children", None) or ():
        if type(child).__name__ in _NODE_TYPE_BY_CLASS:
            yield child

    for name in getattr(type(node), "model_fields", {}):
        try:
            value = getattr(node, name)
        except AttributeError:
            continue
        items = value if isinstance(value, list) else (value,)
        for item in items:
            if item is not None and type(item).__name__ in _NODE_TYPE_BY_CLASS:
                yield item


class NodeCastMixin:
    """``as_*()`` casts mirroring ``aspose.words.Node``; identity here."""

    def _cast(self, expected: str):
        if type(self).__name__ != expected:
            raise ValueError(
                f"cannot cast {type(self).__name__} to {expected}"
            )
        return self

    def as_body(self):
        return self._cast("FossBody")

    def as_cell(self):
        return self._cast("FossCell")

    def as_paragraph(self):
        return self._cast("FossParagraph")

    def as_row(self):
        return self._cast("FossRow")

    def as_run(self):
        return self._cast("FossRun")

    def as_section(self):
        return self._cast("FossSection")

    def as_shape(self):
        return self._cast("FossShape")

    def as_table(self):
        return self._cast("FossTable")


def _collect_child_nodes(node: object, node_type: int, deep: bool) -> list:
    """Shared implementation of ``get_child_nodes``."""
    found = []
    for child in _walk_children(node):
        if node_type == FossNodeType.ANY or _node_type_of(child) == node_type:
            found.append(child)
        if deep:
            found.extend(_collect_child_nodes(child, node_type, deep))
    return found


# ─────────────────────────────────────────────
# Primitives
# ─────────────────────────────────────────────


class FossBorder(BaseModel):
    line_style: int = 0
    line_width: float = 0.0
    is_visible: bool = True
    color: str = ""
    distance_from_text: float = 0.0
    shadow: bool = False


class FossShading(BaseModel):
    background_pattern_color: str = ""
    foreground_pattern_color: str = ""
    # REMOVED: theme_color, theme_shade, theme_tint, theme_fill,
    #          theme_fill_shade, theme_fill_tint, foreground_tint_and_shade,
    #          background_tint_and_shade, texture


class ConditionalStyleMask(BaseModel):
    """Parsed ``<w:cnfStyle>`` 12-bit bitmask for banded-table regions.

    Each flag says which table region the paragraph / row / cell belongs
    to.  Field names match Aspose's ``ConditionalStyleType`` enum and
    ``ConditionalStyleCollection`` property names.  OOXML stores the
    mask as a 12-char ``"1"``/``"0"`` string.
    """

    first_row: bool = False
    last_row: bool = False
    first_column: bool = False
    last_column: bool = False
    odd_column_banding: bool = False
    even_column_banding: bool = False
    odd_row_banding: bool = False
    even_row_banding: bool = False
    top_right_cell: bool = False
    top_left_cell: bool = False
    bottom_right_cell: bool = False
    bottom_left_cell: bool = False

    def to_val(self) -> str:
        """Serialise back to the 12-char OOXML ``w:val`` string."""
        bits = (
            self.first_row, self.last_row, self.first_column, self.last_column,
            self.odd_column_banding, self.even_column_banding,
            self.odd_row_banding, self.even_row_banding,
            self.top_right_cell, self.top_left_cell,
            self.bottom_right_cell, self.bottom_left_cell,
        )
        return "".join("1" if b else "0" for b in bits)

    @classmethod
    def from_val(cls, val: str) -> "ConditionalStyleMask":
        """Parse the 12-char ``w:val`` attribute."""
        if not val:
            return cls()
        padded = val.ljust(12, "0")
        return cls(
            first_row=padded[0] == "1",
            last_row=padded[1] == "1",
            first_column=padded[2] == "1",
            last_column=padded[3] == "1",
            odd_column_banding=padded[4] == "1",
            even_column_banding=padded[5] == "1",
            odd_row_banding=padded[6] == "1",
            even_row_banding=padded[7] == "1",
            top_right_cell=padded[8] == "1",
            top_left_cell=padded[9] == "1",
            bottom_right_cell=padded[10] == "1",
            bottom_left_cell=padded[11] == "1",
        )

    def __bool__(self) -> bool:
        return any((
            self.first_row, self.last_row, self.first_column, self.last_column,
            self.odd_column_banding, self.even_column_banding,
            self.odd_row_banding, self.even_row_banding,
            self.top_right_cell, self.top_left_cell,
            self.bottom_right_cell, self.bottom_left_cell,
        ))


# ─────────────────────────────────────────────
# Tab stops
# ─────────────────────────────────────────────


class FossTabStop(BaseModel):
    position: float = 0.0
    alignment: int = 0  # TabAlignment: 0=Left,1=Center,2=Right,3=Decimal,4=Bar,5=List,6=Clear
    leader: int = 0  # TabLeader: 0=None,1=Dot,2=Dash,3=Line,4=Heavy,5=MiddleDot
    is_clear: bool = False


class FossTabStopCollection(BaseModel):
    tab_stops: list[FossTabStop] = Field(default_factory=list)

    def clear(self) -> None:
        self.tab_stops.clear()

    def add(self, position: float, alignment: int = 0, leader: int = 0) -> None:
        self.tab_stops.append(FossTabStop(position=position, alignment=alignment, leader=leader))
        self.tab_stops.sort(key=lambda t: t.position)

    def remove_by_position(self, position: float) -> None:
        self.tab_stops = [t for t in self.tab_stops if abs(t.position - position) > 0.01]

    def before(self, pos: float) -> FossTabStop | None:
        result = None
        for t in self.tab_stops:
            if t.position < pos and not t.is_clear:
                result = t
        return result

    def after(self, pos: float) -> FossTabStop | None:
        for t in self.tab_stops:
            if t.position > pos and not t.is_clear:
                return t
        return None

    def __len__(self) -> int:
        return len(self.tab_stops)

    def __iter__(self):
        return iter(self.tab_stops)

    def __bool__(self) -> bool:
        return bool(self.tab_stops)


# ─────────────────────────────────────────────
# Font  (was 30+ fields → 15)
# ─────────────────────────────────────────────


class FossFont(BaseModel):
    name: str = ""
    size: float = 0.0
    bold: bool = False
    italic: bool = False
    underline: int = 0
    color: str = ""
    strike_through: bool = False
    superscript: bool = False
    subscript: bool = False
    highlight_color: str = ""
    all_caps: bool = False
    small_caps: bool = False
    hidden: bool = False
    style_name: str = ""
    style_identifier: int = 0
    shading: FossShading = Field(default_factory=FossShading)
    emboss: bool = False
    engrave: bool = False
    outline: bool = False
    shadow: bool = False
    # 0=None, 1=OverSolidCircle (dot), 2=OverComma, 3=OverWhiteCircle,
    # 4=UnderSolidCircle (underDot).
    emphasis_mark: int = 0
    # 0=None, 1=LasVegasLights, 2=BlinkingBackground, 3=SparkleText,
    # 4=MarchingBlackAnts, 5=MarchingRedAnts, 6=Shimmer.
    text_effect: int = 0
    # Minimum font size in points to apply kerning; 0 disables.
    kerning: float = 0.0
    bold_bi: bool = False
    italic_bi: bool = False
    no_proofing: bool = False
    name_bi: str = ""
    name_far_east: str = ""
    name_ascii: str = ""
    locale_id: int = 0
    locale_id_bi: int = 0
    locale_id_far_east: int = 0
    # REMOVED: size_bi, double_strike_through, underline_color, scaling,
    #          spacing, position, complex_script, border


# ─────────────────────────────────────────────
# Paragraph format  (was 25+ fields → 18)
# ─────────────────────────────────────────────


class FossParagraphFormat(BaseModel):
    style_name: str = ""
    alignment: int = 0  # 0=Left, 1=Center, 2=Right, 3=Justify
    left_indent: float = 0.0
    right_indent: float = 0.0
    first_line_indent: float = 0.0
    space_before: float = 0.0
    space_after: float = 0.0
    space_before_auto: bool = False
    space_after_auto: bool = False
    line_spacing: float = 0.0
    line_spacing_rule: int = 0  # 0=AtLeast, 1=Exactly, 2=Multiple
    keep_with_next: bool = False
    page_break_before: bool = False
    no_space_between_paragraphs_of_same_style: bool = False
    outline_level: int = 9
    is_heading: bool = False
    is_list_item: bool = False
    shading: FossShading = Field(default_factory=FossShading)
    borders: list[FossBorder] = Field(default_factory=list)
    paragraph_break_font: Optional[FossFont] = None
    style_identifier: int = 0
    keep_together: bool = False
    widow_control: bool = True
    suppress_auto_hyphens: bool = False
    suppress_line_numbers: bool = False
    snap_to_grid: bool = True
    add_space_between_far_east_and_alpha: bool = True
    add_space_between_far_east_and_digit: bool = True
    auto_adjust_right_indent: bool = True
    # 0=Auto, 1=Top, 2=Center, 3=Baseline, 4=Bottom.
    baseline_alignment: int = 0
    conditional_style: ConditionalStyleMask = Field(default_factory=ConditionalStyleMask)
    tab_stops: FossTabStopCollection = Field(default_factory=FossTabStopCollection)
    frame_format: Optional["FossFrameFormat"] = None
    lines_to_drop: int = 0
    # 0=None, 1=Normal, 2=Margin.
    drop_cap_position: int = 0
    # Right-to-left paragraph (w:bidi): paragraph embedding level 1, alignment and indents from the right.
    bidi: bool = False

    # REMOVED: character_unit_*, line_unit_*,
    #          far_east_line_break_control, word_wrap, hanging_punctuation,
    #          mirror_indents

    @model_validator(mode="before")
    @classmethod
    def _migrate_frame_overflow(cls, data: Any) -> Any:
        """Push legacy ``_frame_lock_anchor``/``_frame_wrap_type`` keys
        (from when these lived as PrivateAttrs on ParagraphFormat) into
        the ``frame_format`` dict so FrameFormat picks them up.
        """
        if not isinstance(data, dict):
            return data
        la = data.pop("_frame_lock_anchor", None)
        wt = data.pop("_frame_wrap_type", None)
        if la is not None or wt is not None:
            ff = data.get("frame_format")
            if ff is None:
                ff = {}
                data["frame_format"] = ff
            if isinstance(ff, dict):
                if la is not None and "anchor_locked" not in ff:
                    ff["anchor_locked"] = bool(la)
                if wt is not None and "wrap_type" not in ff:
                    ff["wrap_type"] = int(wt)
        return data


class FossFrameFormat(BaseModel):
    """Floating text-frame definition.  Numeric dimensions are in points."""

    width: float = 0.0
    height: float = 0.0
    # 0=AtLeast, 1=Exactly, 2=Auto.
    height_rule: int = 0
    horizontal_position: float = 0.0
    vertical_position: float = 0.0
    # 0=None, 1=Left, 2=Center, 3=Right, 4=Inside, 5=Outside.
    horizontal_alignment: int = 0
    # -1=Inline, 0=None, 1=Top, 2=Center, 3=Bottom, 4=Inside, 5=Outside.
    vertical_alignment: int = 0
    # 0=Margin, 1=Page, 3=Character.
    relative_horizontal_position: int = 0
    # 0=Margin, 1=Page, 2=Paragraph.
    relative_vertical_position: int = 0
    horizontal_distance_from_text: float = 0.0
    vertical_distance_from_text: float = 0.0
    # ShapeBase-equivalent fields also present on <w:framePr>:
    # 0=Inline, 1=TopBottom, 2=Square, 3=None, 4=Tight, 5=Through.
    wrap_type: int = 0
    anchor_locked: bool = False

    @model_validator(mode="before")
    @classmethod
    def _normalize_legacy_keys(cls, data: Any) -> Any:
        """Absorb legacy key names from earlier FrameFormat schemas."""
        if isinstance(data, dict):
            for old in ("lock_anchor", "_lock_anchor"):
                if old in data and "anchor_locked" not in data:
                    data["anchor_locked"] = data.pop(old)
                else:
                    data.pop(old, None)
            if "_wrap_type" in data and "wrap_type" not in data:
                data["wrap_type"] = data.pop("_wrap_type")
            else:
                data.pop("_wrap_type", None)
        return data

    @property
    def is_frame(self) -> bool:
        """True when any frame property has a non-default value."""
        return (
            self.width != 0.0
            or self.height != 0.0
            or self.horizontal_position != 0.0
            or self.vertical_position != 0.0
            or self.horizontal_alignment != 0
            or self.vertical_alignment != 0
        )


class FossListFormat(BaseModel):
    is_list_item: bool = False
    list_level_number: int = 0
    list_id: int = 0


class FossListLabel(BaseModel):
    """Snapshot of a list-item's rendered bullet/number label."""

    # Rendered label text (e.g. ``"1."`` / ``"-"`` / ``"a)"``).
    label_string: str = ""
    # Integer counter behind the label.
    label_value: int = 0
    font: FossFont = Field(default_factory=FossFont)


# ─────────────────────────────────────────────
# Image data
# ─────────────────────────────────────────────


class FossImageData(BaseModel):
    source_full_name: str = ""
    image_type: int = _IT.NO_IMAGE
    image_bytes: bytes = b""
    crop_left: float = 0
    crop_top: float = 0
    crop_right: float = 0
    crop_bottom: float = 0

    @property
    def content_type(self) -> str:
        """MIME content-type string derived from :attr:`image_type`."""
        return _IMAGE_TYPE_TO_MIME.get(self.image_type, "")

    @classmethod
    def from_mime(cls, mime: str) -> int:
        """Map a MIME content-type string to an ``ImageType`` constant."""
        return _MIME_TO_IMAGE_TYPE.get(mime.lower(), _IT.UNKNOWN)


# ─────────────────────────────────────────────
# Inline nodes
# ─────────────────────────────────────────────


class FossRun(BaseModel, NodeCastMixin):
    type: str = Field(default="Run", alias="_type")
    text: str = ""
    font: FossFont = Field(default_factory=FossFont)
    # Address of the HYPERLINK field whose result this run is (set by _visible_runs.visible_runs; not serialized).
    _hyperlink: str | None = PrivateAttr(default=None)

    model_config = {"populate_by_name": True}


class FossShape(BaseModel, NodeCastMixin):
    type: str = Field(default="Shape", alias="_type")
    shape_type: int | None = None
    name: str = ""
    # Aspose.Words: ShapeBase.AlternativeText.
    alternative_text: str = ""
    width: float | None = None
    height: float | None = None
    is_inline: bool | None = None
    has_image: bool | None = None
    image_data: Optional[FossImageData] = None
    text_box: dict[str, Any] | None = None  # textbox paragraph content
    fill_color: str = ""
    stroke: Optional[FossBorder] = None
    # Vertical anchor of the text-box content inside the shape's
    # bounding box: 0=Top (default), 1=Center, 2=Bottom.
    # Aspose.Words: TextBox.vertical_anchor (TextBoxAnchor enum).
    text_box_anchor: int = 0
    # WrapType (see drawing.WrapType):
    # 0=Inline, 1=TopBottom, 2=Square, 3=None, 4=Tight, 5=Through.
    wrap_type: int = 0  # WrapType.INLINE
    relative_horizontal_position: int = 0
    relative_vertical_position: int = 0
    left: float = 0.0
    top: float = 0.0
    horizontal_alignment: int = 0
    vertical_alignment: int = 0
    behind_text: bool = False
    allow_overlap: bool = True
    is_layout_in_cell: bool = True
    anchor_locked: bool = False
    # REMOVED: wrap_side, rotation, z_order

    # Runtime-only flag (not part of the JSON schema / not serialised)
    # set by the reader when the shape carries absolute page
    # coordinates extracted from an anchored group.  The PDF writer
    # uses it to branch into the absolute-positioning code path.
    _is_positioned: bool = PrivateAttr(default=False)
    _page_left_mm: float = PrivateAttr(default=0.0)
    _page_top_mm: float = PrivateAttr(default=0.0)

    model_config = {"populate_by_name": True}

    @model_validator(mode="before")
    @classmethod
    def _absorb_legacy_position(cls, data: Any) -> Any:
        """Accept legacy ``horizontal_position``/``vertical_position`` keys."""
        if isinstance(data, dict):
            if "horizontal_position" in data and "left" not in data:
                data["left"] = data.pop("horizontal_position")
            else:
                data.pop("horizontal_position", None)
            if "vertical_position" in data and "top" not in data:
                data["top"] = data.pop("vertical_position")
            else:
                data.pop("vertical_position", None)
        return data


class FossFieldStart(BaseModel):
    type: str = Field(default="FieldStart", alias="_type")
    field_type: int | None = None

    model_config = {"populate_by_name": True}


class FossFieldSeparator(BaseModel):
    type: str = Field(default="FieldSeparator", alias="_type")
    field_type: int | None = None

    model_config = {"populate_by_name": True}


class FossFieldEnd(BaseModel):
    type: str = Field(default="FieldEnd", alias="_type")
    field_type: int | None = None
    has_separator: bool = False

    model_config = {"populate_by_name": True}


class FossBookmarkStart(BaseModel):
    """Marks the beginning of a Word bookmark (``<w:bookmarkStart>``).

    The reader emits one of these for every named bookmark so the PDF
    writer can register the anchor's page + Y position, turning
    ``#name`` run-text references (hyperlinks, TOC entries) into real
    clickable internal links.
    """

    type: str = Field(default="BookmarkStart", alias="_type")
    name: str = ""

    model_config = {"populate_by_name": True}


class FossBookmarkEnd(BaseModel):
    type: str = Field(default="BookmarkEnd", alias="_type")
    name: str = ""

    model_config = {"populate_by_name": True}


# REMOVED entirely: CommentNode, FootnoteNode

ChildNode = Union[FossRun, FossShape, FossFieldStart, FossFieldSeparator, FossFieldEnd, FossBookmarkStart, FossBookmarkEnd]

_CHILD_NODE_CLASSES: tuple[type, ...] = (
    FossRun, FossShape, FossFieldStart, FossFieldSeparator, FossFieldEnd, FossBookmarkStart, FossBookmarkEnd,
)
_CHILD_NODE_TYPE_TAGS = {"Run", "Shape", "FieldStart", "FieldSeparator", "FieldEnd", "BookmarkStart", "BookmarkEnd"}


def _coerce_child_node(item: Any) -> ChildNode | None:
    """Materialise a dict-or-instance into a typed child node.

    Returns ``None`` for anything that isn't a known child kind (e.g.
    stale ``CommentNode`` payloads) — the caller drops these on the floor.
    """
    if isinstance(item, _CHILD_NODE_CLASSES):
        return item
    if isinstance(item, dict):
        t = item.get("_type", "")
        if t == "Run":
            return FossRun.model_validate(item)
        if t == "Shape":
            return FossShape.model_validate(item)
        if t == "FieldStart":
            return FossFieldStart.model_validate(item)
        if t == "FieldSeparator":
            return FossFieldSeparator.model_validate(item)
        if t == "FieldEnd":
            return FossFieldEnd.model_validate(item)
        if t == "BookmarkStart":
            return FossBookmarkStart.model_validate(item)
        if t == "BookmarkEnd":
            return FossBookmarkEnd.model_validate(item)
    return None


# ─────────────────────────────────────────────
# Paragraph
# ─────────────────────────────────────────────


class FossParagraph(BaseModel, NodeCastMixin):
    """A paragraph whose children — ``Run``, ``BookmarkStart`` / ``End``,
    ``FieldStart`` / ``Separator`` / ``End`` and inline ``Shape`` —
    sit in a single ordered collection in document order.

    The collection itself is intentionally not part of the public attribute
    surface: it lives on the private ``_children`` slot.  Read access goes
    through the typed view :attr:`runs` (the analogue of Aspose.Words'
    ``Paragraph.Runs``); writers inside the library mutate ``_children``
    directly.  In JSON the children are emitted under the ``children`` key.
    """

    type: Literal["Paragraph"] = Field(default="Paragraph", alias="_type")
    paragraph_format: FossParagraphFormat = Field(default_factory=FossParagraphFormat)
    list_format: FossListFormat | None = None
    list_label: Optional[FossListLabel] = None

    _children: list[ChildNode] = PrivateAttr(default_factory=list)

    model_config = {"populate_by_name": True}

    @model_validator(mode="wrap")
    @classmethod
    def _absorb_children(cls, data: Any, handler) -> "FossParagraph":
        """Pull the ``children`` array out of the input dict and install
        it on the private slot.  ``_text`` is accepted but ignored (text
        is computed from runs).
        """
        raw: Any = None
        if isinstance(data, dict):
            raw = data.pop("children", None)
            data.pop("_text", None)
        instance: "FossParagraph" = handler(data)
        if raw:
            kept: list[ChildNode] = []
            for entry in raw:
                node = _coerce_child_node(entry)
                if node is not None:
                    kept.append(node)
            instance._children = kept
        return instance

    @model_serializer(mode="wrap")
    def _emit_children(self, handler) -> dict[str, Any]:
        """Emit ``children`` and ``_text`` in the serialised form."""
        data = handler(self)
        data["children"] = [c.model_dump(by_alias=True) for c in self._children]
        data["_text"] = self.text
        return data

    @property
    def text(self) -> str:
        """Concatenated text of all ``Run`` children."""
        return "".join(r.text for r in self._children if isinstance(r, FossRun))

    def get_text(self) -> str:
        """Text plus the paragraph mark, as ``aspose.words`` returns it."""
        return self.text + "\r"

    def get_child_nodes(self, node_type: int = FossNodeType.ANY, deep: bool = False) -> list:
        """Child nodes, optionally filtered by :class:`NodeType`."""
        return _collect_child_nodes(self, node_type, deep)

    @property
    def runs(self) -> list[FossRun]:
        """Typed view over the paragraph's ``Run`` children, in document
        order.  Direct counterpart of Aspose.Words' ``Paragraph.Runs``.
        """
        return [c for c in self._children if isinstance(c, FossRun)]

    @property
    def paragraph_break_font(self) -> Optional[FossFont]:
        """Aspose.Words exposes this on ``Paragraph``; storage lives on
        ``ParagraphFormat`` for style-chain merging.
        """
        return self.paragraph_format.paragraph_break_font

    @paragraph_break_font.setter
    def paragraph_break_font(self, value: Optional[FossFont]) -> None:
        self.paragraph_format.paragraph_break_font = value

    @property
    def frame_format(self) -> Optional["FossFrameFormat"]:
        """Aspose.Words exposes this on ``Paragraph``; storage lives on
        ``ParagraphFormat`` for style-chain merging.
        """
        return self.paragraph_format.frame_format


# ─────────────────────────────────────────────
# Table → Row → Cell
# ─────────────────────────────────────────────


class FossPreferredWidth(BaseModel):
    """Preferred width of a table / cell.

    Mirrors Aspose.Words' ``PreferredWidth`` with ``PreferredWidthType``.
    ``type`` values: ``PreferredWidthType.AUTO`` (0),
    ``PERCENT`` (1), ``POINTS`` (2).
    """

    type: int = _PWT.AUTO
    value: float = 0.0

    @property
    def is_auto(self) -> bool:
        return self.type == _PWT.AUTO

    @classmethod
    def auto(cls) -> "FossPreferredWidth":
        return cls(type=_PWT.AUTO, value=0.0)

    @classmethod
    def from_percent(cls, percent: float) -> "FossPreferredWidth":
        return cls(type=_PWT.PERCENT, value=percent)

    @classmethod
    def from_points(cls, points: float) -> "FossPreferredWidth":
        return cls(type=_PWT.POINTS, value=points)


class FossCellFormat(BaseModel):
    width: float = 0.0
    preferred_width: FossPreferredWidth = Field(default_factory=FossPreferredWidth)
    vertical_alignment: int = 0
    vertical_merge: int = 0  # 0=None, 1=First, 2=Previous
    horizontal_merge: int = 0  # 0=None, 1=First, 2=Previous
    # OUT OF LDM MODEL: CellPr.GridSpan of Aspose.Words (internal, not in its public API): the grid columns the cell
    # spans, what its HTML writer writes as colspan. For Markdown tables written as HTML; accepted by the user
    # 2026-12-23.
    grid_span: int = 1
    top_padding: float = 0.0
    bottom_padding: float = 0.0
    left_padding: float = 0.0
    right_padding: float = 0.0
    shading: FossShading = Field(default_factory=FossShading)
    borders: list[FossBorder] = Field(default_factory=list)
    orientation: int = 0
    wrap_text: bool = True
    conditional_style: ConditionalStyleMask = Field(default_factory=ConditionalStyleMask)
    # REMOVED: fit_text


class FossCell(BaseModel, NodeCastMixin):
    type: str = Field(default="Cell", alias="_type")
    cell_format: FossCellFormat = Field(default_factory=FossCellFormat)
    # Paragraphs and nested tables in document order, as in ``FossBody`` and in the port (its ``Cell`` is a
    # ``CompositeNode``; ``paragraphs`` / ``tables`` are views there too).  Not from the "# REMOVED" lists: it
    # replaced the two separate lists, which lost the order (CO1), approved by the user 2026-12-01.
    children: list[BodyChild] = Field(default_factory=list)

    model_config = {"populate_by_name": True}

    @property
    def paragraphs(self) -> list[FossParagraph]:
        """Direct ``Paragraph`` children."""
        return [c for c in self.children if isinstance(c, FossParagraph)]

    @property
    def tables(self) -> list[FossTable]:
        """Direct ``Table`` children."""
        return [c for c in self.children if isinstance(c, FossTable)]


class FossRowFormat(BaseModel):
    height: float = 0.0
    height_rule: int = 0
    heading_format: bool = False
    allow_break_across_pages: bool = True  # row split control
    conditional_style: ConditionalStyleMask = Field(default_factory=ConditionalStyleMask)
    borders: list[FossBorder] = Field(default_factory=list)


class FossRow(BaseModel, NodeCastMixin):
    type: str = Field(default="Row", alias="_type")
    row_format: FossRowFormat = Field(default_factory=FossRowFormat)
    cells: list[FossCell] = Field(default_factory=list)
    # Per-row table-width override (OOXML <w:tblPrEx><w:tblW/>).
    # Analog of Table.preferred_width, applied at row level.
    preferred_width: FossPreferredWidth = Field(default_factory=FossPreferredWidth)

    model_config = {"populate_by_name": True}

    @model_validator(mode="before")
    @classmethod
    def _migrate_tblPrEx(cls, data: Any) -> Any:
        """Accept legacy ``_tblPrEx_width`` and old
        ``row_format.preferred_width`` keys.
        """
        if not isinstance(data, dict):
            return data
        pw = data.pop("_tblPrEx_width", None)
        rf = data.get("row_format")
        if isinstance(rf, dict) and pw is None:
            pw = rf.pop("preferred_width", None)
        if pw is not None and "preferred_width" not in data:
            data["preferred_width"] = pw
        return data


class FossTable(BaseModel, NodeCastMixin):
    type: Literal["Table"] = Field(default="Table", alias="_type")
    alignment: int = 0
    preferred_width: FossPreferredWidth = Field(default_factory=FossPreferredWidth)
    left_indent: float = 0.0
    left_padding: float = 0.0
    right_padding: float = 0.0
    top_padding: float = 0.0
    bottom_padding: float = 0.0
    style_name: str = ""
    text_wrapping: int = 0  # 0=None, 1=Default/Around
    title: str = ""
    description: str = ""
    rows: list[FossRow] = Field(default_factory=list)
    # Cell spacing (``w:tblCellSpacing``, pt): with it Word separates the
    # cells and draws the table's outer borders as a frame around them.
    allow_cell_spacing: bool = False
    cell_spacing: float = 0.0
    # Table-level borders (``w:tblBorders``, table style included), slots as
    # in ``FossCellFormat.borders``; empty when not known.
    # OUT OF LDM MODEL: this field is NOT from the "# REMOVED" lists of the original LDM (only fields listed there
    # may be restored). Added for A11 (cell-spacing frame), accepted temporarily by the user 2026-11-26 — do not add
    # more fields that are not in "# REMOVED".
    borders: list[FossBorder] = Field(default_factory=list)
    # Autofit layout (``w:tblLayout`` autofit, Word's default; False for a
    # fixed-layout table): columns may widen to fit their content.
    allow_auto_fit: bool = True
    # REMOVED: style_identifier, bidi

    _tblp_pr_attrs: dict[str, str] = PrivateAttr(default_factory=dict)

    model_config = {"populate_by_name": True}

    @property
    def first_row(self) -> FossRow | None:
        return self.rows[0] if self.rows else None

    @property
    def last_row(self) -> FossRow | None:
        return self.rows[-1] if self.rows else None


# ─────────────────────────────────────────────
# Body children
# ─────────────────────────────────────────────


class UnknownNode(BaseModel):
    type: str = Field(default="", alias="_type")
    model_config = {"extra": "allow", "populate_by_name": True}


def _parse_body_child(v: Any) -> FossParagraph | FossTable | UnknownNode:
    if isinstance(v, (FossParagraph, FossTable, UnknownNode)):
        return v
    if isinstance(v, dict):
        t = v.get("_type", "")
        if t == "Paragraph":
            return FossParagraph.model_validate(v)
        if t == "Table":
            return FossTable.model_validate(v)
        # Infer type from structure when _type is absent
        if not t:
            if "rows" in v:
                return FossTable.model_validate(v)
            if "runs" in v or "paragraph_format" in v or "_text" in v:
                return FossParagraph.model_validate(v)
        return UnknownNode.model_validate(v)
    raise ValueError(f"Cannot parse body child: {v!r}")


BodyChild = Annotated[
    Union[FossParagraph, FossTable, UnknownNode],
    BeforeValidator(_parse_body_child),
]

# Cell → BodyChild → Table → Row → Cell
FossCell.model_rebuild()
FossRow.model_rebuild()
FossTable.model_rebuild()


# ─────────────────────────────────────────────
# Text columns
# ─────────────────────────────────────────────


class FossTextColumn(BaseModel):
    width: float = 0.0
    space_after: float = 0.0


class TextColumns(BaseModel):
    count: int = 1
    evenly_spaced: bool = True
    spacing: float = 36.0
    line_between: bool = False
    columns: list[FossTextColumn] = Field(default_factory=list)


# ─────────────────────────────────────────────
# Section structure
# ─────────────────────────────────────────────


class FossPageSetup(BaseModel):
    paper_size: int = 0
    # ``model.enums.Orientation``; unrelated to ``CellFormat.orientation``,
    # which is a text-direction enum.
    orientation: int = 1  # 1=Portrait, 2=Landscape
    top_margin: float = 0.0
    bottom_margin: float = 0.0
    left_margin: float = 0.0
    right_margin: float = 0.0
    header_distance: float = 0.0
    footer_distance: float = 0.0
    gutter: float = 0.0  # Aspose.Words: PageSetup.Gutter — extra binding margin
    page_width: float = 0.0
    page_height: float = 0.0
    page_number_style: int = 0  # Roman, Arabic, letters...
    page_starting_number: int = 1  # section starts at page N
    restart_page_numbering: bool = False  # reset counter at section
    section_start: int = 2  # 0=Continuous,1=NewColumn,2=NextPage,3=EvenPage,4=OddPage
    different_first_page_header_footer: bool = False
    odd_and_even_pages_header_footer: bool = False  # enable odd/even headers
    text_columns: Optional[TextColumns] = None
    # REMOVED: multiple_pages, sheets_per_booklet,
    #          vertical_alignment, line_number_*, bidi, borders


# ``FossHeaderFooter.header_footer_type`` values. 0 / 1 (primary header / footer) are the only values older
# producers and consumers know, so they keep their meaning; the first-page and even-page stories follow, and
# ``value % 2`` tells a header (0) from a footer (1) for every value. (Not Aspose's ``HeaderFooterType``
# numbering, where 0 is the even header and 1 the primary header.)
HF_HEADER_PRIMARY, HF_FOOTER_PRIMARY = 0, 1
HF_HEADER_FIRST, HF_FOOTER_FIRST = 2, 3
HF_HEADER_EVEN, HF_FOOTER_EVEN = 4, 5


class FossHeaderFooter(BaseModel):
    type: str = Field(default="", alias="_type")
    header_footer_type: int | None = None  # HF_* above
    children: list[BodyChild] = Field(default_factory=list)

    model_config = {"populate_by_name": True}

    @property
    def paragraphs(self) -> list[FossParagraph]:
        return [c for c in self.children if isinstance(c, FossParagraph)]

    @property
    def tables(self) -> list[FossTable]:
        return [c for c in self.children if isinstance(c, FossTable)]


class FossBody(BaseModel, NodeCastMixin):
    type: str = Field(default="Body", alias="_type")
    children: list[BodyChild] = Field(default_factory=list)

    model_config = {"populate_by_name": True}

    @property
    def paragraphs(self) -> list[FossParagraph]:
        """Direct ``Paragraph`` children."""
        return [c for c in self.children if isinstance(c, FossParagraph)]

    @property
    def tables(self) -> list[FossTable]:
        """Direct ``Table`` children."""
        return [c for c in self.children if isinstance(c, FossTable)]

    def get_child_nodes(self, node_type: int = FossNodeType.ANY, deep: bool = False) -> list:
        """Child nodes, optionally filtered by :class:`NodeType`."""
        return _collect_child_nodes(self, node_type, deep)


class FossSection(BaseModel, NodeCastMixin):
    type: str = Field(default="Section", alias="_type")
    page_setup: FossPageSetup = Field(default_factory=FossPageSetup)
    body: FossBody = Field(default_factory=FossBody)
    headers_footers: list[FossHeaderFooter] = Field(default_factory=list)

    model_config = {"populate_by_name": True}


# ─────────────────────────────────────────────
# Styles
# ─────────────────────────────────────────────


class TableStyleFormat(BaseModel):
    """Table-level properties stored on table styles (``w:tblPr`` inside ``w:style``)."""

    borders: list[FossBorder] = Field(default_factory=list)
    left_padding: float = 0.0
    right_padding: float = 0.0
    top_padding: float = 0.0
    bottom_padding: float = 0.0


class TableStyleProperty(BaseModel):
    """Conditional formatting for a table region (``w:tblStylePr``)."""

    type: str = ""
    font: Optional[FossFont] = None
    shading: Optional[FossShading] = None
    borders: list[FossBorder] = Field(default_factory=list)
    paragraph_format: Optional["FossParagraphFormat"] = None


class FossStyle(BaseModel):
    name: str = ""
    type: int = 0  # 1=paragraph, 2=character, 3=table
    is_heading: bool = False
    base_style_name: str = ""
    next_paragraph_style_name: str = ""
    paragraph_format: FossParagraphFormat | None = None
    font: FossFont | None = None
    table_style_format: TableStyleFormat | None = None
    table_style_properties: list[TableStyleProperty] = Field(default_factory=list)
    style_identifier: int = 0
    built_in: bool = False
    priority: int = 99
    semi_hidden: bool = False
    unhide_when_used: bool = False
    locked: bool = False
    # REMOVED: is_quick_style, linked_style_name, aliases, automatically_update


# ─────────────────────────────────────────────
# Lists
# ─────────────────────────────────────────────


class FossListLevel(BaseModel):
    number_format: str = ""
    number_style: int = 0
    start_at: int = 1
    alignment: int = 0
    number_position: float = 0.0
    text_position: float = 0.0
    # ``<w:lvl><w:rPr>`` — formatting of the bullet / number glyph itself
    # (font name, size, italic, color).  Distinct from the paragraph
    # mark font carried on each individual list-item paragraph.
    font: Optional[FossFont] = None
    # Restart this level's counter when a higher level resets past N;
    # -1 disables restart entirely.
    restart_after_level: int = -1
    # 0=Tab (default), 1=Space, 2=Nothing.
    trailing_character: int = 0


class FossListLevelOverride(BaseModel):
    """One ``<w:lvlOverride>`` inside a concrete ``<w:num>``."""

    ilvl: int = 0
    start_at: Optional[int] = None
    list_level: Optional[FossListLevel] = None


class DocList(BaseModel):
    list_id: int = 0
    is_multi_level: bool = False
    list_levels: list[FossListLevel] = Field(default_factory=list)
    # ``<w:lvlOverride>`` entries on the concrete ``<w:num>`` element.
    overrides: list[FossListLevelOverride] = Field(default_factory=list)
    # REMOVED: is_list_style_definition, is_list_style_reference,
    #          is_restart_at_each_section

    @model_validator(mode="before")
    @classmethod
    def _migrate_levels_key(cls, data: Any) -> Any:
        """Accept legacy ``levels`` key (renamed to ``list_levels``)."""
        if isinstance(data, dict):
            if "levels" in data and "list_levels" not in data:
                data["list_levels"] = data.pop("levels")
        return data

    @model_validator(mode="after")
    def _validate_overrides(self) -> "DocList":
        """Aspose normalization: if any override carries ``start_at``,
        every override must have one (default 0 for those that didn't).
        """
        if not self.overrides:
            return self
        if any(ov.start_at is not None for ov in self.overrides):
            for ov in self.overrides:
                if ov.start_at is None:
                    ov.start_at = 0
        return self


# ─────────────────────────────────────────────
# Root Document
# ─────────────────────────────────────────────

# REMOVED entirely (16 classes; CompatibilityOptions restored as FossCompatibilityOptions, 3 options only):
#   EndnoteOptions, FootnoteOptions,
#   HyphenationOptions, ViewOptions, WriteProtection, Watermark,
#   Theme, ThemeColors, MailMergeSettings, FontInfo,
#   BuiltInProperties, TextColumns


class FossCompatibilityOptions(BaseModel):
    """The ``w:compat`` options the renderers use (names as in Aspose.Words).

    Defaults are those of a Word 2013+ document, so a reader that does not
    fill them keeps the current layout.
    """

    # Space between paragraphs is added up instead of Word's default (the
    # space before shrinks by the previous paragraph's space after).
    do_not_use_html_paragraph_auto_spacing: bool = False
    # Pre-2013 rule (DOC files): the paragraph mark after a page break that
    # ends a paragraph moves to the new page as an empty line.
    split_pg_break_and_para_mark: bool = False
    # Word 2013+ layout (``w:compatSetting`` compatibilityMode 15 and later; the
    # port's CompatibilityOptions.is_word_2013_or_later_compatible). Older modes
    # place a table so that its first cell's text, not its border, is at the
    # table indent (the cells reach into the margin by the cell margin).
    is_word_2013_or_later_compatible: bool = True


class FossDocument(BaseModel):
    type: str = Field(default="Document", alias="_type")
    default_tab_stop: float = 36.0
    page_color: str = ""
    page_count: int = 0
    doc_defaults_font: Optional[FossFont] = None
    compatibility_options: FossCompatibilityOptions = Field(default_factory=FossCompatibilityOptions)

    styles: list[FossStyle] = Field(default_factory=list)
    lists: list[DocList] = Field(default_factory=list)
    sections: list[FossSection] = Field(default_factory=list)
    # Aspose.Words: Document.built_in_document_properties, by property name (title, author, ...); non-empty only.
    built_in_properties: dict[str, str] = Field(default_factory=dict)

    model_config = {"populate_by_name": True}

    def get_child_nodes(self, node_type: int = FossNodeType.ANY, deep: bool = False) -> list:
        """Child nodes, optionally filtered by :class:`NodeType`."""
        return _collect_child_nodes(self, node_type, deep)

    @model_validator(mode="wrap")
    @classmethod
    def _absorb_legacy_hf(cls, data: Any, handler) -> "FossDocument":
        """Absorb legacy ``header_paragraphs`` / ``footer_paragraphs``
        from old serialized LDMs into per-section HeaderFooter objects.
        """
        hdr_raw = ftr_raw = None
        if isinstance(data, dict):
            hdr_raw = data.pop("header_paragraphs", None)
            ftr_raw = data.pop("footer_paragraphs", None)
        instance: "FossDocument" = handler(data)
        if (hdr_raw or ftr_raw) and instance.sections:
            sec = instance.sections[0]
            existing_types = {hf.header_footer_type for hf in sec.headers_footers}
            if hdr_raw and 0 not in existing_types:
                paras = [FossParagraph.model_validate(p) if isinstance(p, dict) else p for p in hdr_raw]
                sec.headers_footers.append(FossHeaderFooter(header_footer_type=0, children=paras))
            if ftr_raw and 1 not in existing_types:
                paras = [FossParagraph.model_validate(p) if isinstance(p, dict) else p for p in ftr_raw]
                sec.headers_footers.append(FossHeaderFooter(header_footer_type=1, children=paras))
        return instance

    @model_serializer(mode="wrap")
    def _emit_legacy_hf(self, handler) -> dict[str, Any]:
        """Emit ``header_paragraphs`` / ``footer_paragraphs`` in the
        serialized form for backward compatibility.
        """
        data = handler(self)
        data["header_paragraphs"] = [p.model_dump(by_alias=True) for p in self.header_paragraphs]
        data["footer_paragraphs"] = [p.model_dump(by_alias=True) for p in self.footer_paragraphs]
        return data

    @property
    def header_paragraphs(self) -> list[FossParagraph]:
        """Flat list of header paragraphs collected from all sections."""
        result: list[FossParagraph] = []
        for sec in self.sections:
            for hf in sec.headers_footers:
                if hf.header_footer_type == 0:
                    result.extend(hf.paragraphs)
        return result

    @property
    def footer_paragraphs(self) -> list[FossParagraph]:
        """Flat list of footer paragraphs collected from all sections."""
        result: list[FossParagraph] = []
        for sec in self.sections:
            for hf in sec.headers_footers:
                if hf.header_footer_type == 1:
                    result.extend(hf.paragraphs)
        return result

    # REMOVED root fields: node_type, attached_template,
    #   automatically_update_styles, compliance, custom_node_id,
    #   grammar_checked, has_macros, has_revisions, justification_mode,
    #   original_load_format, protection_type, punctuation_kerning,
    #   remove_personal_information, revisions_view, shade_form_data,
    #   show_grammatical_errors, show_spelling_errors, spelling_checked,
    #   track_revisions, versions_count,
    #   include_textboxes_footnotes_endnotes_in_stat,
    #   endnote_options, footnote_options,  (compatibility_options restored)
    #   hyphenation_options, view_options, write_protection, watermark,
    #   theme, mail_merge_settings, font_infos  (built_in_properties restored)

    # ── convenience helpers ──

    @property
    def all_paragraphs(self) -> list[FossParagraph]:
        """Flat list of direct body paragraphs only (excludes table cells)."""
        result: list[FossParagraph] = []
        for sec in self.sections:
            for child in sec.body.children:
                if isinstance(child, FossParagraph):
                    result.append(child)
        return result

    @property
    def tables(self) -> list[FossTable]:
        """Flat list of all top-level tables in the body."""
        return [
            child
            for sec in self.sections
            for child in sec.body.children
            if isinstance(child, FossTable)
        ]

    @property
    def all_tables(self) -> list[FossTable]:
        """Alias for tables (backwards compatibility)."""
        return self.tables

    @property
    def text(self) -> str:
        """Plain text of the whole document (body paragraphs only)."""
        return "\n".join(p.text for p in self.all_paragraphs if p.text)

    def get_list(self, list_id: int) -> DocList | None:
        """Look up a list definition by ID."""
        for dl in self.lists:
            if dl.list_id == list_id:
                return dl
        return None

    def resolve_list_level(self, list_id: int, level_num: int) -> FossListLevel | None:
        """Resolve the effective ``ListLevel`` for a list-id + level pair,
        applying any ``<w:lvlOverride>`` formatting from the concrete
        ``<w:num>`` element.
        """
        dl = self.get_list(list_id)
        if dl is None or not dl.list_levels:
            return None
        idx = min(level_num, len(dl.list_levels) - 1)
        base = dl.list_levels[idx]
        for ov in dl.overrides:
            if ov.ilvl != level_num:
                continue
            if ov.list_level is not None:
                return ov.list_level
            if ov.start_at is not None:
                return base.model_copy(update={"start_at": ov.start_at})
        return base

    def find_style(self, name: str) -> FossStyle | None:
        """Look up a style by its exact name."""
        for s in self.styles:
            if s.name == name:
                return s
        return None

    def headings(self, max_level: int = 9) -> list[FossParagraph]:
        """All heading paragraphs up to a given outline level."""
        return [
            p
            for p in self.all_paragraphs
            if p.paragraph_format.is_heading and p.paragraph_format.outline_level < max_level
        ]
