from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil


class CounterNameValuePair:
    def __init__(self, counterName: str, value: int) -> None:
        self.__counter_name: str = counterName
        self.__value: int = value

    @property
    def counter_name(self) -> str:
        return self.__counter_name

    @property
    def value(self) -> int:
        return self.__value