from __future__ import annotations
from typing import overload
import datetime

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import languageonly
    from aspose.foundation.base import stringutil
    from aspose.foundation.numbering import japanesenumber
    from aspose.words_foss.model.datetimeformatting.calendarformatter import CalendarFormatter
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import DateTimeFormatting
    from dotnet.globalization import DayOfWeek
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.datetimeformatting.gregoriancalendarformatter import GregorianCalendarFormatter
    from aspose.words_foss.model.datetimeformatting.hebrewcalendarformatter import HebrewCalendarFormatter
    from aspose.words_foss.model.datetimeformatting.hijricalendarformatter import HijriCalendarFormatter
else:
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    japanesenumber = _lazy_import(globals(), 'japanesenumber', 'aspose.foundation.numbering', 'japanesenumber')
    CalendarType = _lazy_import(globals(), 'CalendarType', 'aspose.words_foss.model.datetimeformatting.calendartype', 'CalendarType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization', 'DayOfWeek')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    GregorianCalendarFormatter = _lazy_import(globals(), 'GregorianCalendarFormatter', 'aspose.words_foss.model.datetimeformatting.gregoriancalendarformatter', 'GregorianCalendarFormatter')
    HebrewCalendarFormatter = _lazy_import(globals(), 'HebrewCalendarFormatter', 'aspose.words_foss.model.datetimeformatting.hebrewcalendarformatter', 'HebrewCalendarFormatter')
    HijriCalendarFormatter = _lazy_import(globals(), 'HijriCalendarFormatter', 'aspose.words_foss.model.datetimeformatting.hijricalendarformatter', 'HijriCalendarFormatter')


class DateTimeFormat:
    @overload
    def __init__(self, dateTime: datetime.datetime, /) -> None: ...
    @overload
    def __init__(self, dateTime: datetime.datetime, calendarFormatter: CalendarFormatter, /) -> None: ...
    def __init__(self, dateTime: datetime.datetime, calendarFormatter: CalendarFormatter = ..., /) -> None:
        if calendarFormatter is ...:
            calendarFormatter = GregorianCalendarFormatter()
        self._date_to_format: datetime.datetime = dateTime
        self.__calendar_formatter: CalendarFormatter = calendarFormatter
        self.__formatted_value: StringBuilder = StringBuilder()

    def append_japanese_ampm_hour_designator(self, pictureElementLength: int) -> None:
        append_ampm = pictureElementLength > 1
        if append_ampm:
            self.__formatted_value.append(
                DateTimeFormat.get_japanese_ampm_hour_designator(self._date_to_format))

    def append_japanese_hour(self) -> None:
        hour = DateTimeFormat.to_12_hour(self._date_to_format.hour)
        self.append_japanese_numeral(hour)

    def append_japanese_hour_r(self, pictureElementLength: int) -> None:
        hour = self._date_to_format.hour

        if pictureElementLength == 1:
            # 24-based hour as Japanese numeral.
            formatted_fragment = japanesenumber.to_japanese_counting(hour)
        else:
            # 12-based our in Arabic digits.
            hour = DateTimeFormat.to_12_hour(hour)
            formatted_fragment = NumberFormatting.int32(hour)

        self.__formatted_value.append(formatted_fragment)

    def append_japanese_numeral(self, number: int) -> None:
        self.__formatted_value.append(japanesenumber.to_japanese_counting(number))

    def append_standard_pattern(self, formatString: str, tokenPosition: int, maxCharRepetions: int) -> int:
        picture_element_length = DateTimeFormat.count_same_characters(
            formatString, tokenPosition, maxCharRepetions)

        formatted_fragment = self.__calendar_formatter.format(
            self._date_to_format,
            formatString[tokenPosition],
            picture_element_length,
            formatString,
            tokenPosition)
        self.__formatted_value.append(formatted_fragment)

        return picture_element_length

    @staticmethod
    def count_same_characters(input: str, startPosition: int, maxRepetitions: int) -> int:
        start_char = input[startPosition]
        repetitions = 1
        current_position = startPosition + 1
        while ((repetitions < maxRepetitions)
               and (current_position < len(input))
               and (input[current_position] == start_char)):
            repetitions += 1
            current_position += 1
        return repetitions

    @staticmethod
    def format_date_time(wordFormat: str, d: datetime.datetime, eastAsianLanguageId: int,
                         calendarType: CalendarType) -> str:
        from aspose.words_foss.model.datetimeformatting.japanesedatetimeformat import JapaneseDateTimeFormat

        if calendarType == CalendarType.Gregorian:
            calendar_formatter = GregorianCalendarFormatter()
        elif calendarType == CalendarType.Hijri:
            calendar_formatter = HijriCalendarFormatter()
        elif calendarType == CalendarType.Hebrew:
            calendar_formatter = HebrewCalendarFormatter()
        elif calendarType in (CalendarType.SakaEra, CalendarType.UmAlQura):
            calendar_formatter = GregorianCalendarFormatter()
        else:
            raise ArgumentOutOfRangeException("calendarType")

        date_time_format = (
            JapaneseDateTimeFormat(d)
            if languageonly.compare(eastAsianLanguageId, languageonly.Japanese)
            else DateTimeFormat(d, calendar_formatter)
        )

        return date_time_format.format_date_time_core(wordFormat)

    def format_date_time_core(self, wordFormat: str) -> str:
        in_quotes = False
        self.__formatted_value.length = 0

        char_idx = 0
        while char_idx < len(wordFormat):
            current_char = wordFormat[char_idx]
            picture_element_length = 1

            if current_char == "'":
                in_quotes = not in_quotes
            elif in_quotes:
                self.__formatted_value.append(current_char)
            else:
                picture_element_length = self.process_ampm_picture_element(wordFormat, char_idx)
                ampm_picture_element_found = picture_element_length > 0

                if not ampm_picture_element_found:
                    # Process the rest of the picture elements.
                    picture_element_length = self.process_picture_elements(wordFormat, char_idx)

            char_idx += picture_element_length

        return self.__formatted_value.to_string()

    def get_east_asian_ampm_designator(self) -> str:
        return DateTimeFormat.get_japanese_ampm_hour_designator(self._date_to_format)

    def get_east_asian_day_name(self) -> str:
        return "w"

    def get_east_asian_day_name_aaa(self, pictureElementLength: int) -> str:
        # Just repeat 'a' the given number of times.
        return "a" * pictureElementLength

    def get_east_asian_day_name_or_number(self) -> str:
        day_number = (self._date_to_format.weekday() + 1) % 7
        day_of_week = DayOfWeek(day_number)
        # Mimic Word. Strangely enough, it returns a numeral for all days except Sunday.
        return ("日" if day_of_week == DayOfWeek.Sunday
                else japanesenumber.to_japanese_counting(day_number))

    @staticmethod
    def get_gregorian_year_in_japanese_digits(date: datetime.datetime) -> str:
        digits_in_year = 4
        return japanesenumber.to_japanese_digital(date.year, digits_in_year)

    @staticmethod
    def get_japanese_ampm_hour_designator(date: datetime.datetime) -> str:
        return "上午" if date.hour < 12 else "下午"

    def get_japanese_era(self, pictureElementLength: int) -> str:
        from aspose.words_foss.model.datetimeformatting.japanesedatetimeformat import JapaneseDateTimeFormat

        if pictureElementLength == 1:
            era_name = JapaneseDateTimeFormat.get_japanese_era_abbreviated_english(
                self._date_to_format)
        elif pictureElementLength == 2:
            era_name = JapaneseDateTimeFormat.get_japanese_era_abbreviated(
                self._date_to_format)
        elif pictureElementLength == 3:
            era_name = JapaneseDateTimeFormat.get_japanese_era_name(
                self._date_to_format)
        else:
            era_name = ""
        return era_name

    def get_japanese_era_gg(self, pictureElementLength: int) -> str:
        ggg_adjusted_picture_element_length = pictureElementLength + 1
        return self.get_japanese_era(ggg_adjusted_picture_element_length)

    @staticmethod
    def get_prefix_length(hostString: str, possiblePrefixes: list[str]) -> int:
        for prefix in possiblePrefixes:

            if hostString.startswith(prefix):
                return len(prefix)

        return 0

    def get_year_in_arabic_digits(self, pictureElementLength: int, wordFormat: str, charIdx: int) -> str:
        int_year = self._date_to_format.year
        str_year = NumberFormatting.int32(int_year)

        add_leading_zero = (pictureElementLength > 1) and (int_year < 10)

        return "0" + str_year if add_leading_zero else str_year

    def get_year_in_east_asian_digits(self, pictureElementLength: int) -> str:
        return DateTimeFormat.get_gregorian_year_in_japanese_digits(self._date_to_format)

    @property
    def max_char_east_asian_year_picture_element_repetitions(self) -> int:
        return 4

    def process_ampm_picture_element(self, wordFormat: str, charIdx: int) -> int:
        current_format_substring = wordFormat[charIdx:].upper()

        # WORDSNET-7025 Added "tt" pattern for backward compatibility.
        language_specific_picture_elements = ["AM/PM", "PM/AM", "A/P", "P/A", "TT"]

        picture_element_length = self.try_ampm_picture_elements(
            current_format_substring, language_specific_picture_elements, False)

        pattern_found = picture_element_length > 0
        if not pattern_found:
            japanese_picture_elements = ["JAM/JPM", "JPM/JAM", "AMPM", "PMAM"]
            picture_element_length = self.try_ampm_picture_elements(
                current_format_substring, japanese_picture_elements, True)

        return picture_element_length

    def process_picture_elements(self, wordFormat: str, charIdx: int) -> int:
        from aspose.words_foss.model.datetimeformatting.japanesedatetimeformat import JapaneseDateTimeFormat

        picture_element_length = 1
        current_char = wordFormat[charIdx]

        if current_char in ("Y", "y", "M", "D", "d"):
            max_char_repetions = 4
            picture_element_length = self.append_standard_pattern(
                wordFormat, charIdx, max_char_repetions)
        elif current_char in ("H", "h", "m", "S", "s"):
            max_char_repetions = 2
            picture_element_length = self.append_standard_pattern(
                wordFormat, charIdx, max_char_repetions)
        elif current_char == "g":
            max_char_repetions = 3
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = self.get_japanese_era(picture_element_length)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "G":
            max_char_repetions = 2
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = self.get_japanese_era_gg(picture_element_length)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "n":
            max_char_repetions = 2
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = JapaneseDateTimeFormat.get_japanese_year_in_arabic_digits(
                picture_element_length, self._date_to_format, wordFormat, charIdx)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "e":
            max_char_repetions = 2
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = self.get_year_in_arabic_digits(
                picture_element_length, wordFormat, charIdx)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "E":
            max_char_repetions = self.max_char_east_asian_year_picture_element_repetitions
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = self.get_year_in_east_asian_digits(picture_element_length)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "w":
            formatted_fragment = self.get_east_asian_day_name()
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "W":
            formatted_fragment = self.get_east_asian_day_name_or_number()
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "a":
            max_char_repetions = 3
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            formatted_fragment = self.get_east_asian_day_name_aaa(picture_element_length)
            self.__formatted_value.append(formatted_fragment)
        elif current_char == "O":
            self.append_japanese_numeral(self._date_to_format.month)
        elif current_char == "A":
            self.append_japanese_numeral(self._date_to_format.day)
        elif current_char == "r":
            max_char_repetions = 2
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            self.append_japanese_ampm_hour_designator(picture_element_length)
            self.append_japanese_hour()
        elif current_char == "R":
            max_char_repetions = 2
            picture_element_length = DateTimeFormat.count_same_characters(
                wordFormat, charIdx, max_char_repetions)
            self.append_japanese_ampm_hour_designator(picture_element_length)
            self.append_japanese_hour_r(picture_element_length)
        elif current_char == "I":
            self.append_japanese_numeral(self._date_to_format.minute)
        elif current_char == "C":
            self.append_japanese_numeral(self._date_to_format.second)
        else:
            self.__formatted_value.append(current_char)

        return picture_element_length

    @staticmethod
    def to_12_hour(hour24: int) -> int:
        twelve = 12
        hour12 = (abs(hour24) % twelve) * (1 if hour24 >= 0 else -1)
        return hour12 if hour12 != 0 else twelve

    def try_ampm_picture_elements(self, currentFormatSubstring: str, pictureElements: list[str],
                                  isJapanesePattern: bool) -> int:
        picture_element_length = DateTimeFormat.get_prefix_length(
            currentFormatSubstring, pictureElements)
        pattern_found = picture_element_length > 0
        if pattern_found:
            dot_net_ampm_pattern = "tt"
            if isJapanesePattern:
                ampm_value = self.get_east_asian_ampm_designator()
            else:
                ampm_value = DateTimeFormatting.format(
                    self._date_to_format, dot_net_ampm_pattern, None)

            self.__formatted_value.append(ampm_value)
        return picture_element_length