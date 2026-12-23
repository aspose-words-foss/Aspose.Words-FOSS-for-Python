from __future__ import annotations
from dotnet.globalization._gregorianhelper import EraInfo, HelperCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import _ticks
    from dotnet.globalization.calendaralgorithmtype import CalendarAlgorithmType
else:
    _ticks = _lazy_import(globals(), '_ticks', 'dotnet.globalization', '_ticks')
    CalendarAlgorithmType = _lazy_import(globals(), 'CalendarAlgorithmType', 'dotnet.globalization.calendaralgorithmtype', 'CalendarAlgorithmType')


class ThaiBuddhistCalendar(HelperCalendar):

    thai_buddhist_era = 1
    _ID = 7
    _ERAS = (EraInfo(1, 1, 1, 1, -543, 544, 9999 + 543),)
    _DEFAULT_TWO_DIGIT_YEAR_MAX = 2572

    @property
    def min_supported_date_time(self):
        return _ticks.MIN_VALUE

    @property
    def max_supported_date_time(self):
        return _ticks.MAX_VALUE

    @property
    def algorithm_type(self):
        return CalendarAlgorithmType.SolarCalendar
