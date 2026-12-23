from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class CmapSubtable:
    def __init__(self, platformId: int, encodingId: int, language: int, charMap: SortedIntegerListGeneric[int]) -> None:
        self.__platform_id: int = platformId
        self.__encoding_id: int = encodingId
        self.__char_map: SortedIntegerListGeneric[int] = charMap
        self.__language: int = language

    @property
    def char_map(self) -> SortedIntegerListGeneric[int]:
        return self.__char_map

    @property
    def encoding_id(self) -> int:
        return self.__encoding_id

    @property
    def language(self) -> int:
        return self.__language

    @property
    def platform_id(self) -> int:
        return self.__platform_id

    def write(self, writer: BigEndianBinaryWriter) -> None:
        raise NotImplementedError

    def write_to_bytes(self) -> list[int]:
        with MemoryStream() as stream:
            writer = BigEndianBinaryWriter(stream)
            self.write(writer)
            return stream.to_array()