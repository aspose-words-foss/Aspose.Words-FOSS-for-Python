from __future__ import annotations
from aspose.foundation.common.strings.ichar import IChar
from aspose.words_foss.model.text.runpr import RunPr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')


class RichChar(IChar):
    NullChar: "RichChar"

    def __init__(self, c: str, runPr: RunPr) -> None:
        self.__character = c
        self.__run_pr = runPr

    @property
    def character(self) -> str:
        return self.__character

    @property
    def run_pr(self) -> RunPr:
        return self.__run_pr

    def to_lower(self) -> IChar:
        return self.to_lower_internal()

    def to_lower_internal(self) -> "RichChar":
        return RichChar(CultureInfo.current_culture.text_info.to_lower(self.__character), self.__run_pr)

    def to_rich_string(self) -> "RichString":
        from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString

        return RichString(self)

    def to_system_char(self) -> str:
        return self.__character

    def to_upper(self) -> IChar:
        return self.to_upper_internal()

    def to_upper_internal(self) -> "RichChar":
        return RichChar(CultureInfo.current_culture.text_info.to_upper(self.__character), self.__run_pr)


RichChar.NullChar = RichChar("\x00", RunPr())