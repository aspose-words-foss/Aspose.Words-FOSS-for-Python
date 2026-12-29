from __future__ import annotations

import os
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss import fatentrytype
    from aspose.foundation.base import mathutil
    from aspose.foundation.ss import sector
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.direntry import DirEntry
    from aspose.foundation.ss.direntrycollection import DirEntryCollection
    from aspose.foundation.ss.direntrytype import DirEntryType
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.ss.fat import Fat
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.ss.header import Header
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.foundation.ss.sectcollection import SectCollection
else:
    fatentrytype = _lazy_import(globals(), 'fatentrytype', 'aspose.foundation.ss', 'fatentrytype')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    sector = _lazy_import(globals(), 'sector', 'aspose.foundation.ss', 'sector')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    DirEntry = _lazy_import(globals(), 'DirEntry', 'aspose.foundation.ss.direntry', 'DirEntry')
    DirEntryCollection = _lazy_import(globals(), 'DirEntryCollection', 'aspose.foundation.ss.direntrycollection', 'DirEntryCollection')
    DirEntryType = _lazy_import(globals(), 'DirEntryType', 'aspose.foundation.ss.direntrytype', 'DirEntryType')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Fat = _lazy_import(globals(), 'Fat', 'aspose.foundation.ss.fat', 'Fat')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    Header = _lazy_import(globals(), 'Header', 'aspose.foundation.ss.header', 'Header')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    SectCollection = _lazy_import(globals(), 'SectCollection', 'aspose.foundation.ss.sectcollection', 'SectCollection')


def _int32(value: int) -> int:
    return ((int(value) + 2**31) & 0xFFFFFFFF) - 2**31


class FileSystem:
    __structured_storage_signature: list[int] = [0xD0, 0xCF, 0x11, 0xE0]

    @overload
    def __init__(self, root: MemoryStorage, /) -> None: ...
    @overload
    def __init__(self, clsid: str, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    def __init__(self, root: MemoryStorage | str | typing.IO[bytes], /) -> None:
        self.__file_system_stream: typing.IO[bytes] = None
        self.__header: Header = None
        self.__fat: Fat = None
        self.__mini_fat: SectCollection = None
        self.__dir_entries: DirEntryCollection = None
        self.__mini_stream: MemoryStream = None
        self.__root: MemoryStorage = None
        if isinstance(root, MemoryStorage):
            self.__root = root
        elif isinstance(root, str):
            if os.path.isfile(root):
                with File.open_read(root) as stream:
                    self.load(stream)
                    self.read_data()
            else:
                self.__root = MemoryStorage(root)
        else:
            self.load(root)

    def check_zero_fat(self) -> None:
        entries_to_check = 10
        max_i = min(entries_to_check, self.__fat.count)
        for i in range(max_i):
            if self.__fat[i] != 0:
                return
        raise InvalidOperationException(
            "The FAT in the structured storage document seems to be corrupted.")

    def contains_in_root_storage(self, name: str) -> bool:
        return self.__dir_entries.get_entry_in_root(name) is not None

    @property
    def fat(self) -> Fat:
        return self.__fat

    @overload
    @staticmethod
    def is_structured_storage(stream: typing.IO[bytes], /) -> bool: ...
    @overload
    @staticmethod
    def is_structured_storage(data: list[int], bytesRead: int, /) -> bool: ...
    @staticmethod
    def is_structured_storage(stream: typing.IO[bytes] | list[int], bytesRead: int = ..., /) -> bool:
        if bytesRead is ...:
            save_pos = stream.tell()
            data = [0, 0, 0, 0]
            bytes_read = streams.read(stream, data, 0, 4)
            stream.seek(save_pos)
            return FileSystem.is_structured_storage(data, bytes_read)
        data = stream
        sig = FileSystem.__structured_storage_signature
        return (bytesRead >= len(sig)
                and data[0] == sig[0]
                and data[1] == sig[1]
                and data[2] == sig[2]
                and data[3] == sig[3])

    def load(self, stream: typing.IO[bytes]) -> None:
        self.__file_system_stream = stream
        self.__file_system_stream.seek(0)

        self.__header = Header(BinaryReader(self.__file_system_stream, Encoding.unicode))
        self.__fat = Fat(self.__file_system_stream, self.__header)
        self.__fat.read()
        self.check_zero_fat()

        self.__mini_fat = SectCollection(
            self.read_stream(self.__header.SectMiniFatStart,
                             self.__header.mini_fat_length,
                             self.__header.mini_fat_length,
                             True))
        self.read_directory()

    @overload
    def read_data(self) -> None: ...
    @overload
    def read_data(self, dirEntry: DirEntry, parent: MemoryStorage, /) -> None: ...
    def read_data(self, dirEntry: DirEntry = ..., parent: MemoryStorage = ..., /) -> None:
        if dirEntry is ...:
            self.read_data(self.__dir_entries[0], None)
            return

        # WORDSNET-1045 Document hangs up Aspose.Words when opened.
        # Lets allow reading structured storage files with circular references in the directory
        # because this is what MS Word allows to do.
        if dirEntry.IsRead:
            return
        else:
            dirEntry.IsRead = True

        entry_type = dirEntry.EntryType
        if entry_type == DirEntryType.Root or entry_type == DirEntryType.Storage:
            storage = MemoryStorage(dirEntry.Clsid)
            # WORDSNET-11915 Prevent reading Root Entry more than once while reading corrupted files.
            if entry_type == DirEntryType.Root and self.__root is None:
                self.__root = storage
            else:
                parent.add(dirEntry.Name, storage)

            # Recursion. Read all children if they are present.
            child = self.__dir_entries.get_safe(dirEntry, dirEntry.Child)
            if child is not None:
                self.read_data(child, storage)
        elif entry_type == DirEntryType.Stream:
            # WORDSNET-22534 Resilience for invalid entry.
            if _int32(dirEntry.Size) >= 0:
                parent.add(
                    dirEntry.Name,
                    self.read_stream(dirEntry.SectStart,
                                     _int32(dirEntry.Size),
                                     _int32(dirEntry.Size),
                                     False))
        elif entry_type == DirEntryType.Invalid:
            # This seems to be all zeroes, skip such entries.
            return
        else:
            raise InvalidOperationException(
                "Unknown type of directory entry in the structured storage.")

        # Read all siblings from left and right completely and add them to the current parent storage.
        left = self.__dir_entries.get_safe(dirEntry, dirEntry.LeftSib)
        if left is not None:
            self.read_data(left, parent)

        right = self.__dir_entries.get_safe(dirEntry, dirEntry.RightSib)
        if right is not None:
            self.read_data(right, parent)

    def read_directory(self) -> None:

        self.__dir_entries = DirEntryCollection()
        reader = BinaryReader(self.__file_system_stream, Encoding.unicode)
        dir_entries_per_sector = sector.SectorSize // DirEntry.StructureSize

        # Walk the FAT to go through all directory entries.
        sect = self.__header.SectDirStart

        sect_read = HashSetGeneric()
        while sect != fatentrytype.EndOfChain:
            self.__file_system_stream.seek(sector.sector_to_offset(sect, True))

            for i in range(dir_entries_per_sector):
                self.__dir_entries.add(DirEntry(reader))

            sect_read.add(sect)

            # Get the next sector of the directory entry.
            sect = self.__fat[sect]

            # Verify FAT has no cycles.
            if sect_read.contains(sect):
                # WARN.
                raise InvalidOperationException(
                    "The structured storage file seems to be corrupt. FAT contains cycles.")

    def read_one_sector_from_stream_in_root_storage(self, streamName: str) -> MemoryStream:
        dir_entry = self.__dir_entries.get_entry_in_root(streamName)
        if dir_entry is None:
            raise InvalidOperationException(f"Cannot find directory entry {streamName}.")

        return self.read_stream(dir_entry.SectStart,
                                _int32(dir_entry.Size),
                                sector.SectorSize,
                                False)

    def read_stream(self, sectStart: int, streamLength: int, lengthToRead: int, isForceFat: bool) -> MemoryStream:
        length_to_read = min(streamLength, lengthToRead)

        # A negative length is refused here, as before.
        dst_stream = MemoryStream(min(length_to_read, 0))

        # Select main or mini fat structures.
        is_fat = isForceFat or self.__header.is_big_enough_for_fat(streamLength)

        if not is_fat:
            # Read mini stream if present and not loaded.
            root_entry = self.__dir_entries[0]
            if root_entry.SectStart != DirEntry.NoStream and self.__mini_stream is None:
                self.__mini_stream = self.read_stream(root_entry.SectStart,
                                                      _int32(root_entry.Size),
                                                      _int32(root_entry.Size),
                                                      True)

            # RK Resiliency. Reading from mini stream is requested, but mini fat or mini stream is
            # missing, therefore return without reading.
            if self.__header.mini_fat_length == 0 or self.__mini_stream is None:
                return dst_stream

        fat = self.__fat if is_fat else self.__mini_fat
        src_stream = self.__file_system_stream if is_fat else self.__mini_stream
        sector_size = sector.SectorSize if is_fat else sector.MiniSectorSize

        # why: the claimed length only ends the reading; memory grows with the sectors of the chain.
        data = bytearray()
        sectors_read = 0

        # Maintain srcPos to avoid unnecessary seeks when sectors are continuous to speed up reading.
        src_pos = src_stream.tell()

        # Walk the fat and read all sectors of the stream.
        sect = sectStart

        # WORDSNET-5326 Missed EndOfChain marker in FAT (FreeSect occurred instead) but it seems OK for Word so we should do the same.
        while sect != fatentrytype.EndOfChain and sect != fatentrytype.FreeSect:
            new_src_pos = sector.sector_to_offset(sect, is_fat)
            if src_pos != new_src_pos:
                # WORDSNET-20574 Offset beyond the stream.
                if new_src_pos > streams.length(src_stream):
                    break

                src_stream.seek(new_src_pos)
                src_pos = new_src_pos

            bytes_remaining = length_to_read - len(data)

            # Normally this is not needed because loop terminated at the end of chain marker.
            # However I've seen an invalid document that has no end marker.
            if bytes_remaining == 0:
                break

            # why: a chain longer than its table is a cycle and would repeat the same sectors up to the claimed length.
            if sectors_read > fat.count:
                break
            sectors_read += 1

            bytes_to_read = min(sector_size, bytes_remaining)
            sector_data = bytearray(bytes_to_read)
            bytes_read = streams.read(src_stream, sector_data, 0, bytes_to_read)

            # This should not happen, but this does happen.
            # For example in defect 1049 there are 511 bytes instead of 512 at the end of the file.
            if bytes_read != bytes_to_read:
                pass

            # WORDSNET-1049 penning document in Aspose.Words fails with 'Object reference not set to an instance of an object.' exception.
            # Used to add number of bytes read, but should add number of bytes that we intended to read.
            # The file was shorter by 1 byte than expected.
            data += sector_data
            src_pos += bytes_to_read

            # WORDSNET-16071 attached document with corrupted stream throws exception in AW.
            # Word reads file well so we should stop reading failed stream
            # and fail (or not - in case the stream is not used) somewhere else
            if sect >= fat.count:
                break

            sect = fat[sect]

        # The capacity is the exact length: callers take the whole buffer.
        dst_stream.capacity = len(data)
        dst_stream.write(data)
        dst_stream.position = 0
        return dst_stream

    @property
    def root(self) -> MemoryStorage:
        # RK This is delay reading introduced for detecting DOC file format without loading all data.
        if self.__root is None:
            self.read_data()

        return self.__root

    @overload
    def save(self, fileName: str, /) -> None: ...
    @overload
    def save(self, stream: typing.IO[bytes], /) -> None: ...
    def save(self, fileName: str | typing.IO[bytes], /) -> None:
        if isinstance(fileName, str):
            with File.create(fileName) as stream:
                self.save(stream)
            return

        stream = fileName
        if stream is not None and not stream.seekable():
            self.save_to_non_seek_stream(stream)
        else:
            self.save_core(stream)

    def save_core(self, stream: typing.IO[bytes]) -> None:
        self.__file_system_stream = stream
        # Reserve space for the header
        self.__file_system_stream.seek(sector.SectorSize)

        # Create control structures.
        self.__header = Header()
        self.__fat = Fat(self.__file_system_stream, self.__header)
        self.__mini_fat = SectCollection()
        self.__mini_stream = MemoryStream()

        # Build flat dirEntries from the storage tree and at the same time write streams and update fats.
        self.__dir_entries = DirEntryCollection()
        self.write_storage(self.__root, None)

        # Write mini stream and minifat. Its start is recorded in the root directory entry.
        if streams.length(self.__mini_stream) > 0:
            mini_start, _mini_count = self.__write_stream_sectors(self.__mini_stream, True)
            self.__dir_entries[0].SectStart = mini_start
            self.__dir_entries[0].Size = streams.length(self.__mini_stream)

            mini_fat_start, csect_mini_fat = self.__write_stream_sectors(
                self.__mini_fat.to_memory_stream(), True)
            self.__header.SectMiniFatStart = mini_fat_start
            self.__header.CsectMiniFat = csect_mini_fat
        else:
            self.__header.SectMiniFatStart = fatentrytype.EndOfChain

        # Write directory.
        self.__header.SectDirStart = self.write_stream(self.__dir_entries.to_memory_stream(), True)

        self.__fat.write()

        # Finally write the header
        self.__file_system_stream.seek(0)
        self.__header.write(BinaryWriter(self.__file_system_stream, Encoding.unicode))

        self.__file_system_stream.seek(streams.length(self.__file_system_stream))

    def save_to_non_seek_stream(self, stream: typing.IO[bytes]) -> None:
        with MemoryStream() as mem_stream:
            # WORDSNET-21179 Use a temporary stream to be able to write to the NonSeekStream.
            self.save_core(mem_stream)
            mem_stream.seek(0)
            streamutil.copy_stream(mem_stream, stream)

    @staticmethod
    def structured_storage_signature() -> list[int]:
        return FileSystem.__structured_storage_signature

    def write_storage(self, storage: MemoryStorage, storageEntry: DirEntry) -> None:
        # Create root storage when given a null directory entry.
        if storageEntry is None:
            storageEntry = DirEntry("Root Entry", True, storage.clsid)
            self.__dir_entries.add(storageEntry)

        # Set the pointer to the first child if there is at least one child.
        if storage.count > 0:
            storageEntry.Child = self.__dir_entries.count

        # Write the children.
        for i in range(storage.count):
            item_name = storage.get_key(i)
            item = storage.get_by_index(i)

            if isinstance(item, MemoryStorage):
                # Create directory entry and write a child storage.
                child_entry = DirEntry(item_name, False, item.clsid)
                self.__dir_entries.add(child_entry)
                self.write_storage(item, child_entry)
            elif item is not None and hasattr(item, "read"):
                # Create a directory entry and write a child stream.
                child_entry = DirEntry(item_name, DirEntryType.Stream, streams.length(item))
                self.__dir_entries.add(child_entry)
                child_entry.SectStart = self.write_stream(item, False)
            else:
                raise InvalidOperationException("Unknown object in memory storage.")

            # If this is not the last child, set its right sibling to next item.
            if i < storage.count - 1:
                child_entry.RightSib = self.__dir_entries.count

    def __write_stream_sectors(self, srcStream: typing.IO[bytes], isForceFat: bool) -> tuple[int, int]:
        if streams.length(srcStream) == 0:
            return (fatentrytype.EndOfChain, 0)

        # Select fat or mini fat structures to use.
        is_fat = self.__header.is_big_enough_for_fat(streams.length(srcStream)) or isForceFat
        fat = self.__fat if is_fat else self.__mini_fat
        dst_stream = self.__file_system_stream if is_fat else self.__mini_stream
        sector_size = sector.SectorSize if is_fat else sector.MiniSectorSize

        # Remember start sector and write the stream.
        sect_start = sector.offset_to_sector(dst_stream.tell(), is_fat)
        srcStream.seek(0)
        streamutil.copy_stream(srcStream, dst_stream)

        # Pad to sector size.
        streamutil.seek_to_next_page(dst_stream, sector_size)

        # Update fat to include all sectors used by the stream.
        sector_count = mathutil.div_up(streams.length(srcStream), sector_size)
        # Start from 1 because first entry in the chain is known from the directory entry.
        for i in range(1, sector_count):
            fat.add(sect_start + i)
        fat.add(fatentrytype.EndOfChain)

        return (sect_start, sector_count)

    @overload
    def write_stream(self, srcStream: typing.IO[bytes], isForceFat: bool, /) -> tuple[int, int]: ...
    @overload
    def write_stream(self, srcStream: typing.IO[bytes], isForceFat: bool, /) -> int: ...
    def write_stream(self, srcStream: typing.IO[bytes], isForceFat: bool, sectorCount: int = ..., /) -> int:
        start, _count = self.__write_stream_sectors(srcStream, isForceFat)
        return start