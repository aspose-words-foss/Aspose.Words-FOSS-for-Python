from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss import sector
    from aspose.foundation.ss.direntry import DirEntry
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')
    DirEntry = _lazy_import(globals(), 'DirEntry', 'aspose.foundation.ss.direntry', 'DirEntry')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class DirEntryCollection:
    def __init__(self) -> None:
        self.__items: list[DirEntry] = []

    def add(self, dirEntry: DirEntry) -> None:
        self.__items.append(dirEntry)

    @property
    def count(self) -> int:
        return len(self.__items)

    def find_entry_in_siblings(self, entry: DirEntry, name: str, visitedEntries: SortedIntegerListGeneric[bool]) -> DirEntry:
        if entry.Name == name:
            return entry

        left = self.get_safe(entry, entry.LeftSib)
        if (left is not None) and not visitedEntries.contains_key(int(entry.LeftSib)):
            visitedEntries.add(int(entry.LeftSib), False)
            result = self.find_entry_in_siblings(left, name, visitedEntries)
            if result is not None:
                return result

        right = self.get_safe(entry, entry.RightSib)
        if (right is not None) and not visitedEntries.contains_key(int(entry.RightSib)):
            visitedEntries.add(int(entry.RightSib), False)
            result = self.find_entry_in_siblings(right, name, visitedEntries)
            if result is not None:
                return result

        return None

    def get_entry_in_root(self, name: str) -> DirEntry:
        child = self.get_safe(self[0], self[0].Child)
        return self.find_entry_in_siblings(child, name, SortedIntegerListGeneric())

    def get_safe(self, parentEntry: DirEntry, childIndex: int) -> DirEntry:
        if (childIndex != DirEntry.NoStream) and (childIndex < len(self.__items)) and (parentEntry is not self[childIndex]):
            return self[childIndex]
        else:
            return None

    def to_memory_stream(self) -> MemoryStream:
        stream = MemoryStream()
        writer = BinaryWriter(stream, Encoding.unicode)

        for i in range(len(self.__items)):
            self[i].write(writer)

        # Pad with empty dir entries to the sector boundary.
        empty_dir_entry = DirEntry()
        while stream.length % sector.SectorSize != 0:
            empty_dir_entry.write(writer)

        return stream

    def __getitem__(self, index: int) -> DirEntry:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__items[index]

    def __setitem__(self, index: int, value: DirEntry) -> None:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
        self.__items[index] = value