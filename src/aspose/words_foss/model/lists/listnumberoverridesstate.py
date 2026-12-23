from __future__ import annotations
from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class ListNumberOverridesState:
    def __init__(self, numbers: list[int], list: List) -> None:
        self.__numbers: list[int] = numbers
        self.__initial_level: int = -1
        self.__min_level_with_recalc_start_at: int = list.list_levels.count

    @staticmethod
    def get_level_override(level: int, list: List) -> ListLevelOverride:
        # DS: Skip for a while cases when both "StartOverride" and "StartAt" is specified  in overrides.
        return list.get_formatting_override(level) if not list.is_start_at_overridden(level) else None

    def update_numbers(self, list: List, prevLevel: int, newLevel: int) -> None:

        if self.__initial_level < 0:
            self.__initial_level = prevLevel

        start_level = newLevel if newLevel < prevLevel else prevLevel + 1
        if (self.__min_level_with_recalc_start_at > start_level) and (start_level != self.__initial_level):
            for i in range(start_level, self.__min_level_with_recalc_start_at):
                formatting_override = ListNumberOverridesState.get_level_override(i, list)
                if formatting_override is None:
                    continue
                if not (0 <= i < len(self.__numbers)):
                    raise IndexOutOfRangeException()
                used_lines = self.__numbers[i] - list.get_start_at_override_aware(i)
                self.__numbers[i] = formatting_override.list_level.start_at + used_lines

            self.__min_level_with_recalc_start_at = start_level