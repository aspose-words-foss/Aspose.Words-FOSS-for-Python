from __future__ import annotations

import threading

from aspose.foundation.common.strings.ichar import IChar


class SystemCharAdapter(IChar):
    __cache: dict[str, SystemCharAdapter] = {}
    __lock: threading.RLock = threading.RLock()

    def __init__(self, value: str) -> None:
        self.__value = value

    @staticmethod
    def create(value: str) -> SystemCharAdapter:
        with SystemCharAdapter.__lock:
            result = SystemCharAdapter.__cache.get(value)
            if result is None:
                result = SystemCharAdapter(value)
                SystemCharAdapter.__cache[value] = result
            return result

    def to_lower(self) -> IChar:
        return self.to_lower_internal()

    def to_lower_internal(self) -> SystemCharAdapter:
        # one char in, one char out: a case mapping of two chars keeps the char
        lowered = self.__value.lower()
        return SystemCharAdapter(lowered if len(lowered) == 1 else self.__value)

    def to_system_char(self) -> str:
        return self.__value

    def to_upper(self) -> IChar:
        return self.to_upper_internal()

    def to_upper_internal(self) -> SystemCharAdapter:
        # one char in, one char out: a case mapping of two chars keeps the char
        upper = self.__value.upper()
        return SystemCharAdapter(upper if len(upper) == 1 else self.__value)

    @property
    def value(self) -> str:
        return self.__value