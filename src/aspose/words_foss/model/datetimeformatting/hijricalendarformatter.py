from __future__ import annotations
import datetime

from aspose.foundation.common import systempal
from aspose.words_foss.model.datetimeformatting.calendarformatter import CalendarFormatter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DayOfWeek
    from dotnet.globalization import HijriCalendar
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization', 'DayOfWeek')
    HijriCalendar = _lazy_import(globals(), 'HijriCalendar', 'dotnet.globalization', 'HijriCalendar')


class HijriCalendarFormatter(CalendarFormatter):
    __invariant_culture: CultureInfo = systempal.get_culture("ar-SA")

    def __init__(self) -> None:
        super().__init__(HijriCalendar())

    def format_core(self, value: datetime.datetime, token: str, tokenLength: int) -> str:

        if token == 'd':
            return self.format_day(value)
        if token == 'M':
            return self.format_month(value)
        raise ArgumentOutOfRangeException()

    def format_day(self, value: datetime.datetime) -> str:
        day_of_week = self.calendar.get_day_of_week(value)
        if day_of_week == DayOfWeek.Sunday:
            return "AlAhad"
        if day_of_week == DayOfWeek.Monday:
            return "AlEthnien"
        if day_of_week == DayOfWeek.Tuesday:
            return "AthThulatha"
        if day_of_week == DayOfWeek.Wednesday:
            return "AlArbia'a"
        if day_of_week == DayOfWeek.Thursday:
            return "AlKhamis"
        if day_of_week == DayOfWeek.Friday:
            return "AlJumaa"
        if day_of_week == DayOfWeek.Saturday:
            return "AsSabt"
        raise ArgumentOutOfRangeException()

    def format_month(self, value: datetime.datetime) -> str:
        month = self.calendar.get_month(value)
        if month == 1:
            return "Muharram"
        if month == 2:
            return "Safar"
        if month == 3:
            return "Rabi' Awwal"
        if month == 4:
            return "Rabi' Thani"
        if month == 5:
            return "Jamada El Oula"
        if month == 6:
            return "Jamada El Thaniah"
        if month == 7:
            return "Rajab"
        if month == 8:
            return "Sha'ban"
        if month == 9:
            return "Ramadan"
        if month == 10:
            return "Shawwal"
        if month == 11:
            return "Thoul Ki'dah"
        if month == 12:
            return "Thoul Hijjah"
        raise ArgumentOutOfRangeException()

    @property
    def invariant_culture(self) -> CultureInfo:
        return self.__invariant_culture

    def use_invariant_culture(self, token: str, tokenLength: int) -> bool:
        if token == 'd':
            return tokenLength <= 2
        if token == 'M':
            return tokenLength <= 2
        return True