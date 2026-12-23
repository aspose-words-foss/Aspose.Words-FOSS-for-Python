from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common import formatterpal
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class CssNamespacePrefixResolver:
    def __init__(self) -> None:
        self.__namespace_to_prefix_map: dict[str, str] = {}
        self.__used_prefixes: HashSetGeneric[str] = HashSetGeneric()

    def get_prefix(self, namespaceName: str, suggestedPrefix: str) -> str:
        # Note that the namespace name can be empty.

        if namespaceName in self.__namespace_to_prefix_map:
            return self.__namespace_to_prefix_map[namespaceName]

        if not stringutil.has_chars(suggestedPrefix):
            suggestedPrefix = "ns"

        unique_prefix = suggestedPrefix
        counter = 1
        while self.__used_prefixes.contains(unique_prefix):
            unique_prefix = suggestedPrefix + formatterpal.int_to_str(counter)
            counter += 1

        self.__namespace_to_prefix_map[namespaceName] = unique_prefix
        self.__used_prefixes.add(unique_prefix)

        return unique_prefix

    def is_registered(self, namespaceName: str, prefix: str) -> bool:
        if namespaceName not in self.__namespace_to_prefix_map:
            return False
        used_prefix = self.__namespace_to_prefix_map[namespaceName]
        return used_prefix == prefix

    def redefine_prefix(self, oldNamespaceName: str, newNamespaceName: str) -> str:
        prefix = self.__namespace_to_prefix_map[oldNamespaceName]
        del self.__namespace_to_prefix_map[oldNamespaceName]
        self.__namespace_to_prefix_map[newNamespaceName] = prefix
        return prefix