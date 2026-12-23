from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalpha import DmlAlpha
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.dmlpresetcolor import DmlPresetColor
from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')


def _object_equals(left: object, right: object) -> bool:
    if left is None or right is None:
        return left is right
    return left == right


class DmlShapeOuterShadowEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color: DmlColor = DmlPresetColor("black")
        self.__blur_radius: float = 0.0
        self.__direction: DmlAngle = DmlAngle(0)
        self.__distance: float = 0.0
        self.__alignment: DmlRectangleAlignment = DmlRectangleAlignment.Bottom
        self.__kx: DmlAngle = DmlAngle(0)
        self.__ky: DmlAngle = DmlAngle(0)
        self.__sx: float = 1.0
        self.__sy: float = 1.0
        self.__rotate_with_shape: bool = True
        self.__color.alpha = DmlAlpha()
        self.__color.alpha.value = 0.4

    @property
    def alignment(self) -> DmlRectangleAlignment:
        return self.__alignment

    @alignment.setter
    def alignment(self, value: DmlRectangleAlignment) -> None:
        self.__alignment = value

    @property
    def blur_radius(self) -> float:
        return self.__blur_radius

    @blur_radius.setter
    def blur_radius(self, value: float) -> None:
        self.__blur_radius = value

    def clone(self) -> DmlShapeEffect:
        lhs = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        # The DmlAngle fields are skipped since the class is immutable.
        return lhs

    @property
    def color(self) -> DmlColor:
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @property
    def direction(self) -> DmlAngle:
        return self.__direction

    @direction.setter
    def direction(self, value: DmlAngle) -> None:
        self.__direction = value

    @property
    def distance(self) -> float:
        return self.__distance

    @distance.setter
    def distance(self, value: float) -> None:
        self.__distance = value

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.OuterShadow

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return (value.rotate_with_shape == self.rotate_with_shape
                and value.alignment == self.alignment
                and mathutil.are_equal(value.blur_radius, self.blur_radius)
                and mathutil.are_equal(value.distance, self.distance)
                and mathutil.are_equal(value.horizontal_scale, self.horizontal_scale)
                and mathutil.are_equal(value.vertical_scale, self.vertical_scale)
                and _object_equals(value.color, self.color)
                and _object_equals(value.direction, self.direction)
                and _object_equals(value.horizontal_skew, self.horizontal_skew)
                and _object_equals(value.vertical_skew, self.vertical_skew))

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        if self.color is not None:
            hash_code ^= self.color.get_hash_code()
        hash_code ^= hash(self.blur_radius)
        hash_code ^= hash(self.direction.value)
        hash_code ^= hash(self.distance)
        hash_code ^= hash(self.alignment)
        hash_code ^= hash(self.horizontal_skew.value)
        hash_code ^= hash(self.vertical_skew.value)
        hash_code ^= hash(self.horizontal_scale)
        hash_code ^= hash(self.vertical_scale)
        hash_code ^= hash(self.rotate_with_shape)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def horizontal_scale(self) -> float:
        return self.__sx

    @horizontal_scale.setter
    def horizontal_scale(self, value: float) -> None:
        self.__sx = value

    @property
    def horizontal_skew(self) -> DmlAngle:
        return self.__kx

    @horizontal_skew.setter
    def horizontal_skew(self, value: DmlAngle) -> None:
        self.__kx = value

    @property
    def is_empty(self) -> bool:
        return mathutil.is_zero([
            self.__blur_radius,
            self.__direction.value_in_degrees,
            self.__distance,
            self.__kx.value_in_degrees,
            self.__ky.value_in_degrees,
            self.__sx,
            self.__sy,
        ])

    @property
    def is_shadow_effect(self) -> bool:
        return True

    @property
    def is_zero_size(self) -> bool:
        # If vertical or horizontal scale is zero we get zero width.
        # To avoid problems with this consider shadow with zero scale as empty.
        return mathutil.is_zero(self.__sx) and mathutil.is_zero(self.__sy)

    @property
    def rotate_with_shape(self) -> bool:
        return self.__rotate_with_shape

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        self.__rotate_with_shape = value

    @property
    def shadow_type(self) -> ShadowType:
        shape = (self.blur_radius, self.distance, self.direction.value,
                 self.vertical_scale, self.horizontal_scale, self.alignment)

        if shape == (50800, 38100, 2700000, 1.0, 1.0, DmlRectangleAlignment.TopLeft):
            return ShadowType.Shadow21

        if shape == (50800, 38100, 5400000, 1.0, 1.0, DmlRectangleAlignment.Top):
            return ShadowType.Shadow22

        if shape == (50800, 38100, 8100000, 1.0, 1.0, DmlRectangleAlignment.TopRight):
            return ShadowType.Shadow23

        if shape == (50800, 38100, 0, 1.0, 1.0, DmlRectangleAlignment.Left):
            return ShadowType.Shadow24

        if shape == (63500, 0, 0, 1.02, 1.02, DmlRectangleAlignment.Center):
            return ShadowType.Shadow25

        if shape == (50800, 38100, 10800000, 1.0, 1.0, DmlRectangleAlignment.Right):
            return ShadowType.Shadow26

        if shape == (50800, 38100, 18900000, 1.0, 1.0, DmlRectangleAlignment.BottomLeft):
            return ShadowType.Shadow27

        if shape == (50800, 38100, 16200000, 1.0, 1.0, DmlRectangleAlignment.Bottom):
            return ShadowType.Shadow28

        if shape == (50800, 38100, 13500000, 1.0, 1.0, DmlRectangleAlignment.BottomRight):
            return ShadowType.Shadow29

        if shape == (76200, 0, 13500000, 0.23, 1.0, DmlRectangleAlignment.BottomRight):
            return ShadowType.Shadow39

        if shape == (76200, 0, 18900000, 0.23, 1.0, DmlRectangleAlignment.BottomLeft):
            return ShadowType.Shadow40

        if shape == (152400, 317500, 5400000, -0.19, 0.9, DmlRectangleAlignment.Bottom):
            return ShadowType.Shadow41

        if shape == (76200, 12700, 8100000, -0.23, 1.0, DmlRectangleAlignment.BottomRight):
            return ShadowType.Shadow42

        if shape == (76200, 12700, 2700000, -0.23, 1.0, DmlRectangleAlignment.BottomLeft):
            return ShadowType.Shadow43

        return ShadowType.ShadowMixed

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        self.try_set_shadow_type(value)

    def try_set_shadow_type(self, shadowType: ShadowType) -> bool:
        if shadowType == ShadowType.Shadow21:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(2700000)
            self.alignment = DmlRectangleAlignment.TopLeft
        elif shadowType == ShadowType.Shadow22:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(5400000)
            self.alignment = DmlRectangleAlignment.Top
        elif shadowType == ShadowType.Shadow23:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(8100000)
            self.alignment = DmlRectangleAlignment.TopRight
        elif shadowType == ShadowType.Shadow24:
            self.blur_radius = 50800
            self.distance = 38100
            self.alignment = DmlRectangleAlignment.Left
        elif shadowType == ShadowType.Shadow25:
            self.blur_radius = 63500
            self.horizontal_scale = 1.02
            self.vertical_scale = 1.02
            self.alignment = DmlRectangleAlignment.Center
        elif shadowType == ShadowType.Shadow26:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(10800000)
            self.alignment = DmlRectangleAlignment.Right
        elif shadowType == ShadowType.Shadow27:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(18900000)
            self.alignment = DmlRectangleAlignment.BottomLeft
        elif shadowType == ShadowType.Shadow28:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(16200000)
        elif shadowType == ShadowType.Shadow29:
            self.blur_radius = 50800
            self.distance = 38100
            self.direction = DmlAngle(13500000)
            self.alignment = DmlRectangleAlignment.BottomRight
        elif shadowType == ShadowType.Shadow39:
            self.blur_radius = 76200
            self.direction = DmlAngle(13500000)
            self.vertical_scale = 0.23
            self.horizontal_skew = DmlAngle(1200000)
            self.alignment = DmlRectangleAlignment.BottomRight
            self.color.alpha.value = 0.2
        elif shadowType == ShadowType.Shadow40:
            self.blur_radius = 76200
            self.direction = DmlAngle(18900000)
            self.vertical_scale = 0.23
            self.horizontal_skew = DmlAngle(-1200000)
            self.alignment = DmlRectangleAlignment.BottomLeft
            self.color.alpha.value = 0.2
        elif shadowType == ShadowType.Shadow41:
            self.blur_radius = 152400
            self.distance = 317500
            self.direction = DmlAngle(5400000)
            self.vertical_scale = -0.19
            self.horizontal_scale = 0.9
            self.color.alpha.value = 0.15
        elif shadowType == ShadowType.Shadow42:
            self.blur_radius = 76200
            self.distance = 12700
            self.direction = DmlAngle(8100000)
            self.vertical_scale = -0.23
            self.horizontal_skew = DmlAngle(800400)
            self.alignment = DmlRectangleAlignment.BottomRight
            self.color.alpha.value = 0.2
        elif shadowType == ShadowType.Shadow43:
            self.blur_radius = 76200
            self.distance = 12700
            self.direction = DmlAngle(2700000)
            self.vertical_scale = -0.23
            self.horizontal_skew = DmlAngle(-800400)
            self.alignment = DmlRectangleAlignment.BottomLeft
            self.color.alpha.value = 0.2
        else:
            return False

        return True

    @property
    def vertical_scale(self) -> float:
        return self.__sy

    @vertical_scale.setter
    def vertical_scale(self, value: float) -> None:
        self.__sy = value

    @property
    def vertical_skew(self) -> DmlAngle:
        return self.__ky

    @vertical_skew.setter
    def vertical_skew(self, value: DmlAngle) -> None:
        self.__ky = value