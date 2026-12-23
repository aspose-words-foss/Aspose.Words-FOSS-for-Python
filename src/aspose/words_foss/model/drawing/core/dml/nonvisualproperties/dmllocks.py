from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class DmlLocks(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__locks: IntToObjDictionary[object] = IntToObjDictionary()

    def add_lock(self, key: DmlLock, value: bool) -> None:
        self.__locks[int(key)] = value

    def clone(self) -> DmlLocks:
        lhs = copy.copy(self)
        if self.__locks is not None:
            lhs.__locks = IntToObjDictionary()
            enumerator = self.__locks.get_enumerator()
            while enumerator.move_next():
                lhs.__locks.add(enumerator.current_key, enumerator.current_value)
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def count(self) -> int:
        return self.__locks.count

    def get_lock(self, key: DmlLock) -> object:
        return self.__locks[int(key)]