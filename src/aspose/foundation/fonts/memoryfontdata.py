from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.fonts.ifontdata import IFontData
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class MemoryFontData(IFontData):
    @overload
    def __init__(self, data: list[int], /) -> None: ...
    @overload
    def __init__(self, data: list[int], cacheKey: str, isEmbedded: bool, /) -> None: ...
    def __init__(self, data: list[int], cacheKey: str = ..., isEmbedded: bool = ..., /) -> None:
        if cacheKey is ...:
            cacheKey = None
        if isEmbedded is ...:
            isEmbedded = False
        self.__data: list[int] = data
        self.__cache_key: str = cacheKey
        self.__is_embedded: bool = isEmbedded

    @property
    def data(self) -> list[int]:
        return self.__data

    def get_cache_key_internal(self) -> str:
        return self.__cache_key

    def get_file_path(self) -> str:
        return None

    def get_font_bytes(self) -> list[int]:
        return self.__data

    def get_size(self) -> int:
        return len(self.data)

    @property
    def is_embedded(self) -> bool:
        return self.__is_embedded

    def open_stream(self) -> typing.IO[bytes]:
        return MemoryStream(self.data)