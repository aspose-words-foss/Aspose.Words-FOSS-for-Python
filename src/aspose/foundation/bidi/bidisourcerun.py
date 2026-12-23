from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidilevel import BidiLevel
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
else:
    BidiLevel = _lazy_import(globals(), 'BidiLevel', 'aspose.foundation.bidi.bidilevel', 'BidiLevel')
    BidiLevelList = _lazy_import(globals(), 'BidiLevelList', 'aspose.foundation.bidi.bidilevellist', 'BidiLevelList')


class BidiSourceRun:
    @overload
    def __init__(self, text: str, /) -> None: ...
    @overload
    def __init__(self, text: str, level: BidiLevel, /) -> None: ...
    @overload
    def __init__(self, text: str, levels: BidiLevelList, /) -> None: ...
    @overload
    def __init__(self, text: str, hebrewScript: bool, arabicScript: bool, /) -> None: ...
    @overload
    def __init__(self, text: str, levels: BidiLevelList, useHebrewNumberSeparators: bool, ignoreBidiTypeET: bool, /) -> None: ...
    def __init__(self, text: str, level: BidiLevel | BidiLevelList | bool = ..., arabicScript: bool = ..., ignoreBidiTypeET: bool = ..., /) -> None:
        # The C# chain: (text), (text, level) and (text, levels) pass the levels
        # with (true, false); (text, hebrewScript, arabicScript) passes an empty
        # list; the five-argument form sets the fields as given.
        if isinstance(level, bool):
            levels = BidiLevelList()
            use_hebrew_number_separators = level
            ignore_bidi_type_et = arabicScript
        else:
            if level is ...:
                levels = BidiLevelList()
            elif isinstance(level, BidiLevel):
                levels = BidiLevelList(level)
            else:
                levels = level
            if arabicScript is ...:
                use_hebrew_number_separators = True
                ignore_bidi_type_et = False
            else:
                use_hebrew_number_separators = arabicScript
                ignore_bidi_type_et = ignoreBidiTypeET
        self.__text: str = text
        self.__levels: BidiLevelList = levels
        self.__use_hebrew_number_separators: bool = use_hebrew_number_separators
        self.__ignore_bidi_type_et: bool = ignore_bidi_type_et

    @property
    def ignore_bidi_type_et(self) -> bool:
        return self.__ignore_bidi_type_et

    @property
    def levels(self) -> BidiLevelList:
        return self.__levels

    @property
    def text(self) -> str:
        return self.__text

    @property
    def use_hebrew_number_separators(self) -> bool:
        return self.__use_hebrew_number_separators