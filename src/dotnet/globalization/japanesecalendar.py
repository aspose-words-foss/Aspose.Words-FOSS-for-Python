from __future__ import annotations
from dotnet.globalization import _ticks
from dotnet.globalization._gregorianhelper import EraInfo, HelperCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _errors
    from dotnet.globalization._gregorianhelper import non_zero
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
else:
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    non_zero = _lazy_import(globals(), 'non_zero', 'dotnet.globalization._gregorianhelper', 'non_zero')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')

ERAS = (
    EraInfo(5, 2019, 5, 1, 2018, 1, 7981, "令和", "令", "R"),
    EraInfo(4, 1989, 1, 8, 1988, 1, 31, "平成", "平", "H"),
    EraInfo(3, 1926, 12, 25, 1925, 1, 64, "昭和", "昭", "S"),
    EraInfo(2, 1912, 7, 30, 1911, 1, 15, "大正", "大", "T"),
    EraInfo(1, 1868, 9, 8, 1867, 1, 45, "明治", "明", "M"),
)
MIN_VALUE = _ticks.new(1868, 9, 8)


class JapaneseCalendar(HelperCalendar):

    _ID = 3
    _ERAS = ERAS
    _DEFAULT_TWO_DIGIT_YEAR_MAX = 99

    @property
    def min_supported_date_time(self):
        return MIN_VALUE

    @property
    def max_supported_date_time(self):
        return _ticks.MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.SolarCalendar

    def _current_era_value(self):
        return ERAS[0].era

    def _is_valid_year(self, year, era):
        return self._helper.is_valid_year(year, era)

    def to_four_digit_year(self, year):
        if year <= 0:
            raise non_zero("year", year)
        if year > self._helper.max_year:
            raise _errors.greater("year", year, self._helper.max_year)
        return year

    @staticmethod
    def _era_names():
        return [info.era_name for info in reversed(ERAS)]

    @staticmethod
    def _abbrev_era_names():
        return [info.abbrev_era_name for info in reversed(ERAS)]

    @staticmethod
    def _english_era_names():
        return [info.english_era_name for info in reversed(ERAS)]
