from __future__ import annotations

import datetime
import re
from typing import overload

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import wordutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import DateTimeFormatting
    from aspose.words_foss.model.fields.ifieldresultformatter import IFieldResultFormatter
else:
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CalendarType = _lazy_import(globals(), 'CalendarType', 'aspose.words_foss.model.datetimeformatting.calendartype', 'CalendarType')
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')


class DateTimeConstant(Constant):
    __date_time_regex: re.Pattern[str] = re.compile(
        r"\d+[\./]\d+[\./]\d+(?:\s+\d+[\.:]\d+(?:[\.:]\d+)?(\s+(?:am|pm))?)?",
        re.IGNORECASE,
    )

    @overload
    def __init__(self, value: datetime.datetime, /) -> None: ...

    @overload
    def __init__(self, value: datetime.datetime, calendarType: CalendarType, /) -> None: ...

    def __init__(self, value: datetime.datetime, calendarType: CalendarType = ..., /) -> None:
        super().__init__()
        if calendarType is ...:
            calendarType = CalendarType.Gregorian
        self.__value: datetime.datetime = value
        self.__calendar_type: CalendarType = calendarType

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.DateTime

    @staticmethod
    def get_match_without_ap_mp_designator(match: re.Match[str]) -> str:
        group_value = match.group(1)
        if group_value is None:
            return None

        match_value = match.group(0)
        return match_value[: len(match_value) - len(group_value)]

    @staticmethod
    def try_extract_date_time(value: str) -> datetime.datetime:
        matches = list(DateTimeConstant.__date_time_regex.finditer(value))

        for match in reversed(matches):
            result = DateTimeConstant.try_parse_date_time_invariant(match.group(0))
            if result != datetime.datetime.min:
                return result

            match_without_ap_mp_designator = DateTimeConstant.get_match_without_ap_mp_designator(match)
            if match_without_ap_mp_designator is None:
                result = datetime.datetime.min
            else:
                result = formatterpal.try_parse_date_time_invariant(match_without_ap_mp_designator)
            if result != datetime.datetime.min:
                return result

        return datetime.datetime.min

    def try_format_date_time(self, format: str, eastAsianLanguageId: int, resultFormatter: IFieldResultFormatter) -> str:

        formatted_result = None
        if resultFormatter is not None:
            formatted_result = resultFormatter.format_date_time(self.__value, format, self.__calendar_type)

        if formatted_result is not None:
            return formatted_result
        return wordutil.format_date_time(self.__value, format, eastAsianLanguageId, self.__calendar_type)

    @staticmethod
    def try_parse(value: str) -> DateTimeConstant:
        value_date_time = formatterpal.try_parse_date_time_invariant(value)

        if value_date_time == datetime.datetime.min:
            value_date_time = DateTimeConstant.try_extract_date_time(value)

        if value_date_time != datetime.datetime.min:
            return DateTimeConstant(value_date_time)
        return None

    @staticmethod
    def try_parse_date_time_invariant(value: str) -> datetime.datetime:
        if not value:
            return datetime.datetime.min
        return formatterpal.try_parse_date_time_invariant(value)

    @property
    def value_string(self) -> str:
        return DateTimeFormatting.format(self.__value, "G", CultureInfo.current_culture)