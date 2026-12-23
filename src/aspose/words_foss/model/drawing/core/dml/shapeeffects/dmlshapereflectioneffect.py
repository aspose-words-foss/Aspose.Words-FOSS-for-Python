from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


class DmlShapeReflectionEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__blur_radius: float = 0.0
        self.__direction: DmlAngle = DmlAngle()
        self.__distance: float = 0.0
        self.__alignment: DmlRectangleAlignment = DmlRectangleAlignment.Bottom
        self.__kx: DmlAngle = DmlAngle()
        self.__ky: DmlAngle = DmlAngle()
        self.__sx: float = 1.0
        self.__sy: float = 1.0
        self.__rotate_with_shape: bool = True
        self.__end_alpha: float = 0.0
        self.__start_alpha: float = 1.0
        self.__end_position: float = 1.0
        self.__start_position: float = 0.0
        self.__fade_direction: DmlAngle = DmlAngle(5400000.0)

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
        # The DmlAngle fields are not cloned since the class is immutable.
        return copy.copy(self)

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
        return DmlShapeEffectType.Reflection

    @property
    def end_alpha(self) -> float:
        return self.__end_alpha

    @end_alpha.setter
    def end_alpha(self, value: float) -> None:
        self.__end_alpha = value

    @property
    def end_position(self) -> float:
        return self.__end_position

    @end_position.setter
    def end_position(self, value: float) -> None:
        self.__end_position = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return (value.rotate_with_shape == self.rotate_with_shape and
                value.alignment == self.alignment and
                mathutil.are_equal(value.blur_radius, self.blur_radius) and
                mathutil.are_equal(value.distance, self.distance) and
                mathutil.are_equal(value.horizontal_scale, self.horizontal_scale) and
                mathutil.are_equal(value.vertical_scale, self.vertical_scale) and
                mathutil.are_equal(value.end_alpha, self.end_alpha) and
                mathutil.are_equal(value.start_alpha, self.start_alpha) and
                mathutil.are_equal(value.end_position, self.end_position) and
                mathutil.are_equal(value.start_position, self.start_position) and
                value.direction == self.direction and
                value.fade_direction == self.fade_direction and
                value.horizontal_skew == self.horizontal_skew and
                value.vertical_skew == self.vertical_skew)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fade_direction(self) -> DmlAngle:
        return self.__fade_direction

    @fade_direction.setter
    def fade_direction(self, value: DmlAngle) -> None:
        self.__fade_direction = value

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        hash_value ^= hash(self.blur_radius)
        hash_value ^= hash(self.direction.value)
        hash_value ^= hash(self.distance)
        hash_value ^= hash(self.horizontal_skew.value)
        hash_value ^= hash(self.vertical_skew.value)
        hash_value ^= hash(self.horizontal_scale)
        hash_value ^= hash(self.vertical_scale)
        hash_value ^= hash(self.end_alpha)
        hash_value ^= hash(self.start_alpha)
        hash_value ^= hash(self.end_position)
        hash_value ^= hash(self.start_position)
        hash_value ^= hash(self.fade_direction.value)
        return hash_value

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
            self.__end_alpha,
            self.__start_alpha,
            self.__end_position,
            self.__start_position,
            self.__fade_direction.value_in_degrees,
        ])

    @property
    def rotate_with_shape(self) -> bool:
        return self.__rotate_with_shape

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        self.__rotate_with_shape = value

    @property
    def start_alpha(self) -> float:
        return self.__start_alpha

    @start_alpha.setter
    def start_alpha(self, value: float) -> None:
        self.__start_alpha = value

    @property
    def start_position(self) -> float:
        return self.__start_position

    @start_position.setter
    def start_position(self, value: float) -> None:
        self.__start_position = value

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