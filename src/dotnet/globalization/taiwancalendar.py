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

MIN_VALUE = _ticks.new(1912, 1, 1)


class TaiwanCalendar(HelperCalendar):

    _ID = 4
    _ERAS = (EraInfo(1, 1912, 1, 1, 1911, 1, 9999 - 1911),)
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

    def to_four_digit_year(self, year):
        if year <= 0:
            raise non_zero("year", year)
        if year > self._helper.max_year:
            raise _errors.greater("year", year, self._helper.max_year)
        return year
