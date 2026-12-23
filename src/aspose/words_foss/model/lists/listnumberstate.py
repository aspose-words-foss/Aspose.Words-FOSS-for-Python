from __future__ import annotations

from typing import overload

from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listnumberoverridesstate import ListNumberOverridesState
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ListNumberOverridesState = _lazy_import(globals(), 'ListNumberOverridesState', 'aspose.words_foss.model.lists.listnumberoverridesstate', 'ListNumberOverridesState')


class ListNumberState:
    @overload
    def __init__(self, list: List, /) -> None: ...
    @overload
    def __init__(self, list: List, level: int, numbers: list[int], /) -> None: ...
    @overload
    def __init__(self, source: ListNumberState, /) -> None: ...
    def __init__(self, list: List | ListNumberState, level: int = ..., numbers: list[int] = ..., /) -> None:
        self.__list = None
        self.__list_def = None
        self.__used_list_i_ds = None
        self.__numbers = None
        self.__number_decrements = None
        self.__number_overrides_state = None
        self.__current_level = 0
        self.__used_levels = 0
        self.__list_num_start_at_level = 0
        self.__locale_id = 0
        if isinstance(list, ListNumberState):
            # private copy constructor, used by snapshot()
            self.__list = list.__list
            self.current_level = list.current_level
            self.locale_id = list.locale_id
            self.__numbers = list.__numbers[:]
            self.__number_decrements = list.__number_decrements[:]
            self.used_levels = list.used_levels
            self.__number_overrides_state = ListNumberOverridesState(self.__numbers, self.__list)
        elif level is ...:
            self.__list_def = list.list_def
            self.__list = list
            self.__used_list_i_ds = HashSetGeneric()
            self.init()
        else:
            self.__list = list
            self.current_level = level
            self.__numbers = numbers
            self.__number_decrements = [0] * list.list_levels.count

    @property
    def current_level(self) -> int:
        return self.__current_level

    @current_level.setter
    def current_level(self, value: int) -> None:
        self.__current_level = value

    @overload
    def get_list_level(self) -> ListLevel: ...
    @overload
    def get_list_level(self, level: int, /) -> ListLevel: ...
    def get_list_level(self, level: int = ..., /) -> ListLevel:
        if level is ...:
            level = self.current_level
        return self.__list.get_list_level_override_aware(level)

    @overload
    def get_number(self) -> int: ...
    @overload
    def get_number(self, level: int, /) -> int: ...
    def get_number(self, level: int = ..., /) -> int:
        if level is ...:
            level = self.current_level
        correct_level = self.__list.list_levels.correct_level(level)
        return self.__numbers[correct_level] - self.__number_decrements[correct_level]

    def get_number_delta_for_missing_labels(self, restartAfterLevel: int, currentLevel: int) -> int:
        # WORDSNET-6402 MS Word applies sequential numeration when level has 'RestartAfter' property explicitly set 'off'
        # or no any levels of this list were used.
        if self.used_levels == 0:
            return 1

        if restartAfterLevel < 0:
            return 0

        for j in range(restartAfterLevel + 1, currentLevel):
            # WORDSNET-24444 Skip counter increment when there is a label with level between "lvlRestart" and current level.
            if bitutil.is_set_int_32(self.used_levels, 1 << j):
                return 0
        return 1

    def get_restart_after_level(self, level: int) -> int:
        return self.__list.list_levels.fetch_list_level(level).restart_after_level

    def increase_decrement(self) -> None:
        self.__number_decrements[self.__list.list_levels.correct_level(self.current_level)] += 1

    @overload
    def init(self, level: int, /) -> None: ...
    @overload
    def init(self) -> None: ...
    def init(self, level: int = ..., /) -> None:
        if level is ...:
            self.current_level = -1
            self.__numbers = [0] * self.__list.list_levels.count
            self.__number_decrements = [0] * self.__list.list_levels.count
            self.used_levels = 0
            self.__number_overrides_state = ListNumberOverridesState(self.__numbers, self.__list)
            for i in range(len(self.__numbers)):
                self.__numbers[i] = self.__list.get_start_at_override_aware(i) - 1
        else:
            previous_level = level - 1
            self.current_level = previous_level
            self.used_levels = previous_level
            self.__number_decrements = [0] * self.__list.list_levels.count

            if self.__numbers is None:
                self.__numbers = [0] * self.__list.list_levels.count
            else:
                for i in range(level, len(self.__numbers)):
                    self.__numbers[i] = 0

            for i in range(level, len(self.__numbers)):
                self.__numbers[i] = self.__list.get_start_at_override_aware(i) - 1

            self.__number_overrides_state = ListNumberOverridesState(self.__numbers, self.__list)

    @property
    def list_def(self) -> ListDef:
        return self.__list_def

    @property
    def list_id(self) -> int:
        return self.__list.list_id

    @property
    def list_num_start_at_level(self) -> int:
        return self.__list_num_start_at_level

    @list_num_start_at_level.setter
    def list_num_start_at_level(self, value: int) -> None:
        self.__list_num_start_at_level = value

    @property
    def locale_id(self) -> int:
        return self.__locale_id

    @locale_id.setter
    def locale_id(self, value: int) -> None:
        self.__locale_id = value

    @overload
    def next_item(self, list: List, newLevel: int, /) -> None: ...
    @overload
    def next_item(self, list: List, newLevel: int, setListNumStartAtLevel: bool, /) -> None: ...
    def next_item(self, list: List, newLevel: int, setListNumStartAtLevel: bool = ..., /) -> None:
        if setListNumStartAtLevel is ...:
            setListNumStartAtLevel = True


        # mUsedListIDs == null and mListDef == null for 'snapshot' ListNumberState, got by Snapshot method,
        # it's immutable object and NextItem operation is not available for it.

        self.__list = list
        newLevel = self.__list.list_levels.correct_level(newLevel)

        # AS If currently processed list has different ListId from previous AND
        # it was not encountered before AND its Start At value is overridden,
        # it's considered as started. It's MS Word behavior.
        if not self.__used_list_i_ds.contains(list.list_id):
            for i in range(newLevel, len(self.__numbers)):
                if list.is_start_at_overridden(i):
                    self.__used_list_i_ds.add(list.list_id)
                    self.__numbers[i] = list.get_start_at_override_aware(i) - 1

        self.__numbers[newLevel] += 1

        # AS For the case when list level has increased by more than one,
        # we need to increment values of skipped levels.
        for i in range(self.current_level + 1, newLevel):
            delta = self.get_number_delta_for_missing_labels(self.get_restart_after_level(i), i)
            self.__numbers[i] += delta

        # WORDSNET-22207 Switch current numbers to new starting value from overridden formatting.
        if self.used_levels != 0 and newLevel != self.current_level and list.overrides.count > 0:
            self.__number_overrides_state.update_numbers(list, self.current_level, newLevel)

        if newLevel < self.current_level:
            for i in range(newLevel + 1, len(self.__numbers)):
                # WORDSNET-16207 It seems Word gets RestartAfterLevel value from ListLevel
                # but not from override settings for a list level.
                if self.get_restart_after_level(i) < newLevel:
                    continue

                formatting_override = ListNumberOverridesState.get_level_override(i, list)
                self.__numbers[i] = (
                    formatting_override.list_level.start_at
                    if formatting_override is not None
                    else list.get_start_at_override_aware(i)
                )
                self.__numbers[i] -= 1

        self.current_level = newLevel
        if setListNumStartAtLevel:
            self.list_num_start_at_level = newLevel

        self.used_levels = bitutil.set_bit(self.used_levels, 1 << newLevel, True)
        self.used_levels = bitutil.truncate_bits(self.used_levels, newLevel + 1)

    @overload
    def set_number(self, value: int, /) -> None: ...
    @overload
    def set_number(self, level: int, value: int, /) -> None: ...
    def set_number(self, value: int, value_2: int = ..., /) -> None:
        if value_2 is ...:
            level = self.current_level
            number = value
        else:
            level = value
            number = value_2
        self.__numbers[self.__list.list_levels.correct_level(level)] = number

    def snapshot(self) -> ListNumberState:
        return ListNumberState(self)

    @property
    def used_levels(self) -> int:
        return self.__used_levels

    @used_levels.setter
    def used_levels(self, value: int) -> None:
        self.__used_levels = value