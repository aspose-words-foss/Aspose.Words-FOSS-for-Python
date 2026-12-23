from __future__ import annotations
import re
from typing import overload

from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
else:
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtNumberingInfo = _lazy_import(globals(), 'TxtNumberingInfo', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo', 'TxtNumberingInfo')


class BulletTxtNumberingStyleBase(TxtNumberingStyle):
    @overload
    def __init__(self, bulletChar: str, onlySpaceSeparateBullet: bool, /) -> None: ...
    @overload
    def __init__(self, bulletChar: str, /) -> None: ...
    def __init__(self, bulletChar: str, onlySpaceSeparateBullet: bool = ..., /) -> None:
        if onlySpaceSeparateBullet is ...:
            onlySpaceSeparateBullet = False
        super().__init__(True, False, NumberStyle.Bullet)
        self.__bullet_char: str = bulletChar
        delimiterPattern = r"\s" if onlySpaceSeparateBullet else r"(\w|\s)"
        self.__regex: re.Pattern[str] = re.compile(
            r"^\u" + format(ord(bulletChar), "04X") + delimiterPattern
        )

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        found = self.__regex.search(text)
        if found is not None:
            numbers: list[str] = [""] * 1
            numbers[0] = self.__bullet_char
            return TxtNumberingInfo(numbers, numbers[0])
        return None

    def get_next_number(self, prevNumber: str) -> str:
        return self.__bullet_char

    def get_number_format(self, level: int) -> str:
        return self.__bullet_char

    def is_start_number(self, value: str) -> bool:
        # A non-BMP character has length 1 here but 2 in C#; it can never equal
        # the BMP bullet char, so the result matches C# either way.
        return len(value) == 1 and value[0] == self.__bullet_char