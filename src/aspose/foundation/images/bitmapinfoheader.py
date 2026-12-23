from __future__ import annotations
from aspose.foundation.images.dibheader import DibHeader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images import imageutil
    from aspose.foundation.images.bitmapcompression import BitmapCompression
    from dotnet.encoding import BinaryWriter
else:
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    BitmapCompression = _lazy_import(globals(), 'BitmapCompression', 'aspose.foundation.images.bitmapcompression', 'BitmapCompression')


class BitmapInfoHeader(DibHeader):
    def __init__(self) -> None:
        super().__init__()
        self.__width: int = 0
        self.__height: int = 0
        self.__planes: int = 0
        self.__bit_count: int = 0
        self.__compression: BitmapCompression = BitmapCompression(0)
        self.__size_image: int = 0
        self.__x_pels_per_meter: int = 0
        self.__y_pels_per_meter: int = 0
        self.__clr_used: int = 0
        self.__clr_important: int = 0

    @property
    def bit_count(self) -> int:
        return self.__bit_count

    @bit_count.setter
    def bit_count(self, value: int) -> None:
        self.__bit_count = value

    @property
    def clr_important(self) -> int:
        return self.__clr_important

    @clr_important.setter
    def clr_important(self, value: int) -> None:
        self.__clr_important = value

    @property
    def clr_used(self) -> int:
        return self.__clr_used

    @clr_used.setter
    def clr_used(self, value: int) -> None:
        self.__clr_used = value

    @property
    def color_table_size(self) -> int:
        return imageutil.get_palette_size(
            self.__compression,
            self.__bit_count,
            ((self.__clr_used + 2**31) & 0xFFFFFFFF) - 2**31,
        )

    @property
    def compression(self) -> BitmapCompression:
        return self.__compression

    @compression.setter
    def compression(self, value: BitmapCompression) -> None:
        self.__compression = value

    @property
    def height(self) -> int:
        return self.__height

    @height.setter
    def height(self, value: int) -> None:
        self.__height = value

    @property
    def planes(self) -> int:
        return self.__planes

    @planes.setter
    def planes(self, value: int) -> None:
        self.__planes = value

    @property
    def size(self) -> int:
        return DibHeader.BitmapInfoHeaderSize

    @property
    def size_image(self) -> int:
        return self.__size_image

    @size_image.setter
    def size_image(self, value: int) -> None:
        self.__size_image = value

    @property
    def width(self) -> int:
        return self.__width

    @width.setter
    def width(self, value: int) -> None:
        self.__width = value

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(self.size)
        writer.write_int_32(self.__width)
        writer.write_int_32(self.__height)
        writer.write_int_16(((self.__planes + 2**15) & 0xFFFF) - 2**15)
        writer.write_int_16(((self.__bit_count + 2**15) & 0xFFFF) - 2**15)
        writer.write_int_32(int(self.__compression))
        writer.write_int_32(((self.__size_image + 2**31) & 0xFFFFFFFF) - 2**31)
        writer.write_int_32(self.__x_pels_per_meter)
        writer.write_int_32(self.__y_pels_per_meter)
        writer.write_int_32(((self.__clr_used + 2**31) & 0xFFFFFFFF) - 2**31)
        writer.write_int_32(((self.__clr_important + 2**31) & 0xFFFFFFFF) - 2**31)

    @property
    def x_pels_per_meter(self) -> int:
        return self.__x_pels_per_meter

    @x_pels_per_meter.setter
    def x_pels_per_meter(self, value: int) -> None:
        self.__x_pels_per_meter = value

    @property
    def y_pels_per_meter(self) -> int:
        return self.__y_pels_per_meter

    @y_pels_per_meter.setter
    def y_pels_per_meter(self, value: int) -> None:
        self.__y_pels_per_meter = value