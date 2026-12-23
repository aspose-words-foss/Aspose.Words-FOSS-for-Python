from __future__ import annotations
import os
import typing
from typing import overload

from dotnet.exceptions import EndOfStreamException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import imageconstants
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.images.exiforientation import ExifOrientation
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.images.imageutil_partial_part_1 import is_exif_data
    from aspose.foundation.images.imageutil_partial_part_3 import get_image_type
    from aspose.foundation.images.imageutil_partial_part_3 import is_gif
    from aspose.foundation.images.imageutil_partial_part_3 import is_jpeg
    from aspose.foundation.images.jpeg.jpegreader import JpegReader
    from aspose.foundation.images.tiffdatareader import TiffDataReader
else:
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ExifOrientation = _lazy_import(globals(), 'ExifOrientation', 'aspose.foundation.images.exiforientation', 'ExifOrientation')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    is_exif_data = _lazy_import(globals(), 'is_exif_data', 'aspose.foundation.images.imageutil_partial_part_1', 'is_exif_data')
    get_image_type = _lazy_import(globals(), 'get_image_type', 'aspose.foundation.images.imageutil_partial_part_3', 'get_image_type')
    JpegReader = _lazy_import(globals(), 'JpegReader', 'aspose.foundation.images.jpeg.jpegreader', 'JpegReader')
    TiffDataReader = _lazy_import(globals(), 'TiffDataReader', 'aspose.foundation.images.tiffdatareader', 'TiffDataReader')


def get_16_bit_data(data: list[int], index: int) -> int:
    if index < 0 or index + 1 >= len(data):
        raise IndexOutOfRangeException()
    return (data[index] & 0xFF) | ((data[index + 1] & 0xFF) << 8)


def get_24_bit_data(data: list[int], index: int) -> int:
    low = get_16_bit_data(data, index)
    if index + 2 >= len(data):
        raise IndexOutOfRangeException()
    return low | ((data[index + 2] & 0xFF) << 16)


@overload
def get_gif_size(imageBytes: list[int], /) -> ImageSizeCore: ...
@overload
def get_gif_size(imageStream: typing.IO[bytes], /) -> ImageSizeCore: ...
def get_gif_size(imageBytes: list[int] | typing.IO[bytes], /) -> ImageSizeCore:
    if isinstance(imageBytes, (list, bytes, bytearray, memoryview)):
        with MemoryStream(imageBytes) as stream:
            return get_gif_size(stream)
    image_stream = imageBytes
    image_stream.seek(6)
    reader = BinaryReader(image_stream)
    width = reader.read_u_int_16()
    height = reader.read_u_int_16()
    # RK We need to check the GIF specification, if resolution is specified, the we should read it.
    return ImageSizeCore.create_with_resolution(width, height, 0.0)


def get_ico_size(imageStream: typing.IO[bytes], imageIndex: int) -> ImageSizeCore:
    reader = BinaryReader(imageStream)

    reserved = reader.read_u_int_16()
    type_ = reader.read_u_int_16()
    nr_entries = reader.read_u_int_16()

    if imageIndex < 0 or imageIndex >= nr_entries:
        raise ArgumentException(
            "Couldn't extract image with index " + str(imageIndex)
            + " from .ico file, because it contains only " + str(nr_entries) + " image(s).")

    for i in range(nr_entries):
        width = reader.read_byte()
        height = reader.read_byte()
        # Ignore nrColorPalette.
        reader.read_byte()
        reserved_byte = reader.read_byte()
        nr_color_panes = reader.read_u_int_16()
        # Ignore bitsPerPixel.
        reader.read_u_int_16()
        # Ignore sizeInBytes.
        reader.read_u_int_32()
        # Ignore offset.
        reader.read_u_int_32()
        if i == imageIndex:
            return ImageSizeCore.create_with_resolution(width, height, imageconstants.StandardResolution)

    raise InvalidOperationException("Couldn't extract BMP/PNG image from .ico file.")


@overload
def get_jpeg_orientation(imageBytes: list[int], /) -> ExifOrientation: ...
@overload
def get_jpeg_orientation(imageStream: typing.IO[bytes], /) -> ExifOrientation: ...
def get_jpeg_orientation(imageBytes: list[int] | typing.IO[bytes], /) -> ExifOrientation:
    if isinstance(imageBytes, (list, bytes, bytearray, memoryview)):
        with MemoryStream(imageBytes) as stream:
            return get_jpeg_orientation(stream)
    image_stream = imageBytes
    # Method logic changes current stream position.
    orientation = ExifOrientation.Horizontal

    try:
        reader = BigEndianBinaryReader(image_stream)
        jpeg_reader = JpegReader(reader)
        # Skip SOI (Start of Image Marker).
        jpeg_reader.go_to_next_marker()

        # Process segments of the JPEG file.
        while jpeg_reader.go_to_next_marker():
            if jpeg_reader.is_eoi_marker:
                break

            segment_length = reader.read_u_int_16()
            next_marker_position = image_stream.tell() + segment_length - 2

            # EXIF segment.
            if jpeg_reader.current_marker == JpegReader.MarkerExif and is_exif_data(reader):
                data_reader = TiffDataReader(reader)
                orientation = data_reader.orientation
                break

            # Proceed to the next segment.
            image_stream.seek(next_marker_position)
    except EndOfStreamException:
        # Ignore end of stream i.e. may be invalid file. And return default value.
        pass

    return orientation


def get_web_p_size(imageStream: typing.IO[bytes]) -> ImageSizeCore:
    header_size = 30

    width = 0
    height = 0

    reader = BinaryReader(imageStream)
    data = reader.read_bytes(header_size)
    image_format = Encoding.ASCII.get_string(data, 12, 4)

    if image_format == "VP8 ":
        width = get_16_bit_data(data, 26) & 0x3FFF
        height = get_16_bit_data(data, 28) & 0x3FFF
    elif image_format == "VP8X":
        width = 1 + get_24_bit_data(data, 24)
        height = 1 + get_24_bit_data(data, 27)
    elif image_format == "VP8L":
        first_bytes = get_16_bit_data(data, 21)
        width = 1 + (first_bytes & 0x3FFF)
        last_two_digits = (first_bytes & 0xC000) >> 14
        height = 1 + ((get_16_bit_data(data, 23) & 0xFFF) << 2 | last_two_digits)
    else:
        # The WebP file is broken and contains no size information or has invalid encoding format.
        return ImageSizeCore.create_empty()

    imageStream.seek(imageStream.tell() - header_size)

    return ImageSizeCore.create_with_resolution(width, height, imageconstants.StandardResolution)


@overload
def is_cmyk_or_ycck(imageBytes: list[int], /) -> bool: ...
@overload
def is_cmyk_or_ycck(imageStream: typing.IO[bytes], /) -> bool: ...
def is_cmyk_or_ycck(imageBytes: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(imageBytes, (list, bytes, bytearray, memoryview)):
        with MemoryStream(imageBytes) as ms:
            return is_cmyk_or_ycck(ms)
    image_stream = imageBytes

    if get_image_type(image_stream) != FileFormat.Jpeg:
        return False

    save_pos = image_stream.tell()

    has_app14_marker = False
    # ap12 value of APP14 marker must be 0, 1 or 2. 8 means the value was not read.
    ap12_value = 8
    # Components value of SOF must be 1, 3 or 4. 8 means the value was not read.
    components = 8

    try:
        reader = BigEndianBinaryReader(image_stream)
        jpeg_reader = JpegReader(reader)

        # Skip SOI.
        jpeg_reader.go_to_next_marker()

        jpeg_reader.go_to_next_marker()
        # Search for SOF.
        # RK Values 0xFFC0 to 0xFFCF are all SOF (Start of Frame Markers) except 0xFFC4 and 0xFFCC.
        while ((jpeg_reader.current_marker & 0xFFF0) != 0xFFC0
               or jpeg_reader.current_marker == 0xFFC4
               or jpeg_reader.current_marker == 0xFFCC):
            if jpeg_reader.current_marker == 0xFFEE:
                # APP14 marker.
                app14_field_length = reader.read_u_int_16()
                # The first five bytes are the zero-terminated string "Adobe".
                adobe = Encoding.UTF8.get_string(reader.read_bytes(5))

                # Shift to ap12.
                reader.read_bytes(5)

                # Read the ap12 value.
                ap12_value = reader.read_byte()
                has_app14_marker = adobe == "Adobe"

                image_stream.seek(app14_field_length - 13, os.SEEK_CUR)
                jpeg_reader.go_to_next_marker()
                continue

            field_length = reader.read_u_int_16()
            image_stream.seek(field_length - 2, os.SEEK_CUR)

            jpeg_reader.go_to_next_marker()

        # WORDSNET-24845: such pictures are CMYK when the marker is 0xFFC2.
        if (jpeg_reader.current_marker == 0xFFC0
                or jpeg_reader.current_marker == 0xFFC1
                or jpeg_reader.current_marker == 0xFFC2):
            # Skip field length.
            reader.read_u_int_16()
            # Skip the sample precision field.
            reader.read_byte()
            # Skip image height from a frame segment.
            reader.read_u_int_16()
            # Skip image width from a frame segment.
            reader.read_u_int_16()
            # Read number of components.
            components = reader.read_byte()
    except Exception:
        # In case of reading problems silent exception and assume the image is not CMYK or YCCK.
        return False
    finally:
        image_stream.seek(save_pos)

    # If there are 4 components it is likely to be CMYK or YCCK image.
    # Another check. If there is APP14 marker and AP12 value of this marker is 0(CMYK) or 2(YCCK).
    if (components == 4 and not has_app14_marker) or (
            components == 4 and has_app14_marker and (ap12_value == 0 or ap12_value == 2)):
        return True

    # Otherwise assume the image is not CMYK or YCCK and can be used as is in PDF.
    return False