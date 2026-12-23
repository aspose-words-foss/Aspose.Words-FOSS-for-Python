from __future__ import annotations
import collections

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.iexecutionitem import IExecutionItem


class ExecutionQueue:
    def __init__(self) -> None:
        self.__queue: collections.deque[IExecutionItem] = collections.deque()

    @property
    def count(self) -> int:
        return len(self.__queue)

    def dequeue(self) -> IExecutionItem:
        return self.__queue.popleft()

    def enqueue(self, item: IExecutionItem) -> None:
        self.__queue.append(item)