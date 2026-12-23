from __future__ import annotations
from aspose.foundation.fonts.tablecharacterreplacer import TableCharacterReplacer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class SymbolCharacterReplacer(TableCharacterReplacer):
    __replacements: IntToIntDictionary

    @classmethod
    def _static_init(cls) -> None:
        cls.__replacements = IntToIntDictionary()
        for i in range(0x20, 0xFF + 1):
            cls.__replacements.add(i, i + 0xF000)
            cls.__replacements.add(i + 0xF000, i)

    def __init__(self) -> None:
        super().__init__(SymbolCharacterReplacer.__replacements)


SymbolCharacterReplacer._static_init()