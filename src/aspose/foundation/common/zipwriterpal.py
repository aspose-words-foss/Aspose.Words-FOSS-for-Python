from __future__ import annotations
import datetime
import typing
from typing import overload

from aspose.foundation.common.zip64option import Zip64Option
from aspose.foundation.common.zipcompressionlevel import ZipCompressionLevel
from aspose.foundation.zip.zipfile import ZipFile
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.zipentry import ZipEntry
else:
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')


class ZipWriterPal:
    DefaultCompressionLevel: ZipCompressionLevel = ZipCompressionLevel.Level5
    DefaultZip64Mode: Zip64Option = Zip64Option.Never

    @overload
    def __init__(self, dstStream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, dstStream: typing.IO[bytes], compressionLevel: ZipCompressionLevel, zip64: Zip64Option, /) -> None: ...
    def __init__(self, dstStream: typing.IO[bytes], compressionLevel: ZipCompressionLevel = ..., zip64: Zip64Option = ..., /) -> None:
        if compressionLevel is ...:
            compressionLevel = ZipWriterPal.DefaultCompressionLevel
        if zip64 is ...:
            zip64 = ZipWriterPal.DefaultZip64Mode
        self.__zip_file: ZipFile = ZipFile()
        self.__zip_file.use_zip_64_when_saving = zip64
        self.__zip_file.compression_level = CompressionLevel(int(compressionLevel))
        self.__dst_stream: typing.IO[bytes] = dstStream

    @overload
    def add_entry(self, fileName: str, srcStream: typing.IO[bytes], /) -> None: ...
    @overload
    def add_entry(self, fileName: str, srcStream: typing.IO[bytes], entryDateTime: datetime.datetime, /) -> None: ...
    def add_entry(self, fileName: str, srcStream: typing.IO[bytes], entryDateTime: datetime.datetime = ..., /) -> None:
        if entryDateTime is ...:
            entryDateTime = datetime.datetime.min
        entry: ZipEntry = self.__zip_file.add_entry(fileName, None, srcStream)
        # This condition means that entryDateTime wasn't set.
        if datetime.datetime.min != entryDateTime:
            entry.last_modified = entryDateTime.astimezone(datetime.timezone.utc).replace(tzinfo=None)

    def add_stored_entry(self, fileName: str, data: list[int]) -> None:
        entry: ZipEntry = self.__zip_file.add_entry(fileName, None, data)
        entry.compression_method = 0x00  # No compression.

    def dispose(self) -> None:
        self.__zip_file.dispose()

    def finish(self) -> None:
        self.__zip_file.save(self.__dst_stream)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
