from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bitbinaryreader import BitBinaryReader
    from dotnet.encoding import MemoryStream
else:
    BitBinaryReader = _lazy_import(globals(), 'BitBinaryReader', 'aspose.foundation.io.bitbinaryreader', 'BitBinaryReader')


class MagnitudeReader:
    def __init__(self, stream: MemoryStream) -> None:
        self.__bit_reader: BitBinaryReader = BitBinaryReader(stream, False)
        self.__disposed: bool = False

    def dispose(self) -> None:
        if not self.__disposed:
            self.__bit_reader.dispose()
            self.__disposed = True

    def read_value(self) -> int:
        value = 0
        # Number of '1' bits before '0' bit equals absolute value.
        while self.__bit_reader.read_bit():
            # A C# short wraps: unchecked 32767 + 1 gives -32768.
            value = (value + 1 + 0x8000) % 0x10000 - 0x8000
        # If absolute value > 0, next bit means value sign.
        if value > 0 and self.__bit_reader.read_bit():
            value = -value
        return value

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
