from __future__ import annotations
import copy
from typing import TYPE_CHECKING, Iterator

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.markup.sdt.sdtlistitem import SdtListItem
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class SdtListItemCollection:
    def __init__(self) -> None:
        self.__last_value_idx: int = -1
        self.__children: list[SdtListItem] = []
        self.__last_item_value: str = None
        self.__parent_sdt: "StructuredDocumentTag" = None

    def add(self, item: SdtListItem) -> None:
        self.__children.append(item)

    def clear(self) -> None:
        self.__children.clear()
        self.selected_value = None
        self.update_parent_content()

    def clone(self) -> "SdtListItemCollection":
        lhs = copy.copy(self)
        lhs.__children = []
        for item_idx in range(len(self.__children)):
            lhs.add(self[item_idx].clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__children)

    def get_enumerator(self) -> Iterator[SdtListItem]:
        return iter(self.__children)

    def __iter__(self) -> Iterator[SdtListItem]:
        return iter(self.get_enumerator())

    def index_of_item_value(self, value: str) -> int:
        for i in range(self.count):
            if self[i].value == value:
                return i
        return -1

    @property
    def last_item_value(self) -> str:
        return self.__last_item_value

    @last_item_value.setter
    def last_item_value(self, value: str) -> None:
        self.__last_item_value = value
        self.update_parent_content()

    def remove_at(self, index: int) -> None:
        previous = None if self.selected_index == index else self.selected_value
        if not (0 <= index < len(self.__children)):
            raise ArgumentOutOfRangeException("index")
        del self.__children[index]
        self.set_selected_value_internal(previous)
        self.update_parent_content()

    @property
    def selected_index(self) -> int:
        return self.__last_value_idx

    @property
    def selected_value(self) -> SdtListItem:
        if self.__last_value_idx != -1:
            return self[self.__last_value_idx]
        return None

    @selected_value.setter
    def selected_value(self, value: SdtListItem) -> None:
        self.set_selected_value_internal(value)

        # WORDSNET-21505 Do not update parent control if display text is not actually changed.
        if (self.__parent_sdt is None
                or self.selected_value is None
                or self.__parent_sdt.content_value != self.selected_value.display_text):
            self.update_parent_content()

    def set_parent_sdt(self, parentSdt: "StructuredDocumentTag") -> None:
        self.__parent_sdt = parentSdt

    def set_selected_value_internal(self, item: SdtListItem) -> None:
        if item is None:
            self.__last_value_idx = -1
        elif item in self.__children:
            self.__last_value_idx = self.__children.index(item)
        else:
            raise ArgumentException("Can not find such LastValue in this collection.")

    def update_parent_content(self) -> None:
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        sdtcontentupdater.update_non_bound_data_content(self.__parent_sdt)

    def __getitem__(self, index: int) -> SdtListItem:
        if not (0 <= index < len(self.__children)):
            raise ArgumentOutOfRangeException("index")
        return self.__children[index]