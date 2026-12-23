from __future__ import annotations
from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    TxtNumberingInfo = _lazy_import(globals(), 'TxtNumberingInfo', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo', 'TxtNumberingInfo')


class LetterTxtNumberingStyleBase(TxtNumberingStyle):
    def __init__(self, letterSet: list[str], separator: str, numberStyle: NumberStyle) -> None:
        super().__init__(False, False, numberStyle)
        if letterSet is None:
            raise ArgumentNullException("letterSet")
        self.__letter_set: list[str] = letterSet
        self.__separator: str = separator

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        # Letters are single BMP chars, so a match on the first two code points
        # is the same match on the first two UTF-16 units.
        if len(text) < 2 or text[1] != self.__separator:
            return None
        for i in range(len(self.__letter_set)):
            if text[0] == self.__letter_set[i]:
                return TxtNumberingInfo(self.__letter_set[i], text[0:2])
        return None

    def find_letter_index(self, number: str) -> int:
        if len(number) != 1:
            return -1
        for i in range(len(self.__letter_set)):
            if self.__letter_set[i] == number[0]:
                return i
        return -1

    def get_next_number(self, prevNumber: str) -> str:
        letter_index = self.find_letter_index(prevNumber)
        if letter_index == -1 or letter_index == len(self.__letter_set) - 1:
            return ""
        return self.__letter_set[letter_index + 1]

    def get_number_format(self, level: int) -> str:
        return "\x00" + self.__separator

    def is_start_number(self, value: str) -> bool:
        if len(value) == 0:
            return False
        if len(self.__letter_set) == 0:
            raise IndexOutOfRangeException()
        return value[0] == self.__letter_set[0]