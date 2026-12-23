from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension


class DmlExtensionListSource(IDmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__ext_lst: "StringToObjDictionary[DmlExtension]" = None

    @overload
    def clone_extensions(self) -> "StringToObjDictionary[DmlExtension]": ...
    @overload
    def clone_extensions(src: "StringToObjDictionary[DmlExtension]", /) -> "StringToObjDictionary[DmlExtension]": ...
    def clone_extensions(self, src: "StringToObjDictionary[DmlExtension]" = ..., /) -> "StringToObjDictionary[DmlExtension]":
        if src is not ...:
            return DmlExtensionListSource.clone_extensions(src)
        if isinstance(self, DmlExtensionListSource):
            return DmlExtensionListSource.clone_extensions(self.__ext_lst)
        if self is None:
            return None
        src_lst = self
        lhs_ext_lst = StringToObjDictionary()
        for ext in src_lst.values:
            lhs_ext_lst[ext.uri] = ext.clone()
        return lhs_ext_lst

    @property
    def extensions(self) -> "StringToObjDictionary[DmlExtension]":
        return self.__ext_lst

    @extensions.setter
    def extensions(self, value: "StringToObjDictionary[DmlExtension]") -> None:
        self.__ext_lst = value

    @property
    def has_extensions(self) -> bool:
        return self.__ext_lst is not None