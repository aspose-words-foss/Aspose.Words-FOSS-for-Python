from __future__ import annotations
import datetime
import typing
from typing import Iterator, overload

from aspose.foundation.zip.zipfile import ZipFile
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import compresseddata
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from aspose.foundation.zip.zipentry import ZipEntry
    from aspose.foundation.common.zipexception import ZipException
    from aspose.foundation.zip.zipstream import ZipStream
else:
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')
    ZipStream = _lazy_import(globals(), 'ZipStream', 'aspose.foundation.zip.zipstream', 'ZipStream')


class ZipReaderPal:
    __file_header_signature: list[int] = [80, 75, 3, 4]

    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], password: str, /) -> None: ...
    @overload
    def __init__(self, fileName: str, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes] | str, password: str = ..., /) -> None:
        self.__zip_file: ZipFile
        self.__zip_entries_enumerator: Iterator[ZipEntry]
        if isinstance(stream, str):
            self.__zip_file = ZipFile(stream)
        else:
            if password is ...:
                password = None
            self.__zip_file = ZipFile.read(stream)
            self.__zip_file.password = password
        self.__zip_entries_enumerator = self.__zip_file.get_enumerator()

    @property
    def current_entry(self) -> ZipEntry:
        return self.__zip_entries_enumerator.current

    def dispose(self) -> None:
        self.__zip_file.dispose()

    @property
    def entry_compression_method(self) -> int:
        return self.current_entry.compression_method

    @property
    def entry_file_name(self) -> str:
        return self.current_entry.file_name

    @property
    def entry_last_modified(self) -> datetime.datetime:
        return self.current_entry.last_modified

    @property
    def entry_length(self) -> int:
        return self.current_entry.uncompressed_size

    def extract_entry_to_stream(self, stream: typing.IO[bytes]) -> None:
        self.current_entry.extract(stream)

    @staticmethod
    def file_header_signature() -> list[int]:
        return ZipReaderPal.__file_header_signature

    def get_entry_compressed_bytes(self) -> list[int]:
        try:
            return self.current_entry.get_compressed_bytes()
        except Exception as ex:
            if isinstance(ex, ZipException):
                raise
            raise ZipException("Cannot extract compressed bytes", ex)

    @property
    def is_compressed_entry(self) -> bool:
        return self.current_entry.compression_method == 0x08

    def load_compressed_entry_to_byte_array(self) -> list[int]:
        return compresseddata.create(
            self.get_entry_compressed_bytes(), self.entry_length, self.is_compressed_entry)

    @overload
    def load_compressed_entry_to_memory(self) -> MemoryStream: ...
    @overload
    def load_compressed_entry_to_memory(inputStream: typing.IO[bytes], /) -> MemoryStream: ...
    def load_compressed_entry_to_memory(self, inputStream: typing.IO[bytes] = ..., /) -> MemoryStream:
        if isinstance(self, ZipReaderPal):
            return ZipStream(MemoryStream(self.get_entry_compressed_bytes()), self.entry_length,
                             self.is_compressed_entry)
        # Called as ZipReaderPal.load_compressed_entry_to_memory(stream): the stream arrives as self.
        input_stream = self
        try:
            reader = BinaryReader(input_stream)
            length = reader.read_int_64()
            is_compressed = reader.read_boolean()
            compressed_size = reader.read_int_32()
            compressed_data = MemoryStream(reader.read_bytes(compressed_size))
            return ZipStream(compressed_data, length, is_compressed)
        except Exception as ex:
            if isinstance(ex, ZipException):
                raise
            raise ZipException("Cannot create ZipStream from byte array", ex)

    def load_entry_to_byte_array(self) -> list[int]:
        return streamutil.copy_stream_to_byte_array(self.load_entry_to_memory())

    def load_entry_to_memory(self) -> MemoryStream:
        result = MemoryStream()
        self.extract_entry_to_stream(result)
        result.seek(0)
        return result

    def move_to_next_entry(self) -> bool:
        enumerator = self.__zip_entries_enumerator
        if not hasattr(enumerator, "move_next"):
            class _EntryEnumerator:
                def __init__(self, it):
                    self._it = iter(it)
                    self.current = None

                def move_next(self) -> bool:
                    try:
                        self.current = next(self._it)
                    except StopIteration:
                        self.current = None
                        return False
                    return True

                def __iter__(self):
                    return self

                def __next__(self):
                    if self.move_next():
                        return self.current
                    raise StopIteration

            enumerator = _EntryEnumerator(enumerator)
            self.__zip_entries_enumerator = enumerator
        return enumerator.move_next()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
