from __future__ import annotations
import typing
from typing import overload

from dotnet.exceptions import EndOfStreamException
from aspose.foundation.images.imageutil_partial_part_1 import is_pict, is_standard_metafile
from aspose.foundation.images.imageutil_partial_part_2 import is_mov, is_svg, is_web_p
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import compresseddata
    from aspose.foundation.base import fileformat
    from aspose.foundation.base import imageconstants
    from aspose.foundation.io import streamutil
    from aspose.foundation.images import tiffdatareader
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.base.fileformat import FileFormat
else:
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    fileformat = _lazy_import(globals(), 'fileformat', 'aspose.foundation.base', 'fileformat')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    tiffdatareader = _lazy_import(globals(), 'tiffdatareader', 'aspose.foundation.images', 'tiffdatareader')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


@overload
def get_image_type(data: list[int], /) -> FileFormat: ...
@overload
def get_image_type(stream: typing.IO[bytes], /) -> FileFormat: ...
def get_image_type(data: list[int] | typing.IO[bytes], /) -> FileFormat:
    if isinstance(data, list):
        if len(data) == 0:
            return fileformat.FileFormat.Unknown
        with MemoryStream(data) as memory:
            return get_image_type(compresseddata.get_stream(memory))
    stream = data
    if stream is None or streams.length(stream) == 0:
        return fileformat.FileFormat.Unknown

    save_pos = stream.tell()
    try:
        for check_fn, found in (
            (is_standard_metafile, fileformat.FileFormat.Wmf),
            (is_placeable_metafile, fileformat.FileFormat.Wmf),
            (is_emf, fileformat.FileFormat.Emf),
            (is_jpeg, fileformat.FileFormat.Jpeg),
            (is_png, fileformat.FileFormat.Png),
            (is_bmp, fileformat.FileFormat.Bmp),
            (is_pict, fileformat.FileFormat.Pict),
            # alexnosk: PICT can be represented also as a PICT file. check for it too.
            (is_pict_file, fileformat.FileFormat.Pict),
            (is_gif, fileformat.FileFormat.Gif),
            (is_tiff, fileformat.FileFormat.Tiff),
            (is_pdf, fileformat.FileFormat.Pdf),
            (is_svg, fileformat.FileFormat.Svg),
            (is_mov, fileformat.FileFormat.Mov),
            (is_ico, fileformat.FileFormat.Ico),
            (is_web_p, fileformat.FileFormat.WebP),
        ):
            check = check_fn(stream)
            stream.seek(save_pos)
            if check:
                return found
    except Exception:
        # WORDSNET-4996 Just ignore all unexpected troubles recognizing the image type.
        pass

    stream.seek(save_pos)
    return fileformat.FileFormat.Unknown


@overload
def is_bmp(data: list[int], /) -> bool: ...
@overload
def is_bmp(stream: typing.IO[bytes], /) -> bool: ...
def is_bmp(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_bmp(memory)
    reader = BinaryReader(data)
    try:
        # "BM" as the first two bytes.
        # We don't recognize other signatures as well as Windows 1.x device dependent bitmaps (DDB).
        sig = reader.read_u_int_16()
        if sig != 0x4D42:
            return False

        # Full file size if non-zero. This can be zero in files, means not specified.
        file_size = reader.read_u_int_32()

        # Reserved and should be zero in Windows. In OS/2 there are two hot-spot coordinates.
        # Let's don't check this otherwise we would have to guess what format version it is.
        reader.read_u_int_32()

        # I saw a file with image failing this condition. WORDSNET-4899.
        # Do we need a more precise test? First guess is no, since we hadn't trouble before WORDSNET-4899.
        data_offset = reader.read_u_int_32()
        if file_size != 0 and data_offset > file_size:
            return False

        # At this point we have read first 14 bytes which are the BITMAPFILEHEADER.
        # Bitmap info header size.
        # The very minimum it can be is 12 bytes (0x0C) for OS/2 v1.x.
        # If it is greater, then next minimum is 16 (0x10) since the last mandatory field is BPP.
        # Before reading any further field this length should be checked to properly handle OS/2 BMPs.
        bmih_os21x_size = 0x0C
        bmih_min_other_then_os21x_size = 0x10

        bmih_size = reader.read_u_int_32()
        is_os21x = bmih_size == bmih_os21x_size

        if not is_os21x and bmih_size < bmih_min_other_then_os21x_size:
            return False

        # Width and height.
        # In OS/2 1.x they are unsigned 16 bits long each. In OS/2 2.x - unsigned 32 bits.
        # In Windows always signed 32 bits.
        if is_os21x:
            reader.read_u_int_32()
        else:
            reader.read_int_32()
            reader.read_int_32()

        # Planes. Seems to be always 1 in any BMP dialect.
        planes = reader.read_u_int_16()
        if planes != 1:
            return False

        # Bits per pixel value is restricted to this subset.
        bits_per_pixel = reader.read_u_int_16()
        if bits_per_pixel in (1, 4, 8, 16, 24, 32):
            return True

        # If you suggest reading and checking more be aware of possible header size variations.
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return False


@overload
def is_dib(data: list[int], /) -> bool: ...
@overload
def is_dib(imageStream: typing.IO[bytes], /) -> bool: ...
def is_dib(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_dib(memory)
    image_stream = data
    pos = image_stream.tell()

    image_stream.seek(0)
    if streams.length(image_stream) < 2:  # sizeof(ushort)
        # The input buffer is too short.
        return False

    # Fairly primitive attempt to detect a DIB header.
    header = [0, 0]
    streamutil.read(image_stream, header, 0, 2)

    image_stream.seek(pos)

    size = header[0] | (header[1] << 8)
    return size == 40


def is_emf(imageStream: typing.IO[bytes]) -> bool:
    reader = BinaryReader(imageStream)

    # Detection needs at least 44 bytes.
    if not streamutil.has_enough_bytes_to_read(reader, 44):
        return False

    # For the EMF header record this value is always 00000001h
    record_type = reader.read_u_int_32()
    if record_type != 1:
        return False

    # Signature ID (always 0x464D4520)
    reader.base_stream.seek(40)
    signature = reader.read_u_int_32()
    if signature != 0x464D4520:
        return False

    return True


@overload
def is_gif(data: list[int], /) -> bool: ...
@overload
def is_gif(stream: typing.IO[bytes], /) -> bool: ...
def is_gif(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_gif(memory)
    reader = BinaryReader(data)

    if not streamutil.has_enough_bytes_to_read(reader, 4):  # Int32
        return False

    sig = reader.read_int_32() & 0x00FFFFFF
    return sig == 0x00464947  # 'GIF'


@overload
def is_ico(data: list[int], /) -> bool: ...
@overload
def is_ico(stream: typing.IO[bytes], /) -> bool: ...
def is_ico(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_ico(memory)
    reader = BinaryReader(data)
    try:
        reserved = reader.read_u_int_16()
        if reserved != 0:
            return False
        icon_type = reader.read_u_int_16()
        if icon_type != 1:
            return False
        nr_entries = reader.read_u_int_16()
        if nr_entries < 1:
            return False

        for _ in range(nr_entries):
            reader.read_byte()  # width
            reader.read_byte()  # height
            reader.read_byte()  # number of color palettes
            reserved_byte = reader.read_byte()  # reserved byte
            if reserved_byte != 0:
                return False
            nr_color_panes = reader.read_u_int_16()  # number of color planes
            if nr_color_panes != 0 and nr_color_panes != 1:
                return False
            reader.read_u_int_16()  # bits per pixel
            reader.read_u_int_32()  # size in bytes
            reader.read_u_int_32()  # offset
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return True


def is_image(fileFormat: FileFormat) -> bool:
    return fileFormat in (
        fileformat.FileFormat.Bmp,
        fileformat.FileFormat.Emf,
        fileformat.FileFormat.Gif,
        fileformat.FileFormat.Jpeg,
        fileformat.FileFormat.Png,
        fileformat.FileFormat.Tiff,
        fileformat.FileFormat.Wmf,
        fileformat.FileFormat.Pict,
        fileformat.FileFormat.Ico,
        fileformat.FileFormat.WebP,
        fileformat.FileFormat.Svg,
    )


@overload
def is_jpeg(data: list[int], /) -> bool: ...
@overload
def is_jpeg(stream: typing.IO[bytes], /) -> bool: ...
def is_jpeg(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_jpeg(memory)
    reader = BinaryReader(data)
    try:
        soi = reader.read_u_int_16()
        if soi != 0xD8FF:
            return False

        # For Jfif further bytes will be:
        # 0xe0ff
        # 0x1000
        # 0x4649464a

        # For Exif further bytes will be
        # 0xe1ff
        # 0xef21
        # 0x66697845
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return True


@overload
def is_pdf(stream: typing.IO[bytes], /) -> bool: ...
@overload
def is_pdf(data: list[int], /) -> bool: ...
def is_pdf(stream: typing.IO[bytes] | list[int], /) -> bool:
    if not isinstance(stream, list):
        return is_pdf(streamutil.read_and_return(stream, 4))
    # First four bytes should be: 0x25 0x50 0x44 0x46 in hex format, in ASCII it's %PDF
    return (stream[0] == ord("%") and stream[1] == ord("P")
            and stream[2] == ord("D") and stream[3] == ord("F"))


@overload
def is_pict_file(data: list[int], /) -> bool: ...
@overload
def is_pict_file(data: typing.IO[bytes], /) -> bool: ...
def is_pict_file(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_pict_file(memory)
    # If data contains less than 512 bytes + 12import typing
from typing import overload

from aspose.foundation.common import compresseddata
from aspose.foundation.base import fileformat
from aspose.foundation.base import imageconstants
from aspose.foundation.io import streamutil
from aspose.foundation.images import tiffdatareader
from dotnet.encoding import BinaryReader, MemoryStream, streams
from dotnet.exceptions import EndOfStreamException
from aspose.foundation.base.fileformat import FileFormat
from aspose.foundation.images.imageutil_partial_part_1 import is_pict, is_standard_metafile
from aspose.foundation.images.imageutil_partial_part_2 import is_mov, is_svg, is_web_p


@overload
def get_image_type(data: list[int], /) -> FileFormat: ...
@overload
def get_image_type(stream: typing.IO[bytes], /) -> FileFormat: ...
def get_image_type(data: list[int] | typing.IO[bytes], /) -> FileFormat:
    if isinstance(data, list):
        if len(data) == 0:
            return fileformat.FileFormat.Unknown
        with MemoryStream(data) as memory:
            return get_image_type(compresseddata.get_stream(memory))
    stream = data
    if stream is None or streams.length(stream) == 0:
        return fileformat.FileFormat.Unknown
    save_pos = stream.tell()
    try:
        for check_fn, found in (
            (is_standard_metafile, fileformat.FileFormat.Wmf),
            (is_placeable_metafile, fileformat.FileFormat.Wmf),
            (is_emf, fileformat.FileFormat.Emf),
            (is_jpeg, fileformat.FileFormat.Jpeg),
            (is_png, fileformat.FileFormat.Png),
            (is_bmp, fileformat.FileFormat.Bmp),
            (is_pict, fileformat.FileFormat.Pict),
            (is_pict_file, fileformat.FileFormat.Pict),
            (is_gif, fileformat.FileFormat.Gif),
            (is_tiff, fileformat.FileFormat.Tiff),
            (is_pdf, fileformat.FileFormat.Pdf),
            (is_svg, fileformat.FileFormat.Svg),
            (is_mov, fileformat.FileFormat.Mov),
            (is_ico, fileformat.FileFormat.Ico),
            (is_web_p, fileformat.FileFormat.WebP),
        ):
            check = check_fn(stream)
            stream.seek(save_pos)
            if check:
                return found
    except Exception:
        # WORDSNET-4996: unexpected troubles recognizing the image type are ignored.
        pass
    stream.seek(save_pos)
    return fileformat.FileFormat.Unknown


@overload
def is_bmp(data: list[int], /) -> bool: ...
@overload
def is_bmp(stream: typing.IO[bytes], /) -> bool: ...
def is_bmp(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_bmp(memory)
    reader = BinaryReader(data)
    try:
        # "BM" as the first two bytes.
        if reader.read_u_int_16() != 0x4D42:
            return False
        file_size = reader.read_u_int_32()
        reader.read_u_int_32()  # reserved
        data_offset = reader.read_u_int_32()
        if file_size != 0 and data_offset > file_size:
            return False
        bmih_size = reader.read_u_int_32()
        is_os21x = bmih_size == 0x0C
        if not is_os21x and bmih_size < 0x10:
            return False
        if is_os21x:
            reader.read_u_int_32()
        else:
            reader.read_int_32()
            reader.read_int_32()
        if reader.read_u_int_16() != 1:  # planes
            return False
        bits_per_pixel = reader.read_u_int_16()
        if bits_per_pixel in (1, 4, 8, 16, 24, 32):
            return True
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return False


@overload
def is_dib(data: list[int], /) -> bool: ...
@overload
def is_dib(imageStream: typing.IO[bytes], /) -> bool: ...
def is_dib(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_dib(memory)
    image_stream = data
    pos = image_stream.tell()
    image_stream.seek(0)
    if streams.length(image_stream) < 2:
        # The input buffer is too short.
        return False
    header = [0, 0]
    streamutil.read(image_stream, header, 0, 2)
    image_stream.seek(pos)
    size = header[0] | (header[1] << 8)
    return size == 40


def is_emf(imageStream: typing.IO[bytes]) -> bool:
    reader = BinaryReader(imageStream)
    # Detection needs at least 44 bytes.
    if not streamutil.has_enough_bytes_to_read(reader, 44):
        return False
    # For the EMF header record this value is always 00000001h
    if reader.read_u_int_32() != 1:
        return False
    # Signature ID (always 0x464D4520)
    reader.base_stream.seek(40)
    if reader.read_u_int_32() != 0x464D4520:
        return False
    return True


@overload
def is_gif(data: list[int], /) -> bool: ...
@overload
def is_gif(stream: typing.IO[bytes], /) -> bool: ...
def is_gif(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_gif(memory)
    reader = BinaryReader(data)
    if not streamutil.has_enough_bytes_to_read(reader, 4):
        return False
    sig = reader.read_int_32() & 0x00FFFFFF
    return sig == 0x00464947  # 'GIF'


@overload
def is_ico(data: list[int], /) -> bool: ...
@overload
def is_ico(stream: typing.IO[bytes], /) -> bool: ...
def is_ico(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_ico(memory)
    reader = BinaryReader(data)
    try:
        if reader.read_u_int_16() != 0:
            return False
        if reader.read_u_int_16() != 1:
            return False
        nr_entries = reader.read_u_int_16()
        if nr_entries < 1:
            return False
        for _ in range(nr_entries):
            reader.read_byte()  # width
            reader.read_byte()  # height
            reader.read_byte()  # number of color palettes
            if reader.read_byte() != 0:  # reserved byte
                return False
            nr_color_planes = reader.read_u_int_16()
            if nr_color_planes != 0 and nr_color_planes != 1:
                return False
            reader.read_u_int_16()  # bits per pixel
            reader.read_u_int_32()  # size in bytes
            reader.read_u_int_32()  # offset
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return True


def is_image(fileFormat: FileFormat) -> bool:
    return fileFormat in (
        fileformat.FileFormat.Bmp,
        fileformat.FileFormat.Emf,
        fileformat.FileFormat.Gif,
        fileformat.FileFormat.Jpeg,
        fileformat.FileFormat.Png,
        fileformat.FileFormat.Tiff,
        fileformat.FileFormat.Wmf,
        fileformat.FileFormat.Pict,
        fileformat.FileFormat.Ico,
        fileformat.FileFormat.WebP,
        fileformat.FileFormat.Svg,
    )


@overload
def is_jpeg(data: list[int], /) -> bool: ...
@overload
def is_jpeg(stream: typing.IO[bytes], /) -> bool: ...
def is_jpeg(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_jpeg(memory)
    reader = BinaryReader(data)
    try:
        if reader.read_u_int_16() != 0xD8FF:
            return False
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return True


@overload
def is_pdf(stream: typing.IO[bytes], /) -> bool: ...
@overload
def is_pdf(data: list[int], /) -> bool: ...
def is_pdf(stream: typing.IO[bytes] | list[int], /) -> bool:
    if not isinstance(stream, list):
        return is_pdf(streamutil.read_and_return(stream, 4))
    # First four bytes: 0x25 0x50 0x44 0x46 in hex, in ASCII %PDF
    return (stream[0] == ord("%") and stream[1] == ord("P")
            and stream[2] == ord("D") and stream[3] == ord("F"))


@overload
def is_pict_file(data: list[int], /) -> bool: ...
@overload
def is_pict_file(data: typing.IO[bytes], /) -> bool: ...
def is_pict_file(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_pict_file(memory)
    # If data contains less than 512 bytes + 12 bytes header it cannot be pict.
    if streams.length(data) <= imageconstants.PictHeaderLength + 12:
        return False
    data.seek(imageconstants.PictHeaderLength)
    return is_pict(data)


@overload
def is_placeable_metafile(imageBytes: list[int], /) -> bool: ...
@overload
def is_placeable_metafile(imageStream: typing.IO[bytes], /) -> bool: ...
def is_placeable_metafile(imageBytes: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(imageBytes, list):
        with MemoryStream(imageBytes) as memory:
            return is_placeable_metafile(memory)
    reader = BinaryReader(imageBytes)
    # Detection needs at least 6 bytes.
    if not streamutil.has_enough_bytes_to_read(reader, 6):
        return False
    # Magic number (always 9AC6CDD7h)
    if reader.read_u_int_32() != 0x9AC6CDD7:
        return False
    # Metafile HANDLE number (always 0)
    if reader.read_int_16() != 0:
        return False
    return True


@overload
def is_png(data: list[int], /) -> bool: ...
@overload
def is_png(stream: typing.IO[bytes], /) -> bool: ...
def is_png(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as memory:
            return is_png(memory)
    reader = BinaryReader(data)
    try:
        if reader.read_u_int_32() != 0x474E5089:
            return False
        if reader.read_u_int_32() != 0x0A1A0A0D:
            return False
    except EndOfStreamException:
        # The input stream is too short.
        return False
    return True


@overload
def is_tiff(data: list[int], /) -> bool: ...
@overload
def is_tiff(stream: typing.IO[bytes], /) -> bool: ...
def is_tiff(data: list[int] | typing.IO[bytes], /) -> bool:
    return tiffdatareader.TiffDataReader.is_tiff(data)