from __future__ import annotations
from aspose.foundation.fonts.characterreplacerbase import CharacterReplacerBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class TableCharacterReplacer(CharacterReplacerBase):
    def __init__(self, table: IntToIntDictionary) -> None:
        super().__init__()
        self.__table: IntToIntDictionary = table

    def replace(self, charCode: int, replacements: IntList) -> None:
        c = self.__table[charCode]
        if not IntToIntDictionary.is_null_substitute(c):
            replacements.add(c)