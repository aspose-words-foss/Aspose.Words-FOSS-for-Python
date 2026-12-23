from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode import DmlEffectBlendMode
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.effects.dmlfilloverlayeffect import DmlFillOverlayEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
else:
    DmlFillOverlayEffect = _lazy_import(globals(), 'DmlFillOverlayEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlfilloverlayeffect', 'DmlFillOverlayEffect')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


class DmlShapeFillOverlayEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__fill_overlay: DmlFillOverlayEffect = DmlFillOverlayEffect()

    @property
    def blend(self) -> DmlEffectBlendMode:
        return self.__fill_overlay.blend

    @blend.setter
    def blend(self, value: DmlEffectBlendMode) -> None:
        self.__fill_overlay.blend = value

    def clone(self) -> DmlShapeEffect:
        lhs: DmlShapeFillOverlayEffect = copy.copy(self)
        lhs.__fill_overlay = self.__fill_overlay.clone()
        return lhs

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.FillOverlay

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlShapeFillOverlayEffect = obj
        return value.fill_overlay == self.fill_overlay

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill(self) -> DmlFill:
        return self.__fill_overlay.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill_overlay.fill = value

    @property
    def fill_overlay(self) -> DmlFillOverlayEffect:
        return self.__fill_overlay

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        hash_value ^= self.fill_overlay.get_hash_code()
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()