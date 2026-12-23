from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images.bitmapcompression import BitmapCompression
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
else:
    BitmapCompression = _lazy_import(globals(), 'BitmapCompression', 'aspose.foundation.images.bitmapcompression', 'BitmapCompression')


class DibHeader(ABC):
    Os21XBitmapHeaderSize: int = 12
    Os22XBitmapHeader16Size: int = 16
    Os22XBitmapHeaderSize: int = 64
    BitmapInfoHeaderSize: int = 40
    BitmapV2InfoHeaderSize: int = 52
    BitmapV3InfoHeaderSize: int = 56
    BitmapV4HeaderSize: int = 108
    BitmapV5HeaderSize: int = 124

    @property
    @abstractmethod
    def color_table_size(self) -> int:
        raise NotImplementedError

    @staticmethod
    def read_as_bitmap_info_header(reader: BinaryReader) -> "BitmapInfoHeader":
        from aspose.foundation.images.bitmapinfoheader import BitmapInfoHeader

        header_start_position = reader.base_stream.tell()
        size = reader.read_int_32()

        # Read all header types into BITMAPINFOHEADER for now.
        result = BitmapInfoHeader()
        if size == DibHeader.Os21XBitmapHeaderSize:
            # http://www.fastgraph.com/help/bmp_os2_header_format.html
            result.width = reader.read_u_int_16()
            # NOTE: If a bitmask is present, this value includes the height of the mask (so often header.height = entry.height * 2)
            result.height = reader.read_u_int_16()
            result.planes = reader.read_u_int_16()
            result.bit_count = reader.read_u_int_16()
        else:
            # All these headers have the same first 40 bytes.
            # Also this is the default case for all other values to read silently. Not very safe, but okay.
            # Read only fields from BITMAPINFOHEADER.
            result.width = reader.read_int_32()
            # NOTE: If a bitmask is present, this value includes the height of the mask (so often header.height = entry.height * 2)
            result.height = reader.read_int_32()
            result.planes = reader.read_u_int_16()
            result.bit_count = reader.read_u_int_16()
            if size != DibHeader.Os22XBitmapHeader16Size:
                result.compression = BitmapCompression(reader.read_u_int_32())
                result.size_image = reader.read_u_int_32()
                result.x_pels_per_meter = reader.read_int_32()
                result.y_pels_per_meter = reader.read_int_32()
                result.clr_used = reader.read_u_int_32()
                result.clr_important = reader.read_u_int_32()

        reader.base_stream.seek(header_start_position + size)

        return result

    @property
    @abstractmethod
    def size(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def write(self, writer: BinaryWriter) -> None:
        raise NotImplementedError