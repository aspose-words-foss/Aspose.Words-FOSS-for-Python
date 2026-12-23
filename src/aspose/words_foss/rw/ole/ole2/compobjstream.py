from __future__ import annotations

import uuid
from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.ole.ole2.clipboardformat import ClipboardFormat
    from aspose.words_foss.model.nrx import docbinaryreader
    from aspose.words_foss.rw.ole import oleutil
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    ClipboardFormat = _lazy_import(globals(), 'ClipboardFormat', 'aspose.words_foss.rw.ole.ole2.clipboardformat', 'ClipboardFormat')
    docbinaryreader = _lazy_import(globals(), 'docbinaryreader', 'aspose.words_foss.model.nrx', 'docbinaryreader')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')


class CompObjStream(Ole2StreamBase):
    __unicode_marker: int = 0x71B239F4

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, reader: BinaryReader = ..., /) -> None:
        super().__init__()
        self.__reserved_2: str = None
        self.__clsid: str = "00000000-0000-0000-0000-000000000000"
        self.__reserved_1: str = None
        self.__ansi_user_type: str = None
        self.__ansi_clipboard_format: ClipboardFormat = None
        if reader is not ...:
            # Skip header reserved.
            reader.read_int_32()
            # Skip header version
            reader.read_int_32()
            # Skip header reserved.
            reader.read_bytes(4)
            guid_bytes = reader.read_bytes(16)
            if len(guid_bytes) != 16:
                raise ArgumentException("Byte array for GUID must be exactly 16 bytes long.", "b")
            self.__clsid = str(uuid.UUID(bytes_le=bytes(guid_bytes)))

            # AM. I've not seen UNICODE part filled so it seems that only ANSI part of this stream is used.
            self.__ansi_user_type = oleutil.read_length_prefixed_ansi_string(reader)
            self.__ansi_clipboard_format = ClipboardFormat.read(reader, False)

            self.__reserved_1 = oleutil.read_length_prefixed_ansi_string(reader)

            # According to spec: If this field is present and is NOT set to 0x71B239F4,
            # the remaining fields of the structure MUST be ignored on processing.
            if streamutil.has_enough_bytes_to_read(reader, 4):
                if reader.read_int_32() == self.__unicode_marker:
                    # Skip unicode user type.
                    docbinaryreader.read_w_char_with_length_bytes(reader)
                    # Skip unicode clipboard format.
                    ClipboardFormat.read(reader, True)

                    self.__reserved_2 = docbinaryreader.read_w_char_with_length_bytes(reader)

    @property
    def ansi_clipboard_format(self) -> ClipboardFormat:
        return self.__ansi_clipboard_format

    @ansi_clipboard_format.setter
    def ansi_clipboard_format(self, value: ClipboardFormat) -> None:
        self.__ansi_clipboard_format = value

    @property
    def clsid(self) -> str:
        return self.__clsid

    @clsid.setter
    def clsid(self, value: str) -> None:
        self.__clsid = value

    @property
    def name(self) -> str:
        return Ole2StreamBase.CompObjStreamName

    @property
    def prog_id(self) -> str:
        return self.__reserved_1 if stringutil.has_chars(self.__reserved_1) else self.__reserved_2

    @prog_id.setter
    def prog_id(self, value: str) -> None:
        self.__reserved_1 = value

    @staticmethod
    def read(storage: MemoryStorage) -> CompObjStream:
        try:
            if storage.contains_key(Ole2StreamBase.CompObjStreamName):
                return CompObjStream(BinaryReader(storage.get_stream_zero_positioned(Ole2StreamBase.CompObjStreamName)))
        except Exception:
            # Skip any errors.
            # TestDefect11473.
            pass

        return None

    @property
    def user_type(self) -> str:
        return self.__ansi_user_type

    @user_type.setter
    def user_type(self, value: str) -> None:
        self.__ansi_user_type = value

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return

        # Write CompObjHeader. According to spec this can be set to any arbitrary value and
        # MUST be ignored on processing. I write values extracted from test file.
        writer.write_u_int_32(0xfffe0001)
        writer.write_int_32(0x00000a03)
        writer.write_u_int_32(0xffffffff)
        writer.write_bytes(list(uuid.UUID(self.__clsid).bytes_le))

        oleutil.write_length_prefixed_ansi_string(writer, self.__ansi_user_type)
        clipboard_format = ClipboardFormat("") if self.__ansi_clipboard_format is None else self.__ansi_clipboard_format
        clipboard_format.write(writer, False)
        oleutil.write_length_prefixed_ansi_string(writer, self.__reserved_1)

        writer.write_int_32(self.__unicode_marker)
        writer.write_int_32(0x00)
        writer.write_int_32(0x00)
        writer.write_int_32(0x00)