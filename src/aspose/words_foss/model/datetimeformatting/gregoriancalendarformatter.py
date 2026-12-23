from __future__ import annotations
import datetime

from aspose.words_foss.model.datetimeformatting.calendarformatter import CalendarFormatter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import languageonly
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import GregorianCalendar
else:
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    GregorianCalendar = _lazy_import(globals(), 'GregorianCalendar', 'dotnet.globalization', 'GregorianCalendar')


class GregorianCalendarFormatter(CalendarFormatter):
    def __init__(self) -> None:
        super().__init__(GregorianCalendar())

    def adjust_pattern(self, value: datetime.datetime, pattern: StringBuilder, token: str, tokenLength: int, culture: CultureInfo, formatString: str, tokenPosition: int) -> None:
        if not languageonly.compare(culture.LCID, languageonly.French):
            return

        if token != 'd' or tokenLength != 1:
            return

        if value.day != 1:
            return

        if not stringutil.starts_with_ordinal_ignore_case(formatString[tokenPosition:], "d MMMM"):
            return

        pattern.append("er")

    def format_core(self, value: datetime.datetime, token: str, tokenLength: int) -> str:
        raise InvalidOperationException()

    @property
    def invariant_culture(self) -> CultureInfo:
        raise InvalidOperationException()

    def use_invariant_culture(self, token: str, tokenLength: int) -> bool:
        return False