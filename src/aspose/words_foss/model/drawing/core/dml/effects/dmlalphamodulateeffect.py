from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import listutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    listutil = _lazy_import(globals(), 'listutil', 'aspose.foundation.base', 'listutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


class DmlAlphaModulateEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__effects_container: list[DmlEffect] = []

    @property
    def effects_container(self) -> list[DmlEffect]:
        return self.__effects_container

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj
        return listutil.check_are_equals(value.effects_container, self.effects_container)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_ = super().get_hash_code()
        for effect in self.effects_container:
            hash_ ^= effect.get_hash_code()
        return hash_

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.AlphaModulate