from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class HyphenationOptions:
    ConsecutiveHyphenLimitDefault: int = 0
    HyphenationZoneDefault: int = 360
    HyphenateCapsDefault: bool = True

    def __init__(self) -> None:
        self.__auto_hyphenation: bool = False
        self.__consecutive_hyphen_limit: int = HyphenationOptions.ConsecutiveHyphenLimitDefault
        self.__hyphenation_zone: int = HyphenationOptions.HyphenationZoneDefault
        self.__hyphenate_caps: bool = HyphenationOptions.HyphenateCapsDefault

    @property
    def auto_hyphenation(self) -> bool:
        return self.__auto_hyphenation

    @auto_hyphenation.setter
    def auto_hyphenation(self, value: bool) -> None:
        self.__auto_hyphenation = value

    def clone(self) -> HyphenationOptions:
        return copy.copy(self)

    @property
    def consecutive_hyphen_limit(self) -> int:
        return self.__consecutive_hyphen_limit

    @consecutive_hyphen_limit.setter
    def consecutive_hyphen_limit(self, value: int) -> None:
        if not HyphenationOptions.is_valid_consecutive_hyphen_limit(value):
            raise ArgumentOutOfRangeException("value")
        self.__consecutive_hyphen_limit = value

    @property
    def hyphenate_caps(self) -> bool:
        return self.__hyphenate_caps

    @hyphenate_caps.setter
    def hyphenate_caps(self, value: bool) -> None:
        self.__hyphenate_caps = value

    @property
    def hyphenation_zone(self) -> int:
        return self.__hyphenation_zone

    @hyphenation_zone.setter
    def hyphenation_zone(self, value: int) -> None:
        if not HyphenationOptions.is_valid_hyphenation_zone(value):
            raise ArgumentOutOfRangeException("value")
        self.__hyphenation_zone = value

    @staticmethod
    def is_valid_consecutive_hyphen_limit(value: int) -> bool:
        return (value >= 0) and (value <= 32767)

    @staticmethod
    def is_valid_hyphenation_zone(value: int) -> bool:
        return (value > 0) and (value <= 31680)

    def set_consecutive_hyphen_limit_safe(self, value: int) -> None:
        self.__consecutive_hyphen_limit = value

    def set_hyphenation_zone_safe(self, value: int) -> None:
        self.__hyphenation_zone = value