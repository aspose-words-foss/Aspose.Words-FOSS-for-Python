from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bitbinaryreader import BitBinaryReader
    from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.foundation.fonts.truetype.simpleglyfpoint import SimpleGlyfPoint
else:
    BitBinaryReader = _lazy_import(globals(), 'BitBinaryReader', 'aspose.foundation.io.bitbinaryreader', 'BitBinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')

if TYPE_CHECKING:
    from aspose.foundation.fonts.embeddedopentype.ctf.ctfglyphpoint import CtfGlyphPoint


class TripletEncoding:
    __index: list[TripletEncoding]

    def __init__(self, byteCount: int, xBits: int, yBits: int, deltaX: int, deltaY: int, xSign: int, ySign: int) -> None:
        self.__byte_count: int = byteCount
        self.__x_bits: int = xBits
        self.__y_bits: int = yBits
        self.__delta_x: int = deltaX
        self.__delta_y: int = deltaY
        self.__x_sign: int = xSign
        self.__y_sign: int = ySign

    @classmethod
    def _static_init(cls) -> None:
        cls.__index = [
            cls(2, 0, 8, 0, 0, 0, -1),
            cls(2, 0, 8, 0, 0, 0, 1),
            cls(2, 0, 8, 0, 256, 0, -1),
            cls(2, 0, 8, 0, 256, 0, 1),
            cls(2, 0, 8, 0, 512, 0, -1),
            cls(2, 0, 8, 0, 512, 0, 1),
            cls(2, 0, 8, 0, 768, 0, -1),
            cls(2, 0, 8, 0, 768, 0, 1),
            cls(2, 0, 8, 0, 1024, 0, -1),
            cls(2, 0, 8, 0, 1024, 0, 1),
            cls(2, 8, 0, 0, 0, -1, 0),
            cls(2, 8, 0, 0, 0, 1, 0),
            cls(2, 8, 0, 256, 0, -1, 0),
            cls(2, 8, 0, 256, 0, 1, 0),
            cls(2, 8, 0, 512, 0, -1, 0),
            cls(2, 8, 0, 512, 0, 1, 0),
            cls(2, 8, 0, 768, 0, -1, 0),
            cls(2, 8, 0, 768, 0, 1, 0),
            cls(2, 8, 0, 1024, 0, -1, 0),
            cls(2, 8, 0, 1024, 0, 1, 0),
            cls(2, 4, 4, 1, 1, -1, -1),
            cls(2, 4, 4, 1, 1, 1, -1),
            cls(2, 4, 4, 1, 1, -1, 1),
            cls(2, 4, 4, 1, 1, 1, 1),
            cls(2, 4, 4, 1, 17, -1, -1),
            cls(2, 4, 4, 1, 17, 1, -1),
            cls(2, 4, 4, 1, 17, -1, 1),
            cls(2, 4, 4, 1, 17, 1, 1),
            cls(2, 4, 4, 1, 33, -1, -1),
            cls(2, 4, 4, 1, 33, 1, -1),
            cls(2, 4, 4, 1, 33, -1, 1),
            cls(2, 4, 4, 1, 33, 1, 1),
            cls(2, 4, 4, 1, 49, -1, -1),
            cls(2, 4, 4, 1, 49, 1, -1),
            cls(2, 4, 4, 1, 49, -1, 1),
            cls(2, 4, 4, 1, 49, 1, 1),
            cls(2, 4, 4, 17, 1, -1, -1),
            cls(2, 4, 4, 17, 1, 1, -1),
            cls(2, 4, 4, 17, 1, -1, 1),
            cls(2, 4, 4, 17, 1, 1, 1),
            cls(2, 4, 4, 17, 17, -1, -1),
            cls(2, 4, 4, 17, 17, 1, -1),
            cls(2, 4, 4, 17, 17, -1, 1),
            cls(2, 4, 4, 17, 17, 1, 1),
            cls(2, 4, 4, 17, 33, -1, -1),
            cls(2, 4, 4, 17, 33, 1, -1),
            cls(2, 4, 4, 17, 33, -1, 1),
            cls(2, 4, 4, 17, 33, 1, 1),
            cls(2, 4, 4, 17, 49, -1, -1),
            cls(2, 4, 4, 17, 49, 1, -1),
            cls(2, 4, 4, 17, 49, -1, 1),
            cls(2, 4, 4, 17, 49, 1, 1),
            cls(2, 4, 4, 33, 1, -1, -1),
            cls(2, 4, 4, 33, 1, 1, -1),
            cls(2, 4, 4, 33, 1, -1, 1),
            cls(2, 4, 4, 33, 1, 1, 1),
            cls(2, 4, 4, 33, 17, -1, -1),
            cls(2, 4, 4, 33, 17, 1, -1),
            cls(2, 4, 4, 33, 17, -1, 1),
            cls(2, 4, 4, 33, 17, 1, 1),
            cls(2, 4, 4, 33, 33, -1, -1),
            cls(2, 4, 4, 33, 33, 1, -1),
            cls(2, 4, 4, 33, 33, -1, 1),
            cls(2, 4, 4, 33, 33, 1, 1),
            cls(2, 4, 4, 33, 49, -1, -1),
            cls(2, 4, 4, 33, 49, 1, -1),
            cls(2, 4, 4, 33, 49, -1, 1),
            cls(2, 4, 4, 33, 49, 1, 1),
            cls(2, 4, 4, 49, 1, -1, -1),
            cls(2, 4, 4, 49, 1, 1, -1),
            cls(2, 4, 4, 49, 1, -1, 1),
            cls(2, 4, 4, 49, 1, 1, 1),
            cls(2, 4, 4, 49, 17, -1, -1),
            cls(2, 4, 4, 49, 17, 1, -1),
            cls(2, 4, 4, 49, 17, -1, 1),
            cls(2, 4, 4, 49, 17, 1, 1),
            cls(2, 4, 4, 49, 33, -1, -1),
            cls(2, 4, 4, 49, 33, 1, -1),
            cls(2, 4, 4, 49, 33, -1, 1),
            cls(2, 4, 4, 49, 33, 1, 1),
            cls(2, 4, 4, 49, 49, -1, -1),
            cls(2, 4, 4, 49, 49, 1, -1),
            cls(2, 4, 4, 49, 49, -1, 1),
            cls(2, 4, 4, 49, 49, 1, 1),
            cls(3, 8, 8, 1, 1, -1, -1),
            cls(3, 8, 8, 1, 1, 1, -1),
            cls(3, 8, 8, 1, 1, -1, 1),
            cls(3, 8, 8, 1, 1, 1, 1),
            cls(3, 8, 8, 1, 257, -1, -1),
            cls(3, 8, 8, 1, 257, 1, -1),
            cls(3, 8, 8, 1, 257, -1, 1),
            cls(3, 8, 8, 1, 257, 1, 1),
            cls(3, 8, 8, 1, 513, -1, -1),
            cls(3, 8, 8, 1, 513, 1, -1),
            cls(3, 8, 8, 1, 513, -1, 1),
            cls(3, 8, 8, 1, 513, 1, 1),
            cls(3, 8, 8, 257, 1, -1, -1),
            cls(3, 8, 8, 257, 1, 1, -1),
            cls(3, 8, 8, 257, 1, -1, 1),
            cls(3, 8, 8, 257, 1, 1, 1),
            cls(3, 8, 8, 257, 257, -1, -1),
            cls(3, 8, 8, 257, 257, 1, -1),
            cls(3, 8, 8, 257, 257, -1, 1),
            cls(3, 8, 8, 257, 257, 1, 1),
            cls(3, 8, 8, 257, 513, -1, -1),
            cls(3, 8, 8, 257, 513, 1, -1),
            cls(3, 8, 8, 257, 513, -1, 1),
            cls(3, 8, 8, 257, 513, 1, 1),
            cls(3, 8, 8, 513, 1, -1, -1),
            cls(3, 8, 8, 513, 1, 1, -1),
            cls(3, 8, 8, 513, 1, -1, 1),
            cls(3, 8, 8, 513, 1, 1, 1),
            cls(3, 8, 8, 513, 257, -1, -1),
            cls(3, 8, 8, 513, 257, 1, -1),
            cls(3, 8, 8, 513, 257, -1, 1),
            cls(3, 8, 8, 513, 257, 1, 1),
            cls(3, 8, 8, 513, 513, -1, -1),
            cls(3, 8, 8, 513, 513, 1, -1),
            cls(3, 8, 8, 513, 513, -1, 1),
            cls(3, 8, 8, 513, 513, 1, 1),
            cls(4, 12, 12, 0, 0, -1, -1),
            cls(4, 12, 12, 0, 0, 1, -1),
            cls(4, 12, 12, 0, 0, -1, 1),
            cls(4, 12, 12, 0, 0, 1, 1),
            cls(5, 16, 16, 0, 0, -1, -1),
            cls(5, 16, 16, 0, 0, 1, -1),
            cls(5, 16, 16, 0, 0, -1, 1),
            cls(5, 16, 16, 0, 0, 1, 1),
        ]

    @staticmethod
    def get_triplet_encoding_index(xVal: int, yVal: int) -> int:
        x = abs(xVal)
        y = abs(yVal)

        if x == 0 and y < 0x500:
            y_range = (y & 0xFF00) >> 8
            index = 1 + 2 * y_range
            # Do this because we subtract 2 below, but in this case should subtract 1.
            if yVal < 0:
                index += 1
        elif x < 0x500 and y == 0:
            x_range = (x & 0xFF00) >> 8
            index = 11 + 2 * x_range
        elif x > 0xFFF or y > 0xFFF:
            index = 127
        elif x > 768 or y > 768:
            index = 123
        elif x > 64 or y > 64:
            x_range = ((x - 1) & 0xF00) >> 8
            y_range = ((y - 1) & 0xF00) >> 8
            index = 87 + (x_range * 12) + (y_range * 4)
        else:
            x_range = ((x - 1) & 0xF0) >> 4
            y_range = ((y - 1) & 0xF0) >> 4
            index = 23 + (x_range * 16) + (y_range * 4)

        if xVal < 0:
            index -= 1
        if yVal < 0:
            index -= 2

        return index & 0xFF

    @staticmethod
    def read_triplet(reader: BigEndianBinaryReader, flag: int, point: "CtfGlyphPoint") -> None:
        # First bit of flag means IsOnCurve.
        point.IsOnCurve = (flag & 0x80) == 0

        # Rest flag data represents index for Triplet Encoding.
        triplet_encoding_index = flag & 0x7F
        encoding = TripletEncoding.__index[triplet_encoding_index]

        # Read data according to triplet encoding. ByteCount counts flag byte too.
        data = reader.read_bytes(encoding.__byte_count - 1)
        with BitBinaryReader(MemoryStream(data), True) as bit_reader:
            x_value = bit_reader.read_unsigned_value(encoding.__x_bits)
            y_value = bit_reader.read_unsigned_value(encoding.__y_bits)
            x_val = encoding.__x_sign * (x_value + encoding.__delta_x)
            y_val = encoding.__y_sign * (y_value + encoding.__delta_y)
            point.X = ((x_val + 0x8000) & 0xFFFF) - 0x8000
            point.Y = ((y_val + 0x8000) & 0xFFFF) - 0x8000

    @staticmethod
    def write_triplet(writer: BitBinaryWriter, flag: int, point: SimpleGlyfPoint) -> None:
        triplet_encoding_index = flag & 0x7F
        encoding = TripletEncoding.__index[triplet_encoding_index]

        # Write data according to triplet encoding.
        writer.write_value(abs(point.DX) - encoding.__delta_x, encoding.__x_bits)
        writer.write_value(abs(point.DY) - encoding.__delta_y, encoding.__y_bits)


TripletEncoding._static_init()