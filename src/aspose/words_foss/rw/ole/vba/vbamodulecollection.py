from __future__ import annotations
from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.words_foss.rw.ole.vba.vbamodule import VbaModule
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class VbaModuleCollection:
    def __init__(self, project: 'VbaProject') -> None:
        self.__modules: list[VbaModule] = []
        self.__modules_by_name: SortedStringListGeneric[VbaModule] = SortedStringListGeneric()
        self.__project: 'VbaProject' = project

    def add(self, vbaModule: VbaModule) -> None:
        self.add_internal(vbaModule)
        self.__project.mark_modified()

    def add_internal(self, vbaModule: VbaModule) -> None:
        if not stringutil.has_chars(vbaModule.name):
            raise ArgumentException("A module name must be specified before adding to the VBA Project.")

        if self.__modules_by_name.contains_key(vbaModule.name):
            raise ArgumentException("Cannot add a VbaModule because a module with the same name already exists.")

        vbaModule.project = self.__project
        self.__modules.append(vbaModule)
        self.__modules_by_name.add(vbaModule.name, vbaModule)

    def clear(self) -> None:
        self.__modules_by_name = SortedStringListGeneric()
        self.__modules.clear()

    def clone(self, project: 'VbaProject') -> 'VbaModuleCollection':
        lhs = VbaModuleCollection(project)
        for module in self.__modules:
            lhs.add_internal(module.clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__modules)

    def get_enumerator(self) -> Iterator[VbaModule]:
        return iter(self.__modules)

    def __iter__(self) -> Iterator[VbaModule]:
        return iter(self.get_enumerator())

    def remove(self, module: VbaModule) -> None:
        if module is None:
            raise ArgumentNullException("module")

        if module in self.__modules:
            self.__modules_by_name.remove(module.name)
            self.__modules.remove(module)

            self.__project.mark_modified()
        else:
            raise ArgumentOutOfRangeException("module")

    def __getitem__(self, index: int | str) -> VbaModule:
        if isinstance(index, str):
            return dictionaryextension.get_value_or_null(self.__modules_by_name, index)
        if not 0 <= index < len(self.__modules):
            raise ArgumentOutOfRangeException(
                "index",
                "Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__modules[index]


from inspect import getattr_static as _static

VbaModuleCollection.add = _api.keywords(_static(VbaModuleCollection, 'add'), False, [['vbaModule']])
VbaModuleCollection.get_by_name = _api.indexer(None)
