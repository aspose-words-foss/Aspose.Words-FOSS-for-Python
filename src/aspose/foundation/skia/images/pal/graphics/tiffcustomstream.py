from __future__ import annotations
import typing

from bitmiracle_libtiff import TiffStream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


class TiffCustomStream(TiffStream):
    def __init__(self, imageData: typing.IO[bytes]) -> None:
        self.__image_data: typing.IO[bytes] = imageData

    def close(self, clientData: object) -> None:
        # Don't close the stream because it's managed by AW.
        pass

    def read(self, clientData: object, buffer: list[int], offset: int, count: int) -> int:
        return streams.read(self.__image_data, buffer, offset, count)

    def seek(self, clientData: object, offset: int, origin: int) -> int:
        if offset == -1:
            return -1
        return self.__image_data.seek(offset, origin)

    def size(self, clientData: object) -> int:
        return streams.length(self.__image_data)

    def write(self, clientData: object, buffer: list[int], offset: int, count: int) -> None:
        streams.write(self.__image_data, buffer, offset, count)