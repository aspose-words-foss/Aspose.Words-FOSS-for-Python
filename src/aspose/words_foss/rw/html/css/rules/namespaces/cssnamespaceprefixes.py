from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace import CssNamespace
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    CssNamespace = _lazy_import(globals(), 'CssNamespace', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespace', 'CssNamespace')


class CssNamespacePrefixes:
    def __init__(self) -> None:
        self.__prefix_to_namespace_map: dict[str, CssNamespace] = {}

    @property
    def default_namespace_for_elements(self) -> CssNamespace:
        if "" in self.__prefix_to_namespace_map:
            return self.__prefix_to_namespace_map[""]
        return CssNamespace.Any

    def get_namespace(self, prefix: str) -> CssNamespace:
        return dictionaryextension.get_value_or_null(self.__prefix_to_namespace_map, prefix)

    def set_namespace(self, prefix: str, ns: CssNamespace) -> None:
        self.__prefix_to_namespace_map[prefix] = ns