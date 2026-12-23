from __future__ import annotations
import uuid
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.ss.direntrycolor import DirEntryColor
    from aspose.foundation.ss.direntrytype import DirEntryType
    from aspose.foundation.io import streamutil
    from aspose.foundation.base import stringutil
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DirEntryColor = _lazy_import(globals(), 'DirEntryColor', 'aspose.foundation.ss.direntrycolor', 'DirEntryColor')
    DirEntryType = _lazy_import(globals(), 'DirEntryType', 'aspose.foundation.ss.direntrytype', 'DirEntryType')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class DirEntry:
    StructureSize: int = 128
    NoStream: int = 0xFFFFFFFF
    __name_buf_length: int = 64
    __clsid_length: int = 16
    __jira_4012_chunk_size: int = 8 + 4 + 4 + 4

    self_name_placeholder = None

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, name: str, isRoot: bool, clsid: str, /) -> None: ...
    @overload
    def __init__(self, name: str, entryType: DirEntryType, size: int, /) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, name: str | BinaryReader = ..., isRoot: bool | DirEntryType = ..., clsid: str | int = ..., /) -> None:
        # Field defaults, as the C# runtime gives them before any constructor body runs.
        self.Name = None
        self.EntryType = DirEntryType(0)
        self.EntryColor = DirEntryColor(0)
        self.LeftSib = 0
        self.RightSib = 0
        self.Child = 0
        self.Clsid = "00000000-0000-0000-0000-000000000000"
        self.UserFlags = 0
        self.CreateTime = 0
        self.ModifyTime = 0
        self.SectStart = 0
        self.Size = 0
        self.IsRead = False

        if isinstance(name, BinaryReader):
            reader = name
            start_pos = int(reader.base_stream.tell())

            name_buf = reader.read_bytes(DirEntry.__name_buf_length)

            # WORDSNET-19404 A corrupted directory entry is only 46 bytes long.
            if len(name_buf) < DirEntry.__name_buf_length:
                return

            name_byte_count = reader.read_u_int_16()

            if name_byte_count > DirEntry.__name_buf_length:
                # WORDSNET-6361 / WORDSNET-28023 Sector filled with 0xff: safe exit.
                reader.base_stream.seek(start_pos + DirEntry.StructureSize)
                return

            if name_byte_count > 0:
                if name_byte_count > len(name_buf):
                    raise InvalidOperationException("The structured storage seems to be corrupt.")
                self.Name = Encoding.unicode.get_string(name_buf, 0, name_byte_count - 2)
            else:
                self.Name = None

            self.EntryType = DirEntryType(reader.read_byte())

            # WORDSNET-1048 Unused (Invalid) entries: read nothing more.
            if self.EntryType == DirEntryType.Invalid:
                reader.base_stream.seek(start_pos + DirEntry.StructureSize)
                return

            self.EntryColor = DirEntryColor(reader.read_byte())
            self.LeftSib = reader.read_u_int_32()
            self.RightSib = reader.read_u_int_32()
            self.Child = reader.read_u_int_32()
            self.Clsid = str(uuid.UUID(bytes_le=bytes(reader.read_bytes(DirEntry.__clsid_length))))
            self.UserFlags = reader.read_u_int_32()
            self.CreateTime = reader.read_int_64()
            # WORDSNET-4012 Resilience: truncated entry.
            if streamutil.has_enough_bytes_to_read(reader, DirEntry.__jira_4012_chunk_size):
                self.ModifyTime = reader.read_int_64()
                self.SectStart = reader.read_u_int_32()
                self.Size = reader.read_u_int_32()
                reader.read_int_32()  # Padding
            return

        # The defaults of this() for the constructors that chain to it.
        self.EntryType = DirEntryType.Invalid
        self.EntryColor = DirEntryColor.Black
        self.LeftSib = DirEntry.NoStream
        self.RightSib = DirEntry.NoStream
        self.Child = DirEntry.NoStream
        self.Clsid = "00000000-0000-0000-0000-000000000000"

        if name is ...:
            return

        if isinstance(isRoot, bool):
            self.Name = name
            self.EntryType = DirEntryType.Root if isRoot else DirEntryType.Storage
            self.Clsid = clsid
            # Non-root storages have zero sect start.
            self.SectStart = DirEntry.NoStream if isRoot else 0
        else:
            self.Name = name
            self.EntryType = isRoot
            self.Size = clsid
            self.SectStart = DirEntry.NoStream

    def write(self, writer: BinaryWriter) -> None:
        # Name is a fixed buffer: a Unicode string with zero terminator, the rest zeroes.
        name_buf = [0] * DirEntry.__name_buf_length
        if stringutil.has_chars(self.Name):
            all_name_buf = list(Encoding.unicode.get_bytes(self.Name))

            # Room for the name plus its zero terminator.
            if len(all_name_buf) > DirEntry.__name_buf_length - 2:
                raise InvalidOperationException(
                    "The name '" + self.Name + "' is too long for writing to structured storage.")

            name_buf[0:len(all_name_buf)] = all_name_buf

            # The byte count includes the 16-bit zero terminator.
            name_byte_count = len(all_name_buf) + 2
        else:
            name_byte_count = 0

        writer.write_bytes(name_buf)
        writer.write_u_int_16(name_byte_count)
        writer.write_byte(int(self.EntryType))
        writer.write_byte(int(self.EntryColor))
        writer.write_u_int_32(self.LeftSib)
        writer.write_u_int_32(self.RightSib)
        writer.write_u_int_32(self.Child)
        writer.write_bytes(list(uuid.UUID(self.Clsid).bytes_le))
        writer.write_u_int_32(self.UserFlags)
        writer.write_int_64(self.CreateTime)
        writer.write_int_64(self.ModifyTime)
        writer.write_u_int_32(self.SectStart)
        writer.write_u_int_32(self.Size)
        writer.write_int_32(0)