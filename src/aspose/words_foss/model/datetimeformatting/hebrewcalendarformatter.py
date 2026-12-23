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
    from dotnet.globalization import HebrewCalendar
    from dotnet.globalization import NumberFormatting
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DayOfWeek = _lazy_import(globals(), 'DayOfWeek', 'dotnet.globalization', 'DayOfWeek')
    HebrewCalendar = _lazy_import(globals(), 'HebrewCalendar', 'dotnet.globalization', 'HebrewCalendar')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')


class HebrewCalendarFormatter(CalendarFormatter):
    __invariant_culture: CultureInfo = systempal.get_culture("he-IL")

    def __init__(self) -> None:
        super().__init__(HebrewCalendar())

    def format_core(self, value: datetime.datetime, token: str, tokenLength: int) -> str:

        if token == 'd':
            return self.format_day(value, tokenLength)
        if token == 'M':
            return self.format_month(value)
        if token == 'y':
            return self.format_year(value)
        raise ArgumentOutOfRangeException()

    def format_day(self, value: datetime.datetime, tokenLength: int) -> str:
        if tokenLength > 2:
            return self.format_day_of_week(value)
        return self.format_day_of_month(value)

    def format_day_of_month(self, value: datetime.datetime) -> str:
        day_of_month = self.calendar.get_day_of_month(value)
        return NumberFormatting.int32(day_of_month, None, None)

    def format_day_of_week(self, value: datetime.datetime) -> str:
        day_of_week = self.calendar.get_day_of_week(value)
        if day_of_week == DayOfWeek.Sunday:
            return "Yom Rishon"
        if day_of_week == DayOfWeek.Monday:
            return "Yom Sheni"
        if day_of_week == DayOfWeek.Tuesday:
            return "Yom Shlishi"
        if day_of_week == DayOfWeek.Wednesday:
            return "Yom Revi'i"
        if day_of_week == DayOfWeek.Thursday:
            return "Yom Chamishi"
        if day_of_week == DayOfWeek.Friday:
            return "Yom Shishi"
        if day_of_week == DayOfWeek.Saturday:
            return "Shabat"
        raise ArgumentOutOfRangeException()

    def format_month(self, value: datetime.datetime) -> str:
        month = self.calendar.get_month(value)

        # Adjust month index aware leap year.
        # Based on https://msdn.microsoft.com/en-us/library/system.globalization.hebrewcalendar(v=vs.110).aspx#Anchor_6
        if self.calendar.is_leap_year(self.calendar.get_year(value)):
            if month > 5:
                month += 1
        else:
            if month > 6:
                month += 2

        month_names = {
            1: "Tishrei",
            2: "Cheshvan",
            3: "Kislev",
            4: "Tevet",
            5: "Shevat",
            6: "Adar",
            7: "Adar Alef",
            8: "Adar Beit",
            9: "Nissan",
            10: "Iyar",
            11: "Sivan",
            12: "Tamuz",
            13: "Av",
            14: "Elul",
        }
        if month not in month_names:
            raise ArgumentOutOfRangeException()
        return month_names[month]

    def format_year(self, value: datetime.datetime) -> str:
        year = self.calendar.get_year(value)
        return NumberFormatting.int32(year, None, None)

    @property
    def invariant_culture(self) -> CultureInfo:
        return HebrewCalendarFormatter.__invariant_culture

    def use_invariant_culture(self, token: str, tokenLength: int) -> bool:
        if token == 'd' or token == 'M' or token == 'y':
            return False
        return True


_static_init_done = None