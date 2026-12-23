from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalpha import DmlAlpha
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor import DmlPercentageRgbColor
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow import DmlPresetShadow
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlPercentageRgbColor = _lazy_import(globals(), 'DmlPercentageRgbColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor', 'DmlPercentageRgbColor')
    DmlPresetShadow = _lazy_import(globals(), 'DmlPresetShadow', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow', 'DmlPresetShadow')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')


class DmlShapePresetShadowEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color: DmlColor = DmlPercentageRgbColor()
        self.__distance: float = 0.0
        self.__preset_shadow: DmlPresetShadow = DmlPresetShadow(0)
        self.__direction: DmlAngle = DmlAngle()
        self.__color.alpha = DmlAlpha()
        self.__color.alpha.value = 0.5

    def clone(self) -> DmlShapeEffect:
        lhs = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        # The DmlAngle field is skipped since the class is immutable.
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
        return DmlShapeEffectType.PresetShadow

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        same_color = value.color is self.color or (
            value.color is not None
            and self.color is not None
            and value.color == self.color
        )
        same_direction = value.direction is self.direction or (
            value.direction is not None
            and self.direction is not None
            and value.direction == self.direction
        )

        return (
            value.preset_shadow == self.preset_shadow
            and mathutil.are_equal(value.distance, self.distance)
            and same_color
            and same_direction
        )

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        if self.color is not None:
            hash_value ^= self.color.get_hash_code()
        hash_value ^= hash(self.direction.value)
        hash_value ^= hash(self.distance)
        hash_value ^= hash(self.preset_shadow)
        return hash_value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_shadow_effect(self) -> bool:
        return True

    @property
    def preset_shadow(self) -> DmlPresetShadow:
        return self.__preset_shadow

    @preset_shadow.setter
    def preset_shadow(self, value: DmlPresetShadow) -> None:
        self.__preset_shadow = value

    @property
    def shadow_type(self) -> ShadowType:
        mapping = {
            DmlPresetShadow.TopLeftDropShadow: ShadowType.Shadow1,
            DmlPresetShadow.TopLeftLargeDropShadow: ShadowType.Shadow10,
            DmlPresetShadow.BackLeftLongPerspectiveShadow: ShadowType.Shadow11,
            DmlPresetShadow.BackRightLongPerspectiveShadow: ShadowType.Shadow12,
            DmlPresetShadow.TopLeftDoubleDropShadow: ShadowType.Shadow13,
            DmlPresetShadow.BottomRightSmallDropShadow: ShadowType.Shadow14,
            DmlPresetShadow.FrontLeftLongPerspectiveShadow: ShadowType.Shadow15,
            DmlPresetShadow.FrontRightLongPerspectiveShadow: ShadowType.Shadow16,
            DmlPresetShadow.OuterBoxShadow3D: ShadowType.Shadow17,
            DmlPresetShadow.InnerBoxShadow3D: ShadowType.Shadow18,
            DmlPresetShadow.BackCenterPerspectiveShadow: ShadowType.Shadow19,
            DmlPresetShadow.TopRightDropShadow: ShadowType.Shadow2,
            DmlPresetShadow.FrontBottomShadow: ShadowType.Shadow20,
            DmlPresetShadow.BackLeftPerspectiveShadow: ShadowType.Shadow3,
            DmlPresetShadow.BackRightPerspectiveShadow: ShadowType.Shadow4,
            DmlPresetShadow.BottomLeftDropShadow: ShadowType.Shadow5,
            DmlPresetShadow.BottomRightDropShadow: ShadowType.Shadow6,
            DmlPresetShadow.FrontLeftPerspectiveShadow: ShadowType.Shadow7,
            DmlPresetShadow.FrontRightPerspectiveShadow: ShadowType.Shadow8,
            DmlPresetShadow.TopLeftSmallDropShadow: ShadowType.Shadow9,
        }
        return mapping.get(self.__preset_shadow, ShadowType.ShadowMixed)

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        self.try_set_shadow_type(value)

    def try_set_shadow_type(self, shadowType: ShadowType) -> bool:
        if shadowType == ShadowType.Shadow1:
            self.preset_shadow = DmlPresetShadow.TopLeftDropShadow
            self.direction = DmlAngle(13500000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow2:
            self.preset_shadow = DmlPresetShadow.TopRightDropShadow
            self.direction = DmlAngle(18900000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow3:
            self.preset_shadow = DmlPresetShadow.BackLeftPerspectiveShadow
        elif shadowType == ShadowType.Shadow4:
            self.preset_shadow = DmlPresetShadow.BackRightPerspectiveShadow
        elif shadowType == ShadowType.Shadow5:
            self.preset_shadow = DmlPresetShadow.BottomLeftDropShadow
            self.direction = DmlAngle(8100000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow6:
            self.preset_shadow = DmlPresetShadow.BottomRightDropShadow
            self.direction = DmlAngle(2700000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow7:
            self.preset_shadow = DmlPresetShadow.FrontLeftPerspectiveShadow
        elif shadowType == ShadowType.Shadow8:
            self.preset_shadow = DmlPresetShadow.FrontRightPerspectiveShadow
        elif shadowType == ShadowType.Shadow9:
            self.preset_shadow = DmlPresetShadow.TopLeftSmallDropShadow
            self.direction = DmlAngle(13500000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow10:
            self.preset_shadow = DmlPresetShadow.TopLeftLargeDropShadow
            self.direction = DmlAngle(13500000)
            self.distance = 107763.0
        elif shadowType == ShadowType.Shadow11:
            self.preset_shadow = DmlPresetShadow.BackLeftLongPerspectiveShadow
        elif shadowType == ShadowType.Shadow12:
            self.preset_shadow = DmlPresetShadow.BackRightLongPerspectiveShadow
        elif shadowType == ShadowType.Shadow13:
            self.preset_shadow = DmlPresetShadow.TopLeftDoubleDropShadow
            self.direction = DmlAngle(13500000)
            self.distance = 53882.0
        elif shadowType == ShadowType.Shadow14:
            self.preset_shadow = DmlPresetShadow.BottomRightSmallDropShadow
            self.direction = DmlAngle(2700000)
            self.distance = 35921.0
        elif shadowType == ShadowType.Shadow15:
            self.preset_shadow = DmlPresetShadow.FrontLeftLongPerspectiveShadow
        elif shadowType == ShadowType.Shadow16:
            self.preset_shadow = DmlPresetShadow.FrontRightLongPerspectiveShadow
        elif shadowType == ShadowType.Shadow17:
            self.preset_shadow = DmlPresetShadow.OuterBoxShadow3D
            self.direction = DmlAngle(2700000)
            self.distance = 17961.0
        elif shadowType == ShadowType.Shadow18:
            self.preset_shadow = DmlPresetShadow.InnerBoxShadow3D
            self.direction = DmlAngle(13500000)
            self.distance = 17961.0
        elif shadowType == ShadowType.Shadow19:
            self.preset_shadow = DmlPresetShadow.BackCenterPerspectiveShadow
        elif shadowType == ShadowType.Shadow20:
            self.preset_shadow = DmlPresetShadow.FrontBottomShadow
        else:
            return False

        return True