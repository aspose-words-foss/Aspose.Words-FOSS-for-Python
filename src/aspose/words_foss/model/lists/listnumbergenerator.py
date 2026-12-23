from __future__ import annotations
from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    ListNumberState = _lazy_import(globals(), 'ListNumberState', 'aspose.words_foss.model.lists.listnumberstate', 'ListNumberState')


class ListNumberGenerator:
    def __init__(self) -> None:
        self.__list_number_states: IntToObjDictionary[ListNumberState] = IntToObjDictionary()

    def get_current_list_number_state(self, list: List) -> ListNumberState:
        state = self.__list_number_states[list.list_def_id]
        if state is None:
            # A new list has started, create and initialize the numbers of the list.
            state = ListNumberState(list)
            self.__list_number_states[list.list_def_id] = state

        return state

    def get_next_list_number_state(self, list: List, listLevel: int) -> ListNumberState:
        state = self.get_current_list_number_state(list)

        # The numbering for this list is already under way, just select the next item.
        state.next_item(list, listLevel)
        return state

    def restart(self, listId: int, level: int) -> None:
        for state in self.__list_number_states.values:
            if state.list_id == listId:
                if state.list_def.is_restart_at_each_section:
                    state.init(level)