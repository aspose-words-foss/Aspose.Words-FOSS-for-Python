from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import MemoryStream
else:
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class TTTable:
    def to_byte_array(self) -> list[int]:
        with self.to_memory_stream() as stream:
            return stream.to_array()

    def to_memory_stream(self) -> MemoryStream:
        stream = MemoryStream()
        writer = BigEndianBinaryWriter(stream)
        self.write(writer)
        return stream

    def write(self, writer: BigEndianBinaryWriter) -> None:
        raise NotImplementedError