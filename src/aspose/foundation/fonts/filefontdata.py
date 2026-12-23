from __future__ import annotations
import os
import typing
from typing import overload

from aspose.foundation.fonts.ifilefontdata import IFileFontData
from aspose.foundation.fonts.ifontdata import IFontData
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from dotnet.encoding import File
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')


class FileFontData(IFontData, IFileFontData):
    @overload
    def __init__(self, fileName: str, /) -> None: ...
    @overload
    def __init__(self, fileName: str, cacheKey: str, /) -> None: ...
    def __init__(self, fileName: str, cacheKey: str = ..., /) -> None:
        if cacheKey is ...:
            cacheKey = fileName
        self.__file_name: str = fileName
        self.__cache_key: str = cacheKey

    @property
    def file_name(self) -> str:
        return self.__file_name

    def get_cache_key_internal(self) -> str:
        return self.__cache_key

    def get_file_path(self) -> str:
        return self.__file_name

    def get_font_bytes(self) -> list[int]:
        with self.open_stream() as stream:
            return streamutil.copy_stream_to_byte_array(stream)

    def get_size(self) -> int:
        # (int)fileInfo.Length: the long is narrowed to int, keeping its low 32 bits
        length = os.path.getsize(self.file_name)
        return ((length + 2**31) & 0xFFFFFFFF) - 2**31

    @property
    def is_embedded(self) -> bool:
        return False

    def open_stream(self) -> typing.IO[bytes]:
        return File.open_read(self.file_name)