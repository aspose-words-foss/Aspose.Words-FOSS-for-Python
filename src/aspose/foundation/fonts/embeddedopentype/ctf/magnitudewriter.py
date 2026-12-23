from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
    from dotnet.encoding import MemoryStream
else:
    BitBinaryWriter = _lazy_import(globals(), 'BitBinaryWriter', 'aspose.foundation.io.bitbinarywriter', 'BitBinaryWriter')


class MagnitudeWriter:
    def __init__(self, stream: MemoryStream) -> None:
        self.__bit_writer: BitBinaryWriter = BitBinaryWriter(stream, False)
        self.__disposed: bool = False

    def dispose(self) -> None:
        if not self.__disposed:
            self.__bit_writer.dispose()
            self.__disposed = True

    def flush(self) -> None:
        self.__bit_writer.flush()

    def write_value(self, value: int) -> int:
        if value == 0:
            self.__bit_writer.write_bit(False)
            return 1

        is_negative = value < 0

        # The value will be encoded as a number of '1' bits before '0' bit.
        bits_count = -value if is_negative else value

        for _ in range(bits_count):
            self.__bit_writer.write_bit(True)

        # Write '0' bit after value bits are written.
        self.__bit_writer.write_bit(False)

        # If value is negative, then after '0' bit we should write '1' bit, otherwise '0' bit.
        self.__bit_writer.write_bit(is_negative)

        return bits_count + 2

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
