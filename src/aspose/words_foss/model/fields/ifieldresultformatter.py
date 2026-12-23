from __future__ import annotations

import datetime
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat


class IFieldResultFormatter(ABC):
    @overload
    def format(self, value: str, format: GeneralFormat, /) -> str: ...
    @overload
    def format(self, value: float, format: GeneralFormat, /) -> str: ...
    @abstractmethod
    def format(self, value: str | float, format: GeneralFormat, /) -> str:
        raise NotImplementedError

    @abstractmethod
    def format_date_time(self, value: datetime.datetime, format: str, calendarType: CalendarType) -> str:
        raise NotImplementedError

    @abstractmethod
    def format_numeric(self, value: float, format: str) -> str:
        raise NotImplementedError