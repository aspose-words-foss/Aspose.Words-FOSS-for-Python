from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter
else:
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')


class OcxDataStream(Ole2StreamBase):
    def __init__(self) -> None:
        super().__init__()
        self.__data: list[int] = None

    @property
    def data(self) -> list[int]:
        return self.__data

    @data.setter
    def data(self, value: list[int]) -> None:
        self.__data = value

    @property
    def name(self) -> str:
        return Ole2StreamBase.OcxDataStreamName

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...

    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, BinaryWriter):
            writer.write_bytes(self.__data)
        else:
            Ole2StreamBase.write(self, writer)