from __future__ import annotations
from aspose.foundation.fonts.tablecharacterreplacer import TableCharacterReplacer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class Win1252PuaCharacterReplacer(TableCharacterReplacer):
    __replacements: IntToIntDictionary

    @classmethod
    def _static_init(cls) -> None:
        cls.__replacements = IntToIntDictionary()

        # See http://en.wikipedia.org/wiki/Windows-1252 for codepage to Unicode table.
        # Character code and Unicode value differs only for [0x80;0x9f] range.
        cls.__replacements.add(0x20AC, 0xF080)
        cls.__replacements.add(0x201A, 0xF082)
        cls.__replacements.add(0x0192, 0xF083)
        cls.__replacements.add(0x201E, 0xF084)
        cls.__replacements.add(0x2026, 0xF085)
        cls.__replacements.add(0x2020, 0xF086)
        cls.__replacements.add(0x2021, 0xF087)
        cls.__replacements.add(0x02C6, 0xF088)
        cls.__replacements.add(0x2030, 0xF089)
        cls.__replacements.add(0x0160, 0xF08A)
        cls.__replacements.add(0x2039, 0xF08B)
        cls.__replacements.add(0x0152, 0xF08C)
        cls.__replacements.add(0x017D, 0xF08E)
        cls.__replacements.add(0x2018, 0xF091)
        cls.__replacements.add(0x2019, 0xF092)
        cls.__replacements.add(0x201C, 0xF093)
        cls.__replacements.add(0x201D, 0xF094)
        cls.__replacements.add(0x2022, 0xF095)
        cls.__replacements.add(0x2013, 0xF096)
        cls.__replacements.add(0x2014, 0xF097)
        cls.__replacements.add(0x02DC, 0xF098)
        cls.__replacements.add(0x2122, 0xF099)
        cls.__replacements.add(0x0161, 0xF09A)
        cls.__replacements.add(0x203A, 0xF09B)
        cls.__replacements.add(0x0153, 0xF09C)
        cls.__replacements.add(0x017E, 0xF09E)
        cls.__replacements.add(0x0178, 0xF09F)

    def __init__(self) -> None:
        super().__init__(Win1252PuaCharacterReplacer.__replacements)


Win1252PuaCharacterReplacer._static_init()