from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class FrameFormat:
    def __init__(self, parent: IParaAttrSource) -> None:
        self.__parent: IParaAttrSource = parent

    @staticmethod
    def has_horizontal_rule(attrs: IParaAttrSource) -> bool:
        frame_left = int(attrs.fetch_para_attr(paraattr.FrameLeft))
        if frame_left > 0:
            return True

        horizontal_alignment = HorizontalAlignment(
            attrs.fetch_para_attr(paraattr.FrameHorizontalAlignment))
        # According to tests these both values are defaults.
        if (horizontal_alignment != HorizontalAlignment.None_) and (
                horizontal_alignment != HorizontalAlignment.Left):
            return True

        relative_horizontal_position = RelativeHorizontalPosition(
            attrs.fetch_para_attr(paraattr.FrameRelativeHorizontalPosition))

        return relative_horizontal_position != RelativeHorizontalPosition.Column

    @staticmethod
    def has_vertical_rule(attrs: IParaAttrSource) -> bool:
        frame_top = int(attrs.fetch_para_attr(paraattr.FrameTop))
        if frame_top > 0:
            return True

        vertical_alignment = VerticalAlignment(
            attrs.fetch_para_attr(paraattr.FrameVerticalAlignment))

        # According to tests these both values are defaults.
        if (vertical_alignment != VerticalAlignment.None_) and (
                vertical_alignment != VerticalAlignment.Inline):
            return True

        relative_vertical_position = RelativeVerticalPosition(
            attrs.fetch_para_attr(paraattr.FrameRelativeVerticalPosition))

        # According to tests these both values are default.
        if (relative_vertical_position != RelativeVerticalPosition.Margin) and (
                relative_vertical_position != RelativeVerticalPosition.Page):
            return True

        return False

    @property
    def height(self) -> float:
        height = self.__parent.fetch_para_attr(paraattr.FrameHeight)
        return convertutilcore.twip_to_point(height.value)

    @property
    def height_rule(self) -> HeightRule:
        height = self.__parent.fetch_para_attr(paraattr.FrameHeight)
        return height.rule

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(
            self.__parent.fetch_para_attr(paraattr.FrameHorizontalAlignment))

    @property
    def horizontal_distance_from_text(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FrameHorizontalDistanceFromText)))

    @property
    def horizontal_position(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FrameLeft)))

    @staticmethod
    def is_floating_core(attrs: IParaAttrSource) -> bool:
        if FrameFormat.has_horizontal_rule(attrs) or FrameFormat.has_vertical_rule(attrs):
            return True

        height = attrs.fetch_para_attr(paraattr.FrameHeight)
        if height.value > 0:
            return True

        frame_width = int(attrs.fetch_para_attr(paraattr.FrameWidth))
        if frame_width > 0:
            return True

        # Also it seems that FrameWrapType other than Inline makes floater as well.
        # WORDSNET-6396 Always treat drop capitals as frames.
        wrap_type = WrapType(attrs.fetch_para_attr(paraattr.FrameWrapType))
        drop_cap_position = DropCapPosition(
            attrs.fetch_para_attr(paraattr.DropCapPosition))

        return not ((wrap_type == WrapType.Inline) and
                    (drop_cap_position == DropCapPosition.None_))

    @property
    def is_frame(self) -> bool:
        return FrameFormat.is_floating_core(self.__parent)

    @property
    def relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(
            self.__parent.fetch_para_attr(paraattr.FrameRelativeHorizontalPosition))

    @property
    def relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(
            self.__parent.fetch_para_attr(paraattr.FrameRelativeVerticalPosition))

    @property
    def vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(
            self.__parent.fetch_para_attr(paraattr.FrameVerticalAlignment))

    @property
    def vertical_distance_from_text(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FrameVerticalDistanceFromText)))

    @property
    def vertical_position(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FrameTop)))

    @property
    def width(self) -> float:
        return convertutilcore.twip_to_point(
            int(self.__parent.fetch_para_attr(paraattr.FrameWidth)))