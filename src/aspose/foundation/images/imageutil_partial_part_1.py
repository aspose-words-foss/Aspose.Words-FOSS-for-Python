from __future__ import annotations
import os
import typing
from typing import overload

from dotnet.exceptions import EndOfStreamException
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.images.jpeg.jpegreader import JpegReader
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    BigEndianBinaryWriter = _lazy_import(globals(), 'BigEndianBinaryWriter', 'aspose.foundation.io.bigendianbinarywriter', 'BigEndianBinaryWriter')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    JpegReader = _lazy_import(globals(), 'JpegReader', 'aspose.foundation.images.jpeg.jpegreader', 'JpegReader')


@overload
def get_pict_size(imageBytes: list[int], /) -> ImageSizeCore: ...
@overload
def get_pict_size(imageStream: typing.IO[bytes], /) -> ImageSizeCore: ...
def get_pict_size(imageBytes: list[int] | typing.IO[bytes], /) -> ImageSizeCore:
    if imageBytes is None or isinstance(imageBytes, list):
        with MemoryStream(imageBytes) as image_stream:
            return get_pict_size(image_stream)
    image_stream = imageBytes
    reader = BinaryReader(image_stream)

    # First goes file length to ushort. Skip.
    reader.read_u_int_16()

    top = bitutil.swap_int_16(reader.read_int_16())
    left = bitutil.swap_int_16(reader.read_int_16())
    bottom = bitutil.swap_int_16(reader.read_int_16())
    right = bitutil.swap_int_16(reader.read_int_16())
    width_emus = convertutilcore.point_to_emu(float(right - left))
    height_emus = convertutilcore.point_to_emu(float(bottom - top))

    return ImageSizeCore.create_with_dimensions(left, top, right, bottom, width_emus, height_emus)


def get_png_size(stream: typing.IO[bytes]) -> ImageSizeCore:
    from aspose.foundation.images import imageutil

    reader = BigEndianBinaryReader(stream)

    signature_size = 8
    stream.seek(signature_size)

    width = 0
    height = 0
    h_res = 0.0
    v_res = 0.0

    # RK Need this flag to break the loop from within the switch.
    is_exit = False

    # Indicates that the size of image was already obtained.
    is_size_set = False

    while not is_exit and (stream.tell() < streams.length(stream)):
        chunk_length = reader.read_u_int_32()
        chunk_type = "".join(reader.read_byte_chars(4))

        if chunk_type == "IHDR":
            # Width: 4 bytes, Height: 4 bytes, then the other header fields.
            width = reader.read_int_32()
            height = reader.read_int_32()

            is_size_set = True

            # Seek back to the beginning of the chunk data.
            stream.seek(-(4 + 4), os.SEEK_CUR)
        elif chunk_type == "pHYs":
            # Pixels per unit, X and Y axis: 4 bytes each; unit specifier: 1 byte.
            pixels_per_unit_x = reader.read_u_int_32()
            pixels_per_unit_y = reader.read_u_int_32()
            unit_specifier = reader.read_byte()

            # Unit is the metre.
            if unit_specifier == 1:
                h_res = imageutil.ppm_to_dpi(pixels_per_unit_x)
                v_res = imageutil.ppm_to_dpi(pixels_per_unit_y)

            is_exit = True
        elif chunk_type == "IEND":
            # RK In one document PNG had extra 4 bytes at the end garbage,
            # so we have to exit by the end tag, not by reaching the end of the file.
            is_exit = True

        # Advance by the length of the chunk + CRC; uint arithmetic wraps.
        shift = (chunk_length + 4) & 0xFFFFFFFF

        # WORDSNET-17482, WORDSNET-18931: once the size is known, a corrupt length is ignored.
        if is_size_set and (stream.tell() + shift + 8 >= streams.length(stream)):
            break

        stream.seek(shift, os.SEEK_CUR)

    return ImageSizeCore.create_with_resolution(width, height, h_res, v_res)


def is_bitmap_too_big_for_system(width: int, height: int) -> bool:
    max_pixels = 20 * 1024 * 1024
    # WORDSNET-25310 Used long to avoid the loss of senior discharges
    size = width * height
    return size > max_pixels


def is_exif_data(reader: BigEndianBinaryReader) -> bool:
    # Read EXIF signature.
    sig = "".join(reader.read_byte_chars(6))
    return sig.startswith("Exif")


@overload
def is_pict(data: list[int], /) -> bool: ...
@overload
def is_pict(stream: typing.IO[bytes], /) -> bool: ...
def is_pict(data: list[int] | typing.IO[bytes], /) -> bool:
    if data is None or isinstance(data, list):
        with MemoryStream(data) as stream:
            return is_pict(stream)
    stream = data
    reader = BinaryReader(stream)
    try:
        # This is 16 byte size of the image. It is lame.
        # We've seen files longer than 64k. This value is simply a truncation of 32 bit.
        reader.read_u_int_16()  # SHORT

        # Top, left, bottom, right (big-endian).
        # Documentation says left, top, right, bottom, but stupid Mac stores y first, then x.
        reader.read_u_int_16()  # SHORT
        reader.read_u_int_16()  # SHORT
        reader.read_u_int_16()  # SHORT
        reader.read_u_int_16()  # SHORT

        version_operator = bitutil.swap_u_int_16(reader.read_u_int_16())
        # This is PICT V1.0
        if version_operator == 0x0111:
            # WORDSJAVA-1142 Missing ODT chart while saving to Png.
            # Skip the picSize records, then check picFrame (PICT v1.0) additionally.
            reader.read_u_int_16()  # WORD Picture size in bytes
            reader.read_u_int_16()  # WORD Image top
            reader.read_u_int_16()  # WORD Image left
            reader.read_u_int_16()  # WORD Image bottom
            reader.read_u_int_16()  # WORD Image right
            # Check picFrame
            return reader.read_byte() == 0x11 and reader.read_byte() == 0x01
        elif version_operator == 0x0011:
            version_number = bitutil.swap_u_int_16(reader.read_u_int_16())
            if version_number == 0x02FF:
                return True
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return False


@overload
def is_standard_metafile(imageBytes: list[int], /) -> bool: ...
@overload
def is_standard_metafile(imageStream: typing.IO[bytes], /) -> bool: ...
def is_standard_metafile(imageBytes: list[int] | typing.IO[bytes], /) -> bool:
    if imageBytes is None or isinstance(imageBytes, list):
        with MemoryStream(imageBytes) as image_stream:
            return is_standard_metafile(image_stream)
    image_stream = imageBytes

    # WORDSNET-7011 Resilience against too short image bytes.
    metafile_detection_chunk_size = 18
    if streams.length(image_stream) < metafile_detection_chunk_size:
        return False

    reader = BinaryReader(image_stream)

    # Type of metafile (0=memory, 1=disk)
    metafile_type = reader.read_int_16()
    if (metafile_type != 0) and (metafile_type != 1):
        return False

    # Size of header in WORDS (always 9)
    header_size = reader.read_int_16()
    if header_size != 9:
        return False

    # Version of Microsoft Windows used
    reader.read_int_16()

    # Total size of the metafile in WORDs
    reader.read_int_32()

    # Number of objects in the file
    reader.read_int_16()

    # The size of largest record in WORDs
    reader.read_int_32()

    # Not Used (always 0)
    unused = reader.read_int_16()
    if unused != 0:
        return False

    return True


@overload
def prepend_wmf_placeable_header(imageBytes: list[int], imageSize: ImageSizeCore, /) -> list[int]: ...
@overload
def prepend_wmf_placeable_header(stream: typing.IO[bytes], imageSize: ImageSizeCore, /) -> list[int]: ...
def prepend_wmf_placeable_header(imageBytes: list[int] | typing.IO[bytes], imageSize: ImageSizeCore, /) -> list[int]:
    from aspose.foundation.images import imageutil

    if imageBytes is None or isinstance(imageBytes, list):
        header = imageutil.get_wmf_placeable_header(imageSize)
        return list(header) + list(imageBytes)

    stream = imageBytes
    header = imageutil.get_wmf_placeable_header(imageSize)
    length = streams.length(stream)
    prepended = [0] * (len(header) + length)
    prepended[0:len(header)] = header
    read_count = streams.read(stream, prepended, len(header), length)
    return prepended


def save_jpeg_resolution_jfif(imageStream: typing.IO[bytes], horizontalResolution: float, verticalResolution: float) -> None:
    imageStream.seek(0)

    try:
        resolution_found = False

        reader = BigEndianBinaryReader(imageStream)
        jpeg_reader = JpegReader(reader)
        writer = BigEndianBinaryWriter(imageStream)

        # Skip SOI (Start of Image Marker).
        jpeg_reader.go_to_next_marker()

        # Process segments of the JPEG file.
        jpeg_reader.go_to_next_marker()
        while not resolution_found:
            segment_length = reader.read_u_int_16()
            next_marker_position = imageStream.tell() + segment_length - 2

            # APP0 Marker - possible JFIF segment.
            if jpeg_reader.current_marker == 0xFFE0:
                id_length = 5
                version_length = 2

                imageStream.seek(id_length + version_length, os.SEEK_CUR)

                # Write resolution unit and resolution values. 1 means dots per inch.
                # (ushort) of a double saturates: 0..65535, NaN gives 0.
                writer.write_byte(1)
                writer.write_u_int_16(int(min(65535, max(0, horizontalResolution))))
                writer.write_u_int_16(int(min(65535, max(0, verticalResolution))))

                resolution_found = True

            # Proceed to the next segment.
            imageStream.seek(next_marker_position)
            jpeg_reader.go_to_next_marker()
    except EndOfStreamException:
        # Seems to be broken Jpeg file or there is no JFIF segment. Do nothing with the image stream.
        pass