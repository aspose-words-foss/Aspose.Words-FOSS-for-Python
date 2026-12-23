from __future__ import annotations
import re

from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtNumberingInfo = _lazy_import(globals(), 'TxtNumberingInfo', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo', 'TxtNumberingInfo')


class ArabicDotTxtNumberingStyle(TxtNumberingStyle):
    def __init__(self) -> None:
        super().__init__(False, True, NumberStyle.Arabic)
        # WORDSNET-10612 We should take in account list items with entirely empty list label.
        # (?!.) was added to the regex pattern to check it.
        # WORDSNET-10993 To correctly recognize trailing '.' we need to find all digits, including leading '0'.
        # But as '0' can not start a list, we should check it additionally.
        self.__regex: re.Pattern[str] = re.compile(r"^\d+(\.|\s|(?!.))")

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        # Resilience for text, which is consists from a single integer number.
        if formatterpal.is_integer(text):
            return None

        if len(text) > 0 and text[0] == "0":
            return None

        number_list: list[str] = []
        length = 0
        text_buffer = text
        trailing_list_num_char = "\0"
        while True:
            match = self.__regex.search(text_buffer)
            if match is None:
                break

            match_value = match.group(0)
            # WORDSNET-10612 If there is no '.' or whitespace after list number,
            # then whole match is a value of list number part, otherwise strip last '.' or whitespace.
            trailing_list_num_char = match_value[-1]
            value = (
                match_value
                if stringutil.is_digit(ord(trailing_list_num_char))
                else match_value[:-1]
            )
            number_list.append(value)

            length += len(match_value)
            text_buffer = text_buffer[match.end():]

            if stringutil.contains(match_value, " ", True):
                break

        if len(number_list) == 0:
            return None

        # WORDSNET-10993 Don't make list item if we are not detecting numbering with whitespaces,
        # but list number ends with whitespace.
        # Not allowed trailing whitespace is the same as required dot in our design.
        if not self.detect_numbering_with_whitespaces and trailing_list_num_char != ".":
            return None

        return TxtNumberingInfo(list(number_list), text[:length].strip())

    def get_next_number(self, prevNumber: str) -> str:
        number = formatterpal.try_parse_int(prevNumber)
        if number == -2147483648:
            return ""
        next_number = number + 1
        if next_number > 2147483647:
            # unchecked int arithmetic wraps around, as in C#
            next_number = -2147483648
        return str(next_number)

    def get_number_format(self, level: int) -> str:
        result = ""
        for i in range(level + 1):
            result += chr(i) + "."
        return result

    def is_start_number(self, value: str) -> bool:
        return value == "1"