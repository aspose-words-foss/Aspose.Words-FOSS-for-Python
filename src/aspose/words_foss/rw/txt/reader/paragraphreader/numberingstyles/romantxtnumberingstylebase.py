from __future__ import annotations
import re

from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo import TxtNumberingInfo
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtNumberingInfo = _lazy_import(globals(), 'TxtNumberingInfo', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberinginfo', 'TxtNumberingInfo')


class RomanTxtNumberingStyleBase(TxtNumberingStyle):
    def __init__(self, letterSet: list[str], separator: str, numberStyle: NumberStyle) -> None:
        super().__init__(False, False, numberStyle)
        if letterSet is None:
            raise ArgumentNullException("letterSet")
        self.__letter_set: list[str] = letterSet
        self.__separator: str = separator
        self.__number_style: NumberStyle = numberStyle
        if numberStyle == NumberStyle.LowercaseRoman:
            pattern = r"(?=[mdclxvi])m*(c[md]|d?c{0,3})(x[cl]|l?x{0,3})(i[xv]|v?i{0,3})"
        elif numberStyle == NumberStyle.UppercaseRoman:
            pattern = r"(?=[MDCLXVI])M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})"
        else:
            raise ArgumentException("numberStyle")
        self.__regex: re.Pattern[str] = re.compile(pattern)

    def convert_arabic_to_roman(self, arabic: int) -> str:
        arabic_nums = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        roman_nums = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        string_builder = StringBuilder()
        for i in range(len(arabic_nums)):
            if arabic == 0:
                break
            while arabic >= arabic_nums[i]:
                arabic -= arabic_nums[i]
                string_builder.append(roman_nums[i])
        if self.__number_style == NumberStyle.UppercaseRoman:
            return string_builder.to_string()
        return string_builder.to_string().lower()

    @staticmethod
    def convert_roman_to_arabic(roman: str) -> int:
        roman_dictionary = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

        roman = roman.upper()

        total = 0
        minus = 0

        for i in range(len(roman)):
            this_numeral = roman_dictionary[roman[i]] - minus

            if i >= len(roman) - 1 or this_numeral + minus >= roman_dictionary[roman[i + 1]]:
                total += this_numeral
                minus = 0
            else:
                minus = this_numeral

        return total

    def detect_numbering(self, text: str) -> TxtNumberingInfo:
        if len(text) == 0:
            return None

        string_builder = StringBuilder()
        for index in range(len(text)):
            c = text[index]
            if c == self.__separator:
                return self.get_numbering_info(text, index, string_builder.to_string())

            if c not in self.__letter_set:
                return None

            string_builder.append(c)

        return None

    def get_next_number(self, prevNumber: str) -> str:
        return self.get_next_roman_number(prevNumber) if self.is_valid_roman_number(prevNumber) else ""

    def get_next_roman_number(self, prevNumber: str) -> str:
        return self.convert_arabic_to_roman(self.convert_roman_to_arabic(prevNumber) + 1)

    def get_number_format(self, level: int) -> str:
        return "\x00" + self.__separator

    def get_numbering_info(self, text: str, separatorIndex: int, detectedNumber: str) -> TxtNumberingInfo:
        if not self.is_valid_roman_number(detectedNumber):
            return None

        text_numbering = text[:separatorIndex + 1]

        return TxtNumberingInfo(detectedNumber, text_numbering.strip())

    def is_start_number(self, value: str) -> bool:
        return len(value) != 0 and value[0] == self.__letter_set[0]

    def is_valid_roman_number(self, textBuffer: str) -> bool:
        return self.__regex.search(textBuffer) is not None