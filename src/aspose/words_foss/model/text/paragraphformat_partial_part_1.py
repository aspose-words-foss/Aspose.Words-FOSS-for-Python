from __future__ import annotations

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.collections import SortedList
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class ParagraphFormat_partial_part_1:
    @property
    def drop_cap_position(self) -> DropCapPosition:
        return DropCapPosition(self._ParagraphFormat__parent.fetch_para_attr(paraattr.DropCapPosition))

    @drop_cap_position.setter
    def drop_cap_position(self, value: DropCapPosition) -> None:
        if (self._ParagraphFormat__parent.get_direct_para_attr(paraattr.DropCapPosition) is None
                and value == DropCapPosition.None_):
            return

        self._ParagraphFormat__parent.set_para_attr(paraattr.DropCapPosition, value)

        # andrnosk: WORDSNET-6606 We need to set specific FrameRelativeHorizontalPosition and
        # FrameRelativeVerticalPosition upon specifying DropCapPosition.
        self.set_drop_cap_frame_relative_position(value)

    def fetch_attr(self, key: int) -> object:
        return self._ParagraphFormat__parent.fetch_para_attr(key)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self._ParagraphFormat__parent.fetch_inherited_para_attr(key)

    def fetch_inherited_shading_attr(self, key: int) -> object:
        return self._ParagraphFormat__parent.fetch_inherited_para_attr(key)

    def fetch_or_create_complex_para_attr(self, key: int) -> object:
        direct_value = self._ParagraphFormat__parent.get_direct_para_attr(key)

        if direct_value is not None:
            return direct_value

        default_value = ParaPr.fetch_default_attr(key)

        cloned_value = default_value.deep_clone_complex_attr()
        self._ParagraphFormat__parent.set_para_attr(key, cloned_value)

        return cloned_value

    @property
    def frame_height(self) -> float:
        height = self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameHeight)
        return convertutilcore.twip_to_point(height.value)

    @frame_height.setter
    def frame_height(self, value: float) -> None:
        height = self.fetch_or_create_complex_para_attr(paraattr.FrameHeight)
        height.value = convertutilcore.point_to_twip(value)

    @property
    def frame_height_rule(self) -> HeightRule:
        height = self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameHeight)
        return height.rule

    @frame_height_rule.setter
    def frame_height_rule(self, value: HeightRule) -> None:
        height = self.fetch_or_create_complex_para_attr(paraattr.FrameHeight)
        height.rule = value

    @property
    def frame_horizontal_distance_from_text(self) -> float:
        return convertutilcore.twip_to_point(
            int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameHorizontalDistanceFromText)))

    @frame_horizontal_distance_from_text.setter
    def frame_horizontal_distance_from_text(self, value: float) -> None:
        self._ParagraphFormat__parent.set_para_attr(
            paraattr.FrameHorizontalDistanceFromText, convertutilcore.point_to_twip(value))

    @property
    def frame_left(self) -> float:
        return convertutilcore.twip_to_point(int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameLeft)))

    @frame_left.setter
    def frame_left(self, value: float) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameLeft, convertutilcore.point_to_twip(value))

    @property
    def frame_lock_anchor(self) -> bool:
        return bool(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameLockAnchor))

    @frame_lock_anchor.setter
    def frame_lock_anchor(self, value: bool) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameLockAnchor, value)

    @property
    def frame_suppress_overlap(self) -> bool:
        return bool(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameSuppressOverlap))

    @frame_suppress_overlap.setter
    def frame_suppress_overlap(self, value: bool) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameSuppressOverlap, value)

    @property
    def frame_text_orientation(self) -> TextOrientation:
        return TextOrientation(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameTextOrientation))

    @frame_text_orientation.setter
    def frame_text_orientation(self, value: TextOrientation) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameTextOrientation, value)

    @property
    def frame_top(self) -> float:
        return convertutilcore.twip_to_point(int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameTop)))

    @frame_top.setter
    def frame_top(self, value: float) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameTop, convertutilcore.point_to_twip(value))

    @property
    def frame_vertical_distance_from_text(self) -> float:
        return convertutilcore.twip_to_point(
            int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameVerticalDistanceFromText)))

    @frame_vertical_distance_from_text.setter
    def frame_vertical_distance_from_text(self, value: float) -> None:
        self._ParagraphFormat__parent.set_para_attr(
            paraattr.FrameVerticalDistanceFromText, convertutilcore.point_to_twip(value))

    @property
    def frame_width(self) -> float:
        return convertutilcore.twip_to_point(int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameWidth)))

    @frame_width.setter
    def frame_width(self, value: float) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameWidth, convertutilcore.point_to_twip(value))

    def get_direct_border_attr(self, key: int) -> object:
        return self._ParagraphFormat__parent.get_direct_para_attr(key)

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameHorizontalAlignment))

    @horizontal_alignment.setter
    def horizontal_alignment(self, value: HorizontalAlignment) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameHorizontalAlignment, value)

    @property
    def is_heading(self) -> bool:
        return self.style.is_heading

    @property
    def istd(self) -> int:
        istd = self._ParagraphFormat__parent.get_direct_para_attr(paraattr.Istd)
        # When getting the style of the paragraph, don't try to retrieve the value from the parent
        # since the parent is the style and it will result in an endless loop.
        if istd is not None:
            return int(istd)
        return int(ParaPr.fetch_default_attr(paraattr.Istd))

    @istd.setter
    def istd(self, value: int) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.Istd, value)

    @property
    def line_spacing(self) -> float:
        spacing = self._ParagraphFormat__parent.fetch_para_attr(paraattr.LineSpacing)
        return convertutilcore.twip_to_point(spacing.value)

    @line_spacing.setter
    def line_spacing(self, value: float) -> None:
        spacing = self.fetch_or_create_complex_para_attr(paraattr.LineSpacing)
        spacing.value = convertutilcore.point_to_twip(value)

    @property
    def line_spacing_in_lines(self) -> float:
        return convertutilcore.point_to_line(self.line_spacing)

    @property
    def line_spacing_rule(self) -> LineSpacingRule:
        return self._ParagraphFormat__parent.fetch_para_attr(paraattr.LineSpacing).rule

    @line_spacing_rule.setter
    def line_spacing_rule(self, value: LineSpacingRule) -> None:
        spacing = self.fetch_or_create_complex_para_attr(paraattr.LineSpacing)
        spacing.rule = value

    @property
    def lines_to_drop(self) -> int:
        return int(self._ParagraphFormat__parent.fetch_para_attr(paraattr.DropCapLinesToDrop))

    @lines_to_drop.setter
    def lines_to_drop(self, value: int) -> None:
        if value < 0:
            raise ArgumentOutOfRangeException("value")

        self._ParagraphFormat__parent.set_para_attr(paraattr.DropCapLinesToDrop, value)

    @property
    def outline_level(self) -> OutlineLevel:
        return OutlineLevel(self._ParagraphFormat__parent.fetch_para_attr(paraattr.OutlineLevel))

    @outline_level.setter
    def outline_level(self, value: OutlineLevel) -> None:
        if (value < OutlineLevel.Level1) or (value > OutlineLevel.BodyText):
            raise ArgumentOutOfRangeException("value")

        self._ParagraphFormat__parent.set_para_attr(paraattr.OutlineLevel, value)

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return ParaPr.PossibleBorderKeys

    @property
    def relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(
            self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameRelativeHorizontalPosition))

    @relative_horizontal_position.setter
    def relative_horizontal_position(self, value: RelativeHorizontalPosition) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameRelativeHorizontalPosition, value)

    @property
    def relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(
            self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameRelativeVerticalPosition))

    @relative_vertical_position.setter
    def relative_vertical_position(self, value: RelativeVerticalPosition) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameRelativeVerticalPosition, value)

    def set_border_attr(self, key: int, value: object) -> None:
        self._ParagraphFormat__parent.set_para_attr(key, value)

    def set_drop_cap_frame_relative_position(self, value: DropCapPosition) -> None:
        if value == DropCapPosition.Margin:
            self._ParagraphFormat__parent.set_para_attr(
                paraattr.FrameRelativeHorizontalPosition, RelativeHorizontalPosition.Page)
            self._ParagraphFormat__parent.set_para_attr(
                paraattr.FrameRelativeVerticalPosition, RelativeHorizontalPosition.Default)
        elif value == DropCapPosition.Normal:
            self._ParagraphFormat__parent.set_para_attr(
                paraattr.FrameRelativeHorizontalPosition, RelativeHorizontalPosition.Default)
            self._ParagraphFormat__parent.set_para_attr(
                paraattr.FrameRelativeVerticalPosition, RelativeHorizontalPosition.Default)
        # DropCapPosition.None and any other value: nothing to set

    @property
    def shading(self) -> Shading:
        # <<GetOrCreateComplexAttr>> pattern
        shading = self._ParagraphFormat__parent.get_direct_para_attr(paraattr.Shading)
        if shading is None:
            shading = Shading(self, paraattr.Shading)
            self._ParagraphFormat__parent.set_para_attr(paraattr.Shading, shading)
        return shading

    @property
    def snap_to_grid(self) -> bool:
        return bool(self._ParagraphFormat__parent.fetch_para_attr(paraattr.SnapToGrid))

    @snap_to_grid.setter
    def snap_to_grid(self, value: bool) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.SnapToGrid, value)

    @property
    def style(self) -> Style:
        styles = self._ParagraphFormat__styles
        if styles is None:
            return None

        document = styles.document
        if document.node_type == NodeType.Document:
            revisions_view = document.revisions_view
        else:
            revisions_view = RevisionsView.Original

        # Try to get RevisionViews aware Istd.
        istd_value = self._ParagraphFormat__parent.get_direct_para_attr(paraattr.Istd, revisions_view)
        istd = int(istd_value) if istd_value is not None else self.istd

        return styles.fetch_by_istd(istd, styleindex.Normal)

    @style.setter
    def style(self, value: Style) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if value.document is not self._ParagraphFormat__styles.document:
            raise ArgumentException("This style belongs to a different document.")

        if value.type_ != StyleType.Paragraph:
            raise ArgumentException("This style is not a paragraph style.")

        self.istd = value.istd

    @property
    def style_identifier(self) -> StyleIdentifier:
        return self.style.style_identifier

    @style_identifier.setter
    def style_identifier(self, value: StyleIdentifier) -> None:
        self.style = self._ParagraphFormat__styles.fetch_by_sti(value)

    @property
    def style_name(self) -> str:
        return self.style.name

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.style = self._ParagraphFormat__styles.fetch_by_name(value)

    @property
    def tab_stops(self) -> TabStopCollection:
        # <<GetOrCreateComplexAttr>> pattern
        tab_stops = self._ParagraphFormat__parent.get_direct_para_attr(paraattr.TabStops)
        if tab_stops is None:
            tab_stops = TabStopCollection()
            self._ParagraphFormat__parent.set_para_attr(paraattr.TabStops, tab_stops)
        return tab_stops

    def to_string(self) -> str:
        return object.__str__(self) + '.' + str(hash(self))

    @property
    def vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameVerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: VerticalAlignment) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameVerticalAlignment, value)

    @property
    def wrap_type(self) -> WrapType:
        return WrapType(self._ParagraphFormat__parent.fetch_para_attr(paraattr.FrameWrapType))

    @wrap_type.setter
    def wrap_type(self, value: WrapType) -> None:
        self._ParagraphFormat__parent.set_para_attr(paraattr.FrameWrapType, value)