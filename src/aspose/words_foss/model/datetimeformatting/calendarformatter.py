from __future__ import annotations
import datetime

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import Calendar
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatInfo
    from dotnet.globalization import DateTimeFormatting
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')


class CalendarFormatter:
    def __init__(self, calendar: Calendar) -> None:
        self.__calendar = calendar
        self.__calendar_type: type = type(calendar)
        self.__day_pattern_met: bool = False

    def adjust_pattern(self, value: datetime.datetime, pattern: StringBuilder, token: str, tokenLength: int, culture: CultureInfo, formatString: str, tokenPosition: int) -> None:
        pass

    @property
    def calendar(self) -> Calendar:
        return self.__calendar

    def format(self, value: datetime.datetime, token: str, tokenLength: int, formatString: str, tokenPosition: int) -> str:
        # WORDSNET-12995 .NET does not understand 'Y', only 'y'.
        # WORDSNET-4350 .Net does not understand 'D', only 'd'. Same for 'S'.
        if token in ("Y", "D", "S"):
            token = CultureInfo.current_culture.text_info.to_lower(token)

        culture = self.get_culture(token, tokenLength)
        format_provider = self.get_format_provider(culture)
        if format_provider is None:
            return self.format_core(value, token, tokenLength)

        self.__day_pattern_met = self.__day_pattern_met or (token == "d")

        # WORDSNET-14872 .NET treats a single char date/time format string as a standard
        # (non-custom) specifier, so a leading '%' makes it a custom format string.
        pattern = StringBuilder(tokenLength + 1)
        if tokenLength == 1:
            pattern.append("%")

        pattern.append(token, tokenLength)

        self.adjust_pattern(value, pattern, token, tokenLength, culture, formatString, tokenPosition)

        # Genetive month is used when a day pattern is present before the month.
        genetive_month = (
            CalendarFormatter.use_genetive_month(culture)
            and self.__day_pattern_met
            and token == "M"
        )
        two_digit_day_pattern = "dd"
        if genetive_month:
            # This makes ToString() use genetive months.
            pattern.append(two_digit_day_pattern)

        formatted_value = DateTimeFormatting.format(value, pattern.to_string(), format_provider)

        if genetive_month:
            formatted = StringBuilder(formatted_value)
            return formatted.to_string(0, formatted.length - len(two_digit_day_pattern))
        return formatted_value

    def format_core(self, value: datetime.datetime, token: str, tokenLength: int) -> str:
        raise NotImplementedError

    def get_culture(self, token: str, tokenLength: int) -> CultureInfo:
        culture = CultureInfo.current_culture
        if self.is_culture_supports_calendar(culture):
            return culture

        if self.use_invariant_culture(token, tokenLength):
            return self.invariant_culture

        return None

    def get_format_provider(self, culture: CultureInfo) -> DateTimeFormatInfo:
        if culture is None:
            return None

        info = culture.date_time_format

        # The DateTimeFormatInfo.Calendar setter overrides some properties, e.g. month or day names.
        # So, the new calendar is not applied if the current one is of the same type.
        if type(info.calendar) is not self.__calendar_type:
            info = info.clone()
            info.calendar = self.calendar

        return info

    @property
    def invariant_culture(self) -> CultureInfo:
        raise NotImplementedError

    def is_culture_supports_calendar(self, culture: CultureInfo) -> bool:
        for calendar in culture.optional_calendars:
            if type(calendar) is self.__calendar_type:
                return True

        return False

    @staticmethod
    def use_genetive_month(culture: CultureInfo) -> bool:
        return culture.LCID in (
            int(Language.BelarusianBelarus),
            int(Language.CzechCzechRepublic),
            int(Language.GreekGreece),
            int(Language.LithuanianLithuania),
            int(Language.PolishPoland),
            int(Language.RussianMoldova),
            int(Language.RussianRussia),
            int(Language.SlovakSlovakia),
            int(Language.UkrainianUkraine),
        )

    def use_invariant_culture(self, token: str, tokenLength: int) -> bool:
        raise NotImplementedError