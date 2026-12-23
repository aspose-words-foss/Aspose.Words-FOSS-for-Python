from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
else:
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')


class Ole10NativeStream(Ole2StreamBase):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, reader: BinaryReader = ..., /) -> None:
        if reader is ...:
            self.__native_data: list[int] = None
        else:
            native_data_size = reader.read_int_32()
            self.__native_data = reader.read_bytes(native_data_size)

    @property
    def name(self) -> str:
        return Ole2StreamBase.Ole10NativeStreamName

    @property
    def native_data(self) -> list[int]:
        return self.__native_data

    @native_data.setter
    def native_data(self, value: list[int]) -> None:
        self.__native_data = value

    @staticmethod
    def read(storage: MemoryStorage) -> Ole10NativeStream:
        if storage.contains_key(Ole2StreamBase.Ole10NativeStreamName):
            stream = storage.get_stream_zero_positioned(Ole2StreamBase.Ole10NativeStreamName)
            return Ole10NativeStream(BinaryReader(stream))
        return None

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return
        writer.write_int_32(len(self.__native_data))
        writer.write_bytes(self.__native_data)