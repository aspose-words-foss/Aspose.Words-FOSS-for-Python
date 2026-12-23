from __future__ import annotations
# imageutil_partial_part_5_mod.py
import typing
from typing import overload

from aspose.foundation.base.imageconstants import StandardResolution
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images.bitmapcompression import BitmapCompression
    from aspose.foundation.images.bitmapfileheader import BitmapFileHeader
    from aspose.foundation.images.dibheader import DibHeader
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.drawing import Size
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.base.mathutil import round_up
    from aspose.foundation.images.imageutil_partial_part_1 import get_pict_size
    from aspose.foundation.images.imageutil_partial_part_1 import get_png_size
    from aspose.foundation.images.imageutil_partial_part_2 import get_jpeg_size
    from aspose.foundation.images.imageutil_partial_part_2 import get_tiff_size
    from aspose.foundation.images.imageutil_partial_part_3 import get_image_type
    from aspose.foundation.images.imageutil_partial_part_4 import get_gif_size
    from aspose.foundation.images.imageutil_partial_part_4 import get_ico_size
    from aspose.foundation.images.imageutil_partial_part_4 import get_web_p_size
else:
    BitmapCompression = _lazy_import(globals(), 'BitmapCompression', 'aspose.foundation.images.bitmapcompression', 'BitmapCompression')
    BitmapFileHeader = _lazy_import(globals(), 'BitmapFileHeader', 'aspose.foundation.images.bitmapfileheader', 'BitmapFileHeader')
    DibHeader = _lazy_import(globals(), 'DibHeader', 'aspose.foundation.images.dibheader', 'DibHeader')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    round_up = _lazy_import(globals(), 'round_up', 'aspose.foundation.base.mathutil', 'round_up')
    get_pict_size = _lazy_import(globals(), 'get_pict_size', 'aspose.foundation.images.imageutil_partial_part_1', 'get_pict_size')
    get_png_size = _lazy_import(globals(), 'get_png_size', 'aspose.foundation.images.imageutil_partial_part_1', 'get_png_size')
    get_jpeg_size = _lazy_import(globals(), 'get_jpeg_size', 'aspose.foundation.images.imageutil_partial_part_2', 'get_jpeg_size')
    get_tiff_size = _lazy_import(globals(), 'get_tiff_size', 'aspose.foundation.images.imageutil_partial_part_2', 'get_tiff_size')
    get_image_type = _lazy_import(globals(), 'get_image_type', 'aspose.foundation.images.imageutil_partial_part_3', 'get_image_type')
    get_gif_size = _lazy_import(globals(), 'get_gif_size', 'aspose.foundation.images.imageutil_partial_part_4', 'get_gif_size')
    get_ico_size = _lazy_import(globals(), 'get_ico_size', 'aspose.foundation.images.imageutil_partial_part_4', 'get_ico_size')
    get_web_p_size = _lazy_import(globals(), 'get_web_p_size', 'aspose.foundation.images.imageutil_partial_part_4', 'get_web_p_size')


def build_bmp(dibHeader: DibHeader, colorTable: list[int], reader: BinaryReader, bitmapDataLength: int) -> list[int]:
    # BMP layout:
    # - BitmapFileHeader
    # - BitmapInfoHeader
    # - Color table
    # - Bitmap data
    bmpHeaderSize = BitmapFileHeader.StructureSize + dibHeader.size + len(colorTable)
    bmp = [0] * (bmpHeaderSize + bitmapDataLength)
    with MemoryStream(bmp) as stream:
        writer = BinaryWriter(stream)
        fileHeader = BitmapFileHeader()
        fileHeader.Size = (bmpHeaderSize + bitmapDataLength) & 0xFFFFFFFF
        fileHeader.OffBits = bmpHeaderSize & 0xFFFFFFFF
        fileHeader.write(writer)
        dibHeader.write(writer)
        writer.write_bytes(colorTable)
        writer.flush()

        reader.read(bmp, bmpHeaderSize, bitmapDataLength)

        return bmp


def build_color_table_data(colorTable: list[DrColor]) -> list[int]:
    colorTableData = [0] * (len(colorTable) * 4)

    for i in range(len(colorTable)):
        colorTableData[4 * i] = colorTable[i].b & 0xFF
        colorTableData[4 * i + 1] = colorTable[i].g & 0xFF
        colorTableData[4 * i + 2] = colorTable[i].r & 0xFF
        colorTableData[4 * i + 3] = 0x00

    return colorTableData


def ddb_to_bmp(width: int, height: int, pixelsPerMeterX: int, pixelsPerMeterY: int, planes: int, bitsPerPixel: int, ddbWidthData: int, ddbData: list[int], colorTable: list[DrColor]) -> list[int]:
    from aspose.foundation.images.bitmapinfoheader import BitmapInfoHeader

    if planes != 1:
        raise InvalidOperationException("Expected 1 plane only here.")

    # WORDSNET-22980 Do not throw but ignore non-monochrome images like MS Word does.
    if bitsPerPixel != 1:
        return None

    # We can calculate the resulting byte array length upfront.
    format1BppIndexedColorTableSize = 8
    bmpLength = (
        BitmapFileHeader.StructureSize +  # BMP header
        DibHeader.BitmapInfoHeaderSize +  # DIB header
        format1BppIndexedColorTableSize +  # 1 bit color colortable
        len(ddbData) * 2  # DDB scan data is 16 bit aligned, becomes 32 bit aligned.
    )

    # Allocate the resulting byte array and the stream and writer for writing into the array.
    bmp = [0] * bmpLength
    with MemoryStream(bmp) as stream:
        writer = BinaryWriter(stream)

        # Write the BMP header.
        bmpHeader = BitmapFileHeader()
        bmpHeader.Size = bmpLength & 0xFFFFFFFF
        bmpHeader.OffBits = (
            BitmapFileHeader.StructureSize +
            DibHeader.BitmapInfoHeaderSize +
            format1BppIndexedColorTableSize
        ) & 0xFFFFFFFF
        bmpHeader.write(writer)

        # Write the DIB header.
        dibHeader = BitmapInfoHeader()
        dibHeader.width = width
        dibHeader.height = height
        dibHeader.planes = planes & 0xFFFF
        dibHeader.bit_count = bitsPerPixel & 0xFFFF
        dibHeader.x_pels_per_meter = pixelsPerMeterX
        dibHeader.y_pels_per_meter = pixelsPerMeterY
        dibHeader.write(writer)

        # Write the color table.
        writer.write_bytes(build_color_table_data(colorTable))

        writer.flush()

        # Convert scanData into DIB bytes and write.

        # DDB scan width is 16 bit aligned, but DIB scan width is 32 bit aligned.
        # This finds the width of the DIB scan line in bytes.
        dibWidthBytes = round_up(ddbWidthData, 4)

        # This is how many zero bytes we need to add at the end of each DIB scan line.
        # I guess it could be 2 or 0.
        padCount = dibWidthBytes - ddbWidthData

        dibIdx = bmpHeader.OffBits
        # Go through every scan line in DDB, but in reverse order because DDB is top-down, but DIB is bottom-up.
        for ddbY in range(height - 1, -1, -1):
            # Go through every byte in the DDB scan line and copy to DIB.
            for x in range(ddbWidthData):
                ddbIdx = ddbY * ddbWidthData + x
                if not (0 <= ddbIdx < len(ddbData)):
                    raise IndexError("Index was outside the bounds of the array.")
                bmp[dibIdx] = ddbData[ddbIdx]
                dibIdx += 1

            # Add pad bytes to DIB scan lines.
            for pad in range(padCount):
                bmp[dibIdx] = 0
                dibIdx += 1

    return bmp


def get_bmp_size(imageStream: typing.IO[bytes]) -> ImageSizeCore:
    from aspose.foundation.images import imageutil

    imageStream.seek(BitmapFileHeader.StructureSize)
    reader = BinaryReader(imageStream)
    infoHeader = DibHeader.read_as_bitmap_info_header(reader)

    size = ImageSizeCore.create_with_resolution(
        infoHeader.width,
        abs(infoHeader.height),
        imageutil.ppm_to_dpi(infoHeader.x_pels_per_meter),
        imageutil.ppm_to_dpi(infoHeader.y_pels_per_meter))

    return size


def get_color_table(reader: BinaryReader, dibHeader: "BitmapInfoHeader", dibLength: int, startPos: int) -> list[int]:
    colorTable = []

    # Read Color Table only if there are some bytes will be remained for an pixels array.
    if reader.base_stream.tell() - startPos + dibHeader.color_table_size < dibLength:
        colorTable = reader.read_bytes(dibHeader.color_table_size)

    return colorTable


@overload
def get_image_size(imageFile: str, /) -> ImageSizeCore: ...
@overload
def get_image_size(imageStream: typing.IO[bytes], /) -> ImageSizeCore: ...
@overload
def get_image_size(imageBytes: list[int], /) -> ImageSizeCore: ...
@overload
def get_image_size(imageBytes: list[int], imageType: FileFormat, /) -> ImageSizeCore: ...
@overload
def get_image_size(imageStream: typing.IO[bytes], imageType: FileFormat, /) -> ImageSizeCore: ...
def get_image_size(imageFile: str | typing.IO[bytes] | list[int], imageType: FileFormat = ..., /) -> ImageSizeCore:
    if isinstance(imageFile, str):
        with open(imageFile, "r+b") as imageStream:
            return get_image_size(imageStream)

    if isinstance(imageFile, list):
        if imageType is ...:
            imageType = get_image_type(imageFile)
        return get_image_size(MemoryStream(imageFile), imageType)

    if imageType is ...:
        imageType = get_image_type(imageFile)

    savePos = imageFile.tell()

    if imageType == FileFormat.Wmf or imageType == FileFormat.Emf:
        imageSize = get_metafile_size(imageFile)
    elif imageType == FileFormat.Pict:
        imageSize = get_pict_size(imageFile)
    elif imageType == FileFormat.Bmp:
        imageSize = get_bmp_size(imageFile)
    elif imageType == FileFormat.Png:
        imageSize = get_png_size(imageFile)
    elif imageType == FileFormat.Jpeg:
        imageSize = get_jpeg_size(imageFile)
    elif imageType == FileFormat.Gif:
        imageSize = get_gif_size(imageFile)
    elif imageType == FileFormat.Tiff:  # AN 20/05/2009
        imageSize = get_tiff_size(imageFile)
    elif imageType == FileFormat.Ico:
        imageSize = get_ico_size(imageFile, 0)
    elif imageType == FileFormat.WebP:
        imageSize = get_web_p_size(imageFile)
    else:
        # RK Return at least some usable value for unknown formats.
        imageSize = ImageSizeCore.create_with_resolution(100, 100, StandardResolution)

    imageFile.seek(savePos)
    return imageSize


@overload
def get_metafile_size(imageBytes: list[int], /) -> ImageSizeCore: ...
@overload
def get_metafile_size(imageStream: typing.IO[bytes], /) -> ImageSizeCore: ...
def get_metafile_size(imageBytes: list[int] | typing.IO[bytes], /) -> ImageSizeCore:
    if isinstance(imageBytes, list):
        return get_metafile_size(MemoryStream(imageBytes))

    # FOSS simplified
    defaultScreenSize = Size(1280, 1024)
    defaultResolution = 96.0

    return ImageSizeCore.create_with_resolution(
        defaultScreenSize.width,
        defaultScreenSize.height,
        defaultResolution)


def get_palette_size(compression: BitmapCompression, bitCount: int, clrUsed: int) -> int:
    colorEntrySize = 4

    # See http://msdn.microsoft.com/en-us/library/cc250406%28v=prot.10%29 for more info.

    # If compression is BI_BITFIELDS then color table contains three DWORD color masks.
    # BI_BITFIELDS could be used for 32 and 16 bit colors.
    if ((bitCount == 32) or (bitCount == 16)) and (compression == BitmapCompression.BitFields):
        return 12

    # If BI_BITFIELDS compression is not used then color table is not used for 32, 24 and 16 bit colors.
    if bitCount > 8:
        return 0

    # For 1, 2, 4 and 8 bit colors ClrUsed can be explicit number of colors or the full table is present.
    numColors = clrUsed if clrUsed != 0 else (1 << bitCount)

    return numColors * colorEntrySize


def is_metafile(imageType: FileFormat) -> bool:
    return (imageType == FileFormat.Wmf) or (imageType == FileFormat.Emf)


@overload
def prepend_bmp_header(reader: BinaryReader, dibLength: int, /) -> list[int]: ...
@overload
def prepend_bmp_header(reader: BinaryReader, dibLength: int, width: int, height: int, /) -> list[int]: ...
def prepend_bmp_header(reader: BinaryReader, dibLength: int, width: int = ..., height: int = ..., /) -> list[int]:
    startPos = reader.base_stream.tell()
    dibHeader = DibHeader.read_as_bitmap_info_header(reader)
    if width is not ...:
        dibHeader.width = width
        dibHeader.height = height
    colorTable = get_color_table(reader, dibHeader, dibLength, startPos)
    headerLength = reader.base_stream.tell() - startPos
    return build_bmp(dibHeader, colorTable, reader, dibLength - headerLength)