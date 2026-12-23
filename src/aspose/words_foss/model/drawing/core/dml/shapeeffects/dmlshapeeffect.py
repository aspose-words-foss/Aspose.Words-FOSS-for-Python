from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')


class DmlShapeEffect(ABC):
    def __init__(self) -> None:
        self.__is_text_effect: bool = False
        self.__color: "DmlColor | None" = None

    @abstractmethod
    def clone(self) -> "DmlShapeEffect":
        raise NotImplementedError

    @property
    def color(self) -> "DmlColor":
        return self.__color

    @color.setter
    def color(self, value: "DmlColor") -> None:
        self.__color = value

    @staticmethod
    def create_effect(type: DmlShapeEffectType) -> "DmlShapeEffect":
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapefilloverlayeffect import DmlShapeFillOverlayEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeinnershadoweffect import DmlShapeInnerShadowEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapepresetshadoweffect import DmlShapePresetShadowEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapesoftedgeeffect import DmlShapeSoftEdgeEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeblureffect import DmlShapeBlurEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapegloweffect import DmlShapeGlowEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeoutershadoweffect import DmlShapeOuterShadowEffect
        from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapereflectioneffect import DmlShapeReflectionEffect

        if type == DmlShapeEffectType.FillOverlay:
            effect = DmlShapeFillOverlayEffect()
        elif type == DmlShapeEffectType.InnerShadow:
            effect = DmlShapeInnerShadowEffect()
        elif type == DmlShapeEffectType.PresetShadow:
            effect = DmlShapePresetShadowEffect()
        elif type == DmlShapeEffectType.SoftEdges:
            effect = DmlShapeSoftEdgeEffect()
        elif type == DmlShapeEffectType.Blur:
            effect = DmlShapeBlurEffect()
        elif type == DmlShapeEffectType.Glow:
            effect = DmlShapeGlowEffect()
        elif type == DmlShapeEffectType.OuterShadow:
            effect = DmlShapeOuterShadowEffect()
        elif type == DmlShapeEffectType.Reflection:
            effect = DmlShapeReflectionEffect()
        else:
            raise ArgumentOutOfRangeException()

        return effect

    @property
    @abstractmethod
    def effect_type(self) -> DmlShapeEffectType:
        raise NotImplementedError

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj
        return value.effect_type == self.effect_type

    def get_hash_code(self) -> int:
        return int(self.effect_type)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return False

    @property
    def is_shadow_effect(self) -> bool:
        return False

    @property
    def is_text_effect(self) -> bool:
        return self.__is_text_effect

    @is_text_effect.setter
    def is_text_effect(self, value: bool) -> None:
        self.__is_text_effect = value

    @property
    def shadow_type(self) -> ShadowType:
        return ShadowType.ShadowMixed

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        # No default setter.
        pass

    def try_set_shadow_type(self, shadowType: ShadowType) -> bool:
        return False