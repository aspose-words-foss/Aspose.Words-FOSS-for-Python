from __future__ import annotations

import copy
from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype import EffectDagType
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    EffectDagType = _lazy_import(globals(), 'EffectDagType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype', 'EffectDagType')


class DmlShapeEffectsCollection:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, isTheme: bool, isEffectDag: bool, /) -> None: ...

    def __init__(self, isTheme: bool = ..., isEffectDag: bool = ..., /) -> None:
        if isTheme is ...:
            isTheme = False
        if isEffectDag is ...:
            isEffectDag = False
        self.__effects = IntToObjDictionary()
        self.__is_theme = isTheme
        self.__is_effect_dag = isEffectDag
        self.__dag_name = None
        self.__dag_type = EffectDagType(0)

    def add_effect(self, effect: DmlShapeEffect) -> None:
        if effect is not None:
            self.__effects[int(effect.effect_type)] = effect

    def clone(self) -> DmlShapeEffectsCollection:
        lhs = copy.copy(self)
        lhs.__effects = IntToObjDictionary()
        for src_effect in self.__effects.values:
            lhs.add_effect(src_effect.clone())
        return lhs

    @property
    def count(self) -> int:
        return self.__effects.count

    @property
    def dag_name(self) -> str:
        return self.__dag_name

    @dag_name.setter
    def dag_name(self, value: str) -> None:
        self.__dag_name = value

    @property
    def dag_type(self) -> EffectDagType:
        return self.__dag_type

    @dag_type.setter
    def dag_type(self, value: EffectDagType) -> None:
        self.__dag_type = value

    def get_enumerator(self) -> Iterator[DmlShapeEffect]:
        return DmlShapeEffectsCollection.EffectsEnumerator(self)

    def __iter__(self) -> Iterator[DmlShapeEffect]:
        return iter(self.get_enumerator())

    @property
    def is_effect_dag(self) -> bool:
        return self.__is_effect_dag

    @property
    def is_theme(self) -> bool:
        return self.__is_theme

    @is_theme.setter
    def is_theme(self, value: bool) -> None:
        self.__is_theme = value

    def remove_effect(self, type: DmlShapeEffectType) -> None:
        self.__effects.remove(int(type))

    def __getitem__(self, effectType: DmlShapeEffectType) -> DmlShapeEffect:
        return self.__effects[int(effectType)]

    class EffectsEnumerator:
        def __init__(self, collection: DmlShapeEffectsCollection) -> None:
            self.__enumerator = collection._DmlShapeEffectsCollection__effects.get_enumerator()

        @property
        def current(self) -> object | DmlShapeEffect:
            return self.__enumerator.current_value

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            return self.__enumerator.move_next()

        def reset(self) -> None:
            self.__enumerator.reset()

        def __iter__(self) -> DmlShapeEffectsCollection.EffectsEnumerator:
            return self

        def __next__(self) -> DmlShapeEffect:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()
