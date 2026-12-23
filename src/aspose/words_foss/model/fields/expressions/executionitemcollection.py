from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem


class ExecutionItemCollection:
    def __init__(self) -> None:
        self.__items: list[IExecutionItem] = []

    def add(self, executionItem: IExecutionItem) -> None:
        self.__items.append(executionItem)

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[IExecutionItem]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[IExecutionItem]:
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> IExecutionItem:
        if not (0 <= index < len(self.__items)):
            raise IndexError(
                "Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')"
            )
        return self.__items[index]