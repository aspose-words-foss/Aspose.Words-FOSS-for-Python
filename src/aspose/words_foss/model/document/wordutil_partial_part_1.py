from __future__ import annotations
import datetime
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.datetimeformatting import calendartype
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.datetimeformatting import datetimeformat
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from dotnet.encoding import StringBuilder
else:
    calendartype = _lazy_import(globals(), 'calendartype', 'aspose.words_foss.model.datetimeformatting', 'calendartype')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    datetimeformat = _lazy_import(globals(), 'datetimeformat', 'aspose.words_foss.model.datetimeformatting', 'datetimeformat')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


@overload
def format_date_time(d: datetime.datetime, format: str, /) -> str: ...


@overload
def format_date_time(d: datetime.datetime, format: str, eastAsianLanguageId: int, /) -> str: ...


@overload
def format_date_time(d: datetime.datetime, format: str, eastAsianLanguageId: int, calendarType: CalendarType, /) -> str: ...


def format_date_time(d: datetime.datetime, format: str, eastAsianLanguageId: int = ..., calendarType: CalendarType = ..., /) -> str:
    if eastAsianLanguageId is ...:
        eastAsianLanguageId = 0  # EastAsianLanguageNotSet
    if calendarType is ...:
        calendarType = calendartype.CalendarType.Gregorian
    return datetimeformat.DateTimeFormat.format_date_time(format, d, eastAsianLanguageId, calendarType)


def normalize_to_word(text: str) -> str:
    # Performance optimization.
    if text.find(controlchar.LineFeedChar) == -1:
        return text

    builder = StringBuilder(text)
    builder.replace(controlchar.CrLf, controlchar.Cr)
    builder.replace(controlchar.Lf, controlchar.Cr)
    return builder.to_string()


def normalize_to_word_art(text: str) -> str:
    builder = StringBuilder(text)
    builder.replace(controlchar.CrLf, controlchar.Lf)
    builder.replace(controlchar.Cr, controlchar.Lf)
    return builder.to_string()