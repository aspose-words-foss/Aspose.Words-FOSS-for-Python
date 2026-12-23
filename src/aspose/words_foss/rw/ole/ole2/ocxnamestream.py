from __future__ import annotations

import typing
from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')


class OcxNameStream(Ole2StreamBase):
    @overload
    def __init__(self, ocxName: str, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    def __init__(self, ocxName: str | typing.IO[bytes], /) -> None:
        super().__init__()
        if isinstance(ocxName, str):
            self.__value = ocxName
            return
        reader = BinaryReader(ocxName, Encoding.unicode)
        sb = StringBuilder()
        while streamutil.has_enough_bytes_to_read(reader, 2):
            ch = reader.read_char()
            if ch == '\x00':
                break
            sb.append(ch)
        self.__value = sb.to_string()

    @property
    def name(self) -> str:
        return Ole2StreamBase.OcxNameStreamName

    @staticmethod
    def read(storage: MemoryStorage) -> OcxNameStream:
        if storage.contains_key(Ole2StreamBase.OcxNameStreamName):
            return OcxNameStream(storage.get_stream_zero_positioned(Ole2StreamBase.OcxNameStreamName))
        return None

    @property
    def value(self) -> str:
        return self.__value

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return
        if stringutil.has_chars(self.__value):
            for ch in self.__value:
                code = ord(ch)
                if code > 0xFFFF:
                    code -= 0x10000
                    units = (0xD800 + (code >> 10), 0xDC00 + (code & 0x3FF))
                else:
                    units = (code,)
                for unit in units:
                    writer.write_byte(unit & 0xFF)
                    writer.write_byte(0)
        writer.write_int_32(0x00)