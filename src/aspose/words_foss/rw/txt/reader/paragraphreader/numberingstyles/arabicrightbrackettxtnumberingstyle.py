from __future__ import annotations
import re

from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtNumberingInfo = _lazy_import(globals(), 'TxtNumberingInfo', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo', 'TxtNumberingInfo')


class ArabicRightBracketTxtNumberingStyle(TxtNumberingStyle):
    def __init__(self) -> None:
        super().__init__(False, False, NumberStyle.Arabic)
        self.__regex: re.Pattern[str] = re.compile(r"^[1-9]\d*\)")

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        match = self.__regex.search(text)
        if match is None:
            return None
        value = match.group(0)[:-1]
        return TxtNumberingInfo([value], match.group(0))

    def get_next_number(self, prevNumber: str) -> str:
        number = formatterpal.try_parse_int(prevNumber)
        if number == -2147483648:
            return ""
        # unchecked int32 addition: int.MaxValue + 1 wraps to int.MinValue
        return str((number + 1 + 2147483648) % 4294967296 - 2147483648)

    def get_number_format(self, level: int) -> str:
        return "\x00)"

    def is_start_number(self, value: str) -> bool:
        return value == "1"