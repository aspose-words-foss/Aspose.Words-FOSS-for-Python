from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter


class FcLcb:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, fc: int, lcb: int, /) -> None: ...

    def __init__(self, fc: int = ..., lcb: int = ..., /) -> None:
        self.Fc: int = 0 if fc is ... else fc
        self.Lcb: int = 0 if lcb is ... else lcb

    def read(self, reader: BinaryReader) -> None:
        self.Fc = reader.read_int_32()
        self.Lcb = reader.read_int_32()

    def to_string(self) -> str:
        return "-" if self.Fc == 0 and self.Lcb == 0 else f"{self.Fc}, {self.Lcb}"

    def __str__(self) -> str:
        return self.to_string()

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(self.Fc)
        writer.write_int_32(self.Lcb)