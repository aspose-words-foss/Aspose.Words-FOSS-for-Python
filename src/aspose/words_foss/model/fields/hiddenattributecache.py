from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.model.text.inline import Inline
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class HiddenAttributeCache:
    def __init__(self) -> None:
        self.__cache: IntToIntDictionary = IntToIntDictionary()

    def get_hidden_attribute(self, node: Inline) -> bool:
        hash_code = hash(node)

        if self.__cache.contains_key(hash_code):
            return self.__cache[hash_code] != 0

        is_hidden = node.is_hidden_or_deleted
        self.__cache.add(hash_code, int(is_hidden))

        return is_hidden

    def invalidate(self) -> None:
        self.__cache.clear()