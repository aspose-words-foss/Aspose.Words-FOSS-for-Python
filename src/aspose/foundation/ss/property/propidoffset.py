from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter


class PropIdOffset:
    Id: int
    Offset: int

    @overload
    def __init__(self, id: int, offset: int, /) -> None: ...

    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...

    def __init__(self, id: int | BinaryReader, offset: int = ..., /) -> None:
        if offset is ...:
            reader = id
            self.Id = reader.read_int_32()
            self.Offset = reader.read_int_32()
        else:
            self.Id = id
            self.Offset = offset

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(self.Id)
        writer.write_int_32(self.Offset)