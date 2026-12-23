from __future__ import annotations
from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompdecodercontext import LzCompDecoderContext
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
    from aspose.foundation.fonts.embeddedopentype.lzcomp.hashnode import HashNode
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
else:
    HashNode = _lazy_import(globals(), 'HashNode', 'aspose.foundation.fonts.embeddedopentype.lzcomp.hashnode', 'HashNode')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class LzCompEncoderContext(LzCompDecoderContext):
    MaxCopyDistance: int = 0x7FFFFFFF

    def __init__(self, data: list[int], writer: BitBinaryWriter) -> None:
        super().__init__(len(data), writer)
        self.__hash_table: IntToObjDictionary[HashNode] = IntToObjDictionary()
        # One array holds the pre-load data followed by the input.
        self.__data: list[int] = [0] * (self.PreLoadDataSize + len(data))
        for i, value in enumerate(self.pre_load_data):
            self.__data[i] = value
        for i, value in enumerate(data):
            self.__data[self.PreLoadDataSize + i] = value
        for i in range(1, self.PreLoadDataSize):
            self.update_hash_table(i)

    def calc_length(self, startIndex1: int, startIndex2: int, maxLength: int) -> int:
        data = self.__data
        limit = len(data)
        length = 0
        while length < maxLength:
            if not (0 <= startIndex1 < limit and 0 <= startIndex2 < limit):
                raise IndexError("Index was outside the bounds of the array.")
            if data[startIndex1] != data[startIndex2]:
                break
            startIndex1 += 1
            startIndex2 += 1
            length += 1
        return length

    def clear_hash(self, symbol: int, prevHashNode: HashNode, curHashNode: HashNode) -> None:
        if self.hash_table[symbol] is curHashNode:
            self.hash_table.remove(symbol)
        elif prevHashNode is not None:
            prevHashNode.next = None

        curNode = curHashNode
        while curNode is not None:
            prevNode = curNode
            curNode = curNode.next
            prevNode.next = None

    def get_symbol(self, index: int) -> int:
        if not 0 <= index < len(self.__data):
            raise IndexError("Index was outside the bounds of the array.")
        return self.__data[index]

    def get_two_bytes_symbol(self, index: int) -> int:
        if not (0 <= index and index + 1 < len(self.__data)):
            raise IndexError("Index was outside the bounds of the array.")
        symbol = self.__data[index]
        symbol = symbol << 8
        symbol = symbol | self.__data[index + 1]
        return symbol

    @property
    def hash_table(self) -> IntToObjDictionary[HashNode]:
        return self.__hash_table

    def update_hash_table(self, index: int) -> None:
        if index < 1:
            return
        if index >= len(self.__data):
            raise IndexError("Index was outside the bounds of the array.")
        curByte = self.__data[index]
        prevByte = self.__data[index - 1]
        pos = (prevByte << 8) | curByte
        hNode = HashNode(index - 1, self.hash_table[pos])
        self.hash_table[pos] = hNode