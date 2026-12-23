from __future__ import annotations
from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.nodes.node import Node
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class NodeIndex(SortedIntegerListGeneric):
    def replace(self, key: int, newKey: int, value: Node) -> None:
        index = self.index_of_key(key)

        if index == -1:
            raise ArgumentOutOfRangeException("key")

        # Previous key must be less than new key.
        if index > 0 and self.keys[index - 1] >= newKey:
            raise ArgumentOutOfRangeException("newKey")

        # Next key must be greater than new key.
        if index < self.count - 1 and self.keys[index + 1] <= newKey:
            raise ArgumentOutOfRangeException("newKey")

        self.keys[index] = newKey
        self.values[index] = value

    def shift(self, key: int, len: int) -> None:
        index = self.index_of_key(key)

        if index != -1:
            for i in range(index, self.count):
                self.keys[i] += len