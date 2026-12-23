from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode import DmlEffectBlendMode
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
else:
    DmlEffectBlendMode = _lazy_import(globals(), 'DmlEffectBlendMode', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode', 'DmlEffectBlendMode')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


class DmlFillOverlayEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__fill: DmlFill | None = None
        self.__blend: DmlEffectBlendMode = DmlEffectBlendMode(0)

    @property
    def blend(self) -> DmlEffectBlendMode:
        return self.__blend

    @blend.setter
    def blend(self, value: DmlEffectBlendMode) -> None:
        self.__blend = value

    def clone(self) -> DmlEffect:
        lhs: DmlFillOverlayEffect = copy.copy(self)
        if self.__fill is not None:
            lhs.__fill = self.__fill.clone()
        return lhs

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlFillOverlayEffect = obj

        value_fill = value.fill
        fill = self.fill
        fills_equal = value_fill is fill or (
            value_fill is not None and fill is not None and value_fill == fill
        )
        return fills_equal and value.blend == self.blend

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill(self) -> DmlFill:
        return self.__fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill = value

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        hash_value ^= self.fill.get_hash_code()
        hash_value ^= int(self.blend)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.FillOverlay