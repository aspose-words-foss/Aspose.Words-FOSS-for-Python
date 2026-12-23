from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.borders.shading import Shading
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.frameformat import FrameFormat
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    FrameFormat = _lazy_import(globals(), 'FrameFormat', 'aspose.words_foss.model.text.frameformat', 'FrameFormat')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.parapr import ParaPr


class ParaPr_partial_part_1:
    @property
    def baseline_alignment(self) -> BaselineAlignment:
        return BaselineAlignment(self.fetch_attr(paraattr.BaselineAlignment))

    @baseline_alignment.setter
    def baseline_alignment(self, value: BaselineAlignment) -> None:
        self.set_attr(paraattr.BaselineAlignment, value)

    @property
    def bidi(self) -> bool:
        return bool(self.fetch_attr(paraattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_attr(paraattr.Bidi, value)

    @property
    def border_bar(self) -> Border:
        return self.fetch_attr(paraattr.BorderBar)

    @border_bar.setter
    def border_bar(self, value: Border) -> None:
        self.set_attr(paraattr.BorderBar, value)

    @property
    def border_between(self) -> Border:
        return self.fetch_attr(paraattr.BorderBetween)

    @border_between.setter
    def border_between(self, value: Border) -> None:
        self.set_attr(paraattr.BorderBetween, value)

    @property
    def border_bottom(self) -> Border:
        return self.fetch_attr(paraattr.BorderBottom)

    @border_bottom.setter
    def border_bottom(self, value: Border) -> None:
        self.set_attr(paraattr.BorderBottom, value)

    @property
    def border_left(self) -> Border:
        return self.fetch_attr(paraattr.BorderLeft)

    @border_left.setter
    def border_left(self, value: Border) -> None:
        self.set_attr(paraattr.BorderLeft, value)

    @property
    def border_right(self) -> Border:
        return self.fetch_attr(paraattr.BorderRight)

    @border_right.setter
    def border_right(self, value: Border) -> None:
        self.set_attr(paraattr.BorderRight, value)

    @property
    def border_top(self) -> Border:
        return self.fetch_attr(paraattr.BorderTop)

    @border_top.setter
    def border_top(self, value: Border) -> None:
        self.set_attr(paraattr.BorderTop, value)

    @property
    def collapsed(self) -> bool:
        return bool(self.fetch_attr(paraattr.Collapsed))

    @collapsed.setter
    def collapsed(self, value: bool) -> None:
        self.set_attr(paraattr.Collapsed, value)

    @property
    def drop_cap_lines_to_drop(self) -> int:
        return int(self.fetch_attr(paraattr.DropCapLinesToDrop))

    @drop_cap_lines_to_drop.setter
    def drop_cap_lines_to_drop(self, value: int) -> None:
        self.set_attr(paraattr.DropCapLinesToDrop, value)

    @property
    def drop_cap_position(self) -> DropCapPosition:
        return DropCapPosition(self.fetch_attr(paraattr.DropCapPosition))

    @drop_cap_position.setter
    def drop_cap_position(self, value: DropCapPosition) -> None:
        self.set_attr(paraattr.DropCapPosition, value)

    def ensure_has_number_revision(self) -> None:
        from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision

        if self.number_revision is None:
            self.number_revision = ParagraphNumberRevision()

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        from aspose.words_foss.model.text.parapr import ParaPr

        return ParaPr._ParaPr__defaults.fetch_attr(key)

    @property
    def frame_height(self) -> int:
        return self.fetch_attr(paraattr.FrameHeight).value

    @frame_height.setter
    def frame_height(self, value: int) -> None:
        self.get_or_create_complex_attr(paraattr.FrameHeight).value = value

    @property
    def frame_height_rule(self) -> HeightRule:
        return self.fetch_attr(paraattr.FrameHeight).rule

    @frame_height_rule.setter
    def frame_height_rule(self, value: HeightRule) -> None:
        self.get_or_create_complex_attr(paraattr.FrameHeight).rule = value

    @property
    def frame_horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self.fetch_attr(paraattr.FrameHorizontalAlignment))

    @frame_horizontal_alignment.setter
    def frame_horizontal_alignment(self, value: HorizontalAlignment) -> None:
        self.set_attr(paraattr.FrameHorizontalAlignment, value)

    @property
    def frame_horizontal_distance_from_text(self) -> int:
        return int(self.fetch_attr(paraattr.FrameHorizontalDistanceFromText))

    def frame_inheritance_hack(self, dstParaPr: "ParaPr") -> None:
        if self.frame_vertical_alignment != VerticalAlignment.None_:
            dstParaPr.remove(paraattr.FrameTop)
        elif self.frame_top > 0:
            dstParaPr.remove(paraattr.FrameVerticalAlignment)

        if self.frame_horizontal_alignment != HorizontalAlignment.None_:
            dstParaPr.remove(paraattr.FrameLeft)
        elif self.frame_left > 0:
            dstParaPr.remove(paraattr.FrameHorizontalAlignment)

    @property
    def frame_left(self) -> int:
        return int(self.fetch_attr(paraattr.FrameLeft))

    @frame_left.setter
    def frame_left(self, value: int) -> None:
        self.set_attr(paraattr.FrameLeft, value)

    @property
    def frame_lock_anchor(self) -> bool:
        return bool(self.fetch_attr(paraattr.FrameLockAnchor))

    @property
    def frame_relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(self.fetch_attr(paraattr.FrameRelativeHorizontalPosition))

    @property
    def frame_relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(self.fetch_attr(paraattr.FrameRelativeVerticalPosition))

    @property
    def frame_suppress_overlap(self) -> bool:
        return bool(self.fetch_attr(paraattr.FrameSuppressOverlap))

    @frame_suppress_overlap.setter
    def frame_suppress_overlap(self, value: bool) -> None:
        self.set_attr(paraattr.FrameSuppressOverlap, value)

    @property
    def frame_text_orientation(self) -> TextOrientation:
        return TextOrientation(self.fetch_attr(paraattr.FrameTextOrientation))

    @property
    def frame_top(self) -> int:
        return int(self.fetch_attr(paraattr.FrameTop))

    @frame_top.setter
    def frame_top(self, value: int) -> None:
        self.set_attr(paraattr.FrameTop, value)

    @property
    def frame_vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self.fetch_attr(paraattr.FrameVerticalAlignment))

    @frame_vertical_alignment.setter
    def frame_vertical_alignment(self, value: VerticalAlignment) -> None:
        self.set_attr(paraattr.FrameVerticalAlignment, value)

    @property
    def frame_vertical_distance_from_text(self) -> int:
        return int(self.fetch_attr(paraattr.FrameVerticalDistanceFromText))

    @property
    def frame_width(self) -> int:
        return int(self.fetch_attr(paraattr.FrameWidth))

    @frame_width.setter
    def frame_width(self, value: int) -> None:
        self.set_attr(paraattr.FrameWidth, value)

    @property
    def frame_wrap_type(self) -> WrapType:
        return WrapType(self.fetch_attr(paraattr.FrameWrapType))

    def get_defaults(self) -> AttrCollection:
        from aspose.words_foss.model.text.parapr import ParaPr

        return ParaPr._ParaPr__defaults

    @property
    def has_frame_attributes(self) -> bool:
        return (
            self.has_frame_height
            or self.has_frame_width
            or self.has_frame_left
            or self.has_frame_top
            or self.has_frame_horizontal_alignment
            or self.has_frame_vertical_alignment
            or self.has_frame_relative_horizontal_position
            or self.has_frame_relative_vertical_position
        )

    @property
    def has_frame_height(self) -> bool:
        return self.contains_key(paraattr.FrameHeight)

    @property
    def has_frame_horizontal_alignment(self) -> bool:
        return self.contains_key(paraattr.FrameHorizontalAlignment)

    @property
    def has_frame_left(self) -> bool:
        return self.contains_key(paraattr.FrameLeft)

    @property
    def has_frame_relative_horizontal_position(self) -> bool:
        return self.contains_key(paraattr.FrameRelativeHorizontalPosition)

    @property
    def has_frame_relative_vertical_position(self) -> bool:
        return self.contains_key(paraattr.FrameRelativeVerticalPosition)

    @property
    def has_frame_top(self) -> bool:
        return self.contains_key(paraattr.FrameTop)

    @property
    def has_frame_vertical_alignment(self) -> bool:
        return self.contains_key(paraattr.FrameVerticalAlignment)

    @property
    def has_frame_width(self) -> bool:
        return self.contains_key(paraattr.FrameWidth)

    @property
    def html_block_id(self) -> int:
        return int(self.fetch_attr(paraattr.HtmlBlockId))

    @html_block_id.setter
    def html_block_id(self, value: int) -> None:
        self.set_attr(paraattr.HtmlBlockId, value)

    @property
    def html_margin_bottom(self) -> int:
        return int(self.fetch_attr(paraattr.HtmlMarginBottom))

    @property
    def html_margin_left(self) -> int:
        return int(self.fetch_attr(paraattr.HtmlMarginLeft))

    @property
    def html_margin_right(self) -> int:
        return int(self.fetch_attr(paraattr.HtmlMarginRight))

    @property
    def html_margin_top(self) -> int:
        return int(self.fetch_attr(paraattr.HtmlMarginTop))

    @property
    def is_explicitly_not_list_item(self) -> bool:
        return self.contains_key(paraattr.ListId) and self.list_id == 0

    @property
    def is_floating(self) -> bool:
        return FrameFormat.is_floating_core(self)

    def is_same_floating_positioning(self, rhs: "ParaPr") -> bool:
        is_apo1 = self.is_floating
        is_apo2 = rhs.is_floating

        # A quick way to get out if both are not absolutely positioned.
        if not is_apo1 and not is_apo2:
            return True

        # A quick way to get out if one is absolutely positioned and the other is not.
        if is_apo1 != is_apo2:
            return False

        # Now we have to compare all frame attributes thoroughly.
        if self.frame_relative_horizontal_position != rhs.frame_relative_horizontal_position:
            return False

        if self.frame_relative_vertical_position != rhs.frame_relative_vertical_position:
            return False

        if self.frame_left != rhs.frame_left:
            return False

        if self.frame_top != rhs.frame_top:
            return False

        if self.frame_horizontal_alignment != rhs.frame_horizontal_alignment:
            return False

        if self.frame_vertical_alignment != rhs.frame_vertical_alignment:
            return False

        if self.frame_width != rhs.frame_width:
            return False

        if self.frame_height != rhs.frame_height:
            return False

        if self.frame_height_rule != rhs.frame_height_rule:
            return False

        if self.frame_horizontal_distance_from_text != rhs.frame_horizontal_distance_from_text:
            return False

        if self.frame_vertical_distance_from_text != rhs.frame_vertical_distance_from_text:
            return False

        if self.frame_wrap_type != rhs.frame_wrap_type:
            return False

        if self.frame_lock_anchor != rhs.frame_lock_anchor:
            return False

        if self.frame_text_orientation != rhs.frame_text_orientation:
            return False

        return True

    @property
    def list_id(self) -> int:
        return int(self.fetch_attr(paraattr.ListId))

    @list_id.setter
    def list_id(self, value: int) -> None:
        self.set_attr(paraattr.ListId, value)

    @property
    def outline_level(self) -> OutlineLevel:
        return OutlineLevel(self.fetch_attr(paraattr.OutlineLevel))

    @outline_level.setter
    def outline_level(self, value: OutlineLevel) -> None:
        self.set_attr(paraattr.OutlineLevel, value)

    def remove_clear_tab_stops(self) -> None:
        tab_stops = self.tab_stops
        if tab_stops is not None:
            tab_stops.remove_clear_tab_stops()

    def remove_floating_attrs(self) -> None:
        from aspose.words_foss.model.text.parapr import ParaPr

        for attr in ParaPr.FloatingAttrs:
            self.remove(attr)

    @staticmethod
    def reverse_alignment(alignment: ParagraphAlignment) -> ParagraphAlignment:
        if alignment == ParagraphAlignment.Left:
            return ParagraphAlignment.Right
        elif alignment == ParagraphAlignment.Right:
            return ParagraphAlignment.Left
        else:
            return alignment

    def set_para_attr(self, key: int, value: object) -> None:
        self.set_attr(key, value)

    @property
    def shading(self) -> Shading:
        return self.fetch_attr(paraattr.Shading)

    @shading.setter
    def shading(self, value: Shading) -> None:
        self.set_attr(paraattr.Shading, value)

    @property
    def space_after_auto(self) -> bool:
        return bool(self.fetch_attr(paraattr.SpaceAfterAuto))

    @space_after_auto.setter
    def space_after_auto(self, value: bool) -> None:
        self.set_attr(paraattr.SpaceAfterAuto, value)

    @property
    def suppress_auto_hyphens(self) -> bool:
        return bool(self.fetch_attr(paraattr.SuppressAutoHyphens))

    @suppress_auto_hyphens.setter
    def suppress_auto_hyphens(self, value: bool) -> None:
        self.set_attr(paraattr.SuppressAutoHyphens, value)

    @property
    def widow_control(self) -> bool:
        return bool(self.fetch_attr(paraattr.WidowControl))

    @widow_control.setter
    def widow_control(self, value: bool) -> None:
        self.set_attr(paraattr.WidowControl, value)