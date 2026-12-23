from __future__ import annotations

import datetime

from aspose.words_foss.model.datetimeformatting.datetimeformat import DateTimeFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.numbering import japanesenumber
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import DayOfWeek
else:
    japanesenumber = _lazy_import(globals(), 'japanesenumber', 'aspose.foundation.numbering', 'japanesenumber')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization', 'DayOfWeek')


class JapaneseDateTimeFormat(DateTimeFormat):
    class Era:
        def __init__(self, beginning: datetime.datetime, name: str, abbreviation: str, englishAbbreviation: str) -> None:
            self.__beginning = beginning
            self.__name = name
            self.__abbreviation = abbreviation
            self.__english_abbreviation = englishAbbreviation

        @property
        def abbreviation(self) -> str:
            return self.__abbreviation

        @property
        def beginning(self) -> datetime.datetime:
            return self.__beginning

        @property
        def english_abbreviation(self) -> str:
            return self.__english_abbreviation

        @property
        def name(self) -> str:
            return self.__name

    __eras: list[JapaneseDateTimeFormat.Era] = [
        Era(datetime.datetime(2019, 5, 1), "令和", "令", "R"),  # Reiwa
        Era(datetime.datetime(1989, 1, 8), "平成", "平", "H"),  # Heisei
        Era(datetime.datetime(1926, 12, 25), "昭和", "昭", "S"),  # Showa
        Era(datetime.datetime(1912, 7, 30), "大正", "大", "T"),  # Taisho
        Era(datetime.datetime(1868, 1, 1), "明治", "明", "M"),  # Meiji
    ]
    __min_supported_date: datetime.datetime = __eras[len(__eras) - 1].beginning

    def __init__(self, dateTime: datetime.datetime) -> None:
        super().__init__(dateTime)

    def get_east_asian_ampm_designator(self) -> str:
        return "午前" if self._date_to_format.hour < 12 else "午後"

    def get_east_asian_day_name(self) -> str:
        return JapaneseDateTimeFormat.get_japanese_day_name_abbreviated(self._date_to_format)

    def get_east_asian_day_name_aaa(self, pictureElementLength: int) -> str:
        # Only aaa is a valid pattern, everything else is handled by the default implementation.
        required_char_repetions = 3
        if required_char_repetions == pictureElementLength:
            return self.get_east_asian_day_name()
        return super().get_east_asian_day_name_aaa(pictureElementLength)

    def get_east_asian_day_name_or_number(self) -> str:
        return JapaneseDateTimeFormat.get_japanese_day_name_abbreviated(self._date_to_format)

    @staticmethod
    def get_japanese_day_name_abbreviated(date: datetime.datetime) -> str:
        day_of_week = DayOfWeek(date.isoweekday() % 7)
        if day_of_week == DayOfWeek.Sunday:
            return "日"
        if day_of_week == DayOfWeek.Monday:
            return "月"
        if day_of_week == DayOfWeek.Tuesday:
            return "火"
        if day_of_week == DayOfWeek.Wednesday:
            return "水"
        if day_of_week == DayOfWeek.Thursday:
            return "木"
        if day_of_week == DayOfWeek.Friday:
            return "金"
        if day_of_week == DayOfWeek.Saturday:
            return "土"
        # It should not happen.
        return ""

    @staticmethod
    def get_japanese_era(date: datetime.datetime) -> JapaneseDateTimeFormat.Era:
        for era in JapaneseDateTimeFormat.__eras:
            if date >= era.beginning:
                return era
        return None

    @staticmethod
    def get_japanese_era_abbreviated(date: datetime.datetime) -> str:
        era = JapaneseDateTimeFormat.get_japanese_era(date)
        return era.abbreviation if era is not None else ""

    @staticmethod
    def get_japanese_era_abbreviated_english(date: datetime.datetime) -> str:
        era = JapaneseDateTimeFormat.get_japanese_era(date)
        return era.english_abbreviation if era is not None else ""

    @staticmethod
    def get_japanese_era_name(date: datetime.datetime) -> str:
        era = JapaneseDateTimeFormat.get_japanese_era(date)
        return era.name if era is not None else ""

    @staticmethod
    def get_japanese_era_year(date: datetime.datetime) -> int:
        era = JapaneseDateTimeFormat.get_japanese_era(date)
        if era is not None:
            return date.year - era.beginning.year + 1
        raise ArgumentOutOfRangeException("date", date, "Japanese Era is not defined for the given date.")

    @staticmethod
    def get_japanese_year_in_arabic_digits(pictureElementLength: int, date: datetime.datetime, wordFormat: str, charIdx: int) -> str:
        if JapaneseDateTimeFormat.__min_supported_date > date:
            return ""

        int_year = JapaneseDateTimeFormat.get_japanese_era_year(date)

        # Gannen (the first year of an era) case
        if int_year == 1 and "年" in wordFormat[charIdx:]:
            return "元"

        add_leading_zero = (pictureElementLength > 1) and (int_year < 10)
        return f"0{int_year}" if add_leading_zero else str(int_year)

    def get_year_in_arabic_digits(self, pictureElementLength: int, wordFormat: str, charIdx: int) -> str:
        return JapaneseDateTimeFormat.get_japanese_year_in_arabic_digits(pictureElementLength, self._date_to_format, wordFormat, charIdx)

    def get_year_in_east_asian_digits(self, pictureElementLength: int) -> str:
        if pictureElementLength > 1:
            # Gregorian year in Japanese digits.
            japanese_year = super().get_year_in_east_asian_digits(pictureElementLength)
        elif JapaneseDateTimeFormat.__min_supported_date <= self._date_to_format:
            # Japanese year as Japanese numeral.
            int_year = JapaneseDateTimeFormat.get_japanese_era_year(self._date_to_format)
            japanese_year = japanesenumber.to_japanese_counting(int_year)
        else:
            japanese_year = ""

        return japanese_year

    @property
    def max_char_east_asian_year_picture_element_repetitions(self) -> int:
        return 2