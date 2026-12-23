from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.ifill import IFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.filldimensiontype import FillDimensionType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifillable import IFillable
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FillDimensionType = _lazy_import(globals(), 'FillDimensionType', 'aspose.words_foss.model.drawing.core.filldimensiontype', 'FillDimensionType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')


class VmlFill(IFill):
    __corner_rect_1: list[float] = [0.0, 0.0, 0.0, 0.0]
    __corner_rect_2: list[float] = [1.0, 0.0, 1.0, 0.0]
    __corner_rect_3: list[float] = [0.0, 1.0, 0.0, 1.0]
    __corner_rect_4: list[float] = [1.0, 1.0, 1.0, 1.0]
    __center_rect: list[float] = [0.5, 0.5, 0.5, 0.5]
    __value_out_of_range: str = "The specified value is out of range."

    def __init__(self) -> None:
        self.__parent: IFillable = None

    @property
    def angle(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillAngle)))

    @angle.setter
    def angle(self, value: float) -> None:
        self.set_attr(shapeattr.FillAngle, convertutilcore.double_to_fixed(value))

    @property
    def color_2_internal(self) -> DrColor:
        return self.fetch_attr(shapeattr.FillBackColor)

    @color_2_internal.setter
    def color_2_internal(self, value: DrColor) -> None:
        self.set_attr(shapeattr.FillBackColor, value)

    @property
    def color_internal(self) -> DrColor:
        return self.fetch_attr(shapeattr.FillColor)

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.set_attr(shapeattr.FillColor, value)

    @property
    def color_internal_unmodified(self) -> DrColor:
        return self.color_internal

    def fetch_attr(self, key: int) -> object:
        return self.shape.fetch_shape_attr_internal(key)

    @property
    def fill_type(self) -> FillTypeCore:
        return FillTypeCore(self.fetch_attr(shapeattr.FillType))

    @fill_type.setter
    def fill_type(self, value: FillTypeCore) -> None:
        self.set_attr(shapeattr.FillType, value)

    @property
    def focus(self) -> int:
        return int(self.fetch_attr(shapeattr.FillFocus))

    @focus.setter
    def focus(self, value: int) -> None:
        if value < -100 or value > 100:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.FillFocus, value)

    @property
    def focus_bottom(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillToBottom)))

    @focus_bottom.setter
    def focus_bottom(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.FillToBottom, convertutilcore.double_to_fixed(value))

    @property
    def focus_left(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillToLeft)))

    @focus_left.setter
    def focus_left(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.FillToLeft, convertutilcore.double_to_fixed(value))

    @property
    def focus_right(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillToRight)))

    @focus_right.setter
    def focus_right(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.FillToRight, convertutilcore.double_to_fixed(value))

    @property
    def focus_top(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillToTop)))

    @focus_top.setter
    def focus_top(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(shapeattr.FillToTop, convertutilcore.double_to_fixed(value))

    @staticmethod
    def get_focus_positions(style: GradientStyle, variant: GradientVariant) -> list[float]:
        if style == GradientStyle.FromCorner:
            if variant == GradientVariant.Variant1:
                return VmlFill.__corner_rect_1
            if variant == GradientVariant.Variant2:
                return VmlFill.__corner_rect_2
            if variant == GradientVariant.Variant3:
                return VmlFill.__corner_rect_3
            if variant == GradientVariant.Variant4:
                return VmlFill.__corner_rect_4
            raise ArgumentOutOfRangeException("variant", variant, VmlFill.__value_out_of_range)
        if style == GradientStyle.FromCenter:
            return VmlFill.__center_rect
        raise ArgumentOutOfRangeException("style", style, VmlFill.__value_out_of_range)

    @staticmethod
    def get_from_center_gradient_focus(variant: GradientVariant) -> int:
        if variant == GradientVariant.Variant1:
            return 100
        if variant == GradientVariant.Variant2:
            return 0
        raise ArgumentOutOfRangeException("variant", variant, VmlFill.__value_out_of_range)

    def get_from_center_gradient_variant(self) -> GradientVariant:
        focus = self.focus
        if focus == 0:
            return GradientVariant.Variant2
        if focus == 100:
            return GradientVariant.Variant1
        return GradientVariant.None_

    @staticmethod
    def get_from_corner_gradient_focus(variant: GradientVariant) -> int:
        if (variant == GradientVariant.Variant1
                or variant == GradientVariant.Variant2
                or variant == GradientVariant.Variant3
                or variant == GradientVariant.Variant4):
            return 100
        raise ArgumentOutOfRangeException("variant", variant, VmlFill.__value_out_of_range)

    def get_from_corner_gradient_variant(self) -> GradientVariant:
        focus_positions = [self.focus_left, self.focus_top, self.focus_right, self.focus_bottom]
        if arrayutil.is_array_equal(focus_positions, VmlFill.__corner_rect_1):
            return GradientVariant.Variant1

        if arrayutil.is_array_equal(focus_positions, VmlFill.__corner_rect_2):
            return GradientVariant.Variant2

        if arrayutil.is_array_equal(focus_positions, VmlFill.__corner_rect_3):
            return GradientVariant.Variant3

        if arrayutil.is_array_equal(focus_positions, VmlFill.__corner_rect_4):
            return GradientVariant.Variant4

        return GradientVariant.None_

    @staticmethod
    def get_gradient_focus(style: GradientStyle, variant: GradientVariant) -> int:
        if (style == GradientStyle.Horizontal
                or style == GradientStyle.Vertical
                or style == GradientStyle.DiagonalUp
                or style == GradientStyle.DiagonalDown):
            return VmlFill.get_linear_gradient_focus(style, variant)
        if style == GradientStyle.FromCorner:
            return VmlFill.get_from_corner_gradient_focus(variant)
        if style == GradientStyle.FromCenter:
            return VmlFill.get_from_center_gradient_focus(variant)
        raise ArgumentOutOfRangeException("style", style, VmlFill.__value_out_of_range)

    @staticmethod
    def get_linear_gradient_angle(style: GradientStyle) -> float:
        if style == GradientStyle.Horizontal:
            return 0.0
        if style == GradientStyle.Vertical:
            return -90.0
        if style == GradientStyle.DiagonalUp:
            return -135.0
        if style == GradientStyle.DiagonalDown:
            return -45.0
        return 0.0

    @staticmethod
    def get_linear_gradient_focus(style: GradientStyle, variant: GradientVariant) -> int:

        if variant == GradientVariant.Variant4:
            return -50 if style == GradientStyle.Horizontal else 50
        if variant == GradientVariant.Variant3:
            return 50 if style == GradientStyle.Horizontal else -50
        if variant == GradientVariant.Variant2:
            return 100 if style == GradientStyle.DiagonalDown else 0
        if variant == GradientVariant.Variant1:
            return 0 if style == GradientStyle.DiagonalDown else 100
        raise ArgumentOutOfRangeException("variant", variant, VmlFill.__value_out_of_range)

    @staticmethod
    def get_linear_gradient_style(angle: float) -> GradientStyle:
        # Fit value to diapason from -360 to 360 degrees.
        if abs(angle) > 360:
            angle = math.fmod(angle, 360)

        if mathutil.is_zero(angle):
            return GradientStyle.Horizontal

        if mathutil.are_equal(angle, -90.0):
            return GradientStyle.Vertical

        if mathutil.are_equal(angle, -135.0):
            return GradientStyle.DiagonalUp

        if mathutil.are_equal(angle, -45.0):
            return GradientStyle.DiagonalDown

        return GradientStyle.None_

    def get_linear_gradient_variant(self, style: GradientStyle) -> GradientVariant:

        focus = self.focus
        if focus == 50:
            return GradientVariant.Variant3 if style == GradientStyle.Horizontal else GradientVariant.Variant4
        if focus == -50:
            return GradientVariant.Variant4 if style == GradientStyle.Horizontal else GradientVariant.Variant3
        if focus == 100:
            return GradientVariant.Variant2 if style == GradientStyle.DiagonalDown else GradientVariant.Variant1
        if focus == 0:
            return GradientVariant.Variant1 if style == GradientStyle.DiagonalDown else GradientVariant.Variant2
        return GradientVariant.None_

    @property
    def gradient_colors(self) -> list[GradientColor]:
        return self.fetch_attr(shapeattr.FillShadeColors)

    @property
    def gradient_style(self) -> GradientStyle:
        if self.shape is None:
            return GradientStyle.None_

        fill_type = FillTypeCore(self.fetch_attr(shapeattr.FillType))
        # Path gradient.
        if fill_type == FillTypeCore.ShadeCenter:
            return GradientStyle.FromCorner
        if fill_type == FillTypeCore.ShadeShape:
            return GradientStyle.FromCenter
        # Linear gradient.
        if (fill_type == FillTypeCore.Shade
                or fill_type == FillTypeCore.ShadeTitle
                or fill_type == FillTypeCore.ShadeUnscale
                or fill_type == FillTypeCore.ShadeScale):
            return self.get_linear_gradient_style(self.angle)
        return GradientStyle.None_

    @property
    def gradient_variant(self) -> GradientVariant:
        style = self.gradient_style
        if (style == GradientStyle.Horizontal
                or style == GradientStyle.Vertical
                or style == GradientStyle.DiagonalUp
                or style == GradientStyle.DiagonalDown):
            return self.get_linear_gradient_variant(style)
        if style == GradientStyle.FromCorner:
            return self.get_from_corner_gradient_variant()
        if style == GradientStyle.FromCenter:
            return self.get_from_center_gradient_variant()
        return GradientVariant.None_

    @property
    def image_bytes(self) -> list[int]:
        return self.fetch_attr(shapeattr.FillImageBytes)

    @property
    def lock_aspect_ratio(self) -> bool:
        return FillDimensionType(self.fetch_attr(shapeattr.FillDimensionType)) != FillDimensionType.Default

    @lock_aspect_ratio.setter
    def lock_aspect_ratio(self, value: bool) -> None:
        self.set_attr(
            shapeattr.FillDimensionType,
            FillDimensionType.FixedAspect if value else FillDimensionType.Default)

    @property
    def on(self) -> bool:
        return bool(self.fetch_attr(shapeattr.Filled))

    @on.setter
    def on(self, value: bool) -> None:
        self.set_attr(shapeattr.Filled, value)

    @property
    def opacity(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillOpacity)))

    @opacity.setter
    def opacity(self, value: float) -> None:
        self.set_opacity_attr_core(value, shapeattr.FillOpacity)

    @property
    def opacity_2(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.FillBackOpacity)))

    @opacity_2.setter
    def opacity_2(self, value: float) -> None:
        self.set_opacity_attr_core(value, shapeattr.FillBackOpacity)

    @property
    def parent(self) -> IFillable:
        return self.__parent

    @parent.setter
    def parent(self, value: IFillable) -> None:
        self.__parent = value

    def remove_attr(self, key: int) -> None:
        self.shape.remove_shape_attr_internal(key)

    @property
    def rotate_with_shape(self) -> bool:
        return bool(self.fetch_attr(shapeattr.FillUseShapeAnchor))

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        self.set_attr(shapeattr.FillUseShapeAnchor, value)

    def set_attr(self, key: int, value: object) -> None:
        self.shape.set_shape_attr_internal(key, value)

    @staticmethod
    def set_focus_positions(shapePr: ShapePr, style: GradientStyle, variant: GradientVariant) -> None:
        focus_positions = VmlFill.get_focus_positions(style, variant)
        shapePr.set_attr_if_not_default(
            shapeattr.FillToLeft, convertutilcore.double_to_fixed(focus_positions[0]))
        shapePr.set_attr_if_not_default(
            shapeattr.FillToTop, convertutilcore.double_to_fixed(focus_positions[1]))
        shapePr.set_attr_if_not_default(
            shapeattr.FillToRight, convertutilcore.double_to_fixed(focus_positions[2]))
        shapePr.set_attr_if_not_default(
            shapeattr.FillToBottom, convertutilcore.double_to_fixed(focus_positions[3]))

    def set_image_bytes(self, imageBytes: list[int]) -> None:
        if isinstance(imageBytes, (bytes, bytearray, memoryview)):
            imageBytes = list(imageBytes)
        self.fill_type = FillTypeCore.Picture

        self.set_attr(shapeattr.FillImageBytes, imageBytes)
        self.set_attr(shapeattr.Filled, True)

        # WORDSNET-16357 Remove possible existing texture.
        self.remove_attr(shapeattr.FillPresetTexture)

    def set_opacity_attr_core(self, value: float, key: int) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.set_attr(key, convertutilcore.double_to_fixed(value))

    @property
    def shape(self) -> ShapeBase:
        return self.__parent if isinstance(self.__parent, ShapeBase) else None