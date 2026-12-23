from __future__ import annotations

import re

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class LevelRange:
    MinLevel: int = 1
    MaxLevel: int = 9
    MaxRange: LevelRange
    EmptyRange: LevelRange
    InvalidLevel: int = -1
    __min_level_group: int = 1
    __max_level_group: int = 2
    __range_regex: re.Pattern[str] = re.compile(r"\A\D*(\d)\D+(\d)\D*\Z")
    ParsingErrorMessage: str = "Error! Not a valid heading level range."

    def __init__(self, min: int, max: int) -> None:
        self.__min = min
        self.__max = max

    def is_in_range(self, level: int) -> bool:
        return (level >= self.__min) and (level <= self.__max)

    @staticmethod
    def is_level_valid(level: int) -> bool:
        return (level >= LevelRange.MinLevel) and (level <= LevelRange.MaxLevel)

    @property
    def max(self) -> int:
        return self.__max

    @property
    def min(self) -> int:
        return self.__min

    @staticmethod
    def try_parse(text: str) -> LevelRange:
        if not stringutil.has_chars(text):
            return None

        match = LevelRange.__range_regex.search(text)
        if match is None:
            return None

        min_level = formatterpal.parse_int(match.group(LevelRange.__min_level_group))
        max_level = formatterpal.parse_int(match.group(LevelRange.__max_level_group))

        # Invalid range?
        if min_level > max_level:
            return None

        # Invalid level?
        if not LevelRange.is_level_valid(min_level) or not LevelRange.is_level_valid(max_level):
            return None

        return LevelRange(min_level, max_level)


LevelRange.MaxRange = LevelRange(LevelRange.MinLevel, LevelRange.MaxLevel)
LevelRange.EmptyRange = LevelRange(LevelRange.MaxLevel, LevelRange.MinLevel)