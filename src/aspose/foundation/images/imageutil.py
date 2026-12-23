from aspose.foundation.images.imageutil_partial_part_1 import get_pict_size, get_png_size, is_bitmap_too_big_for_system, is_exif_data, is_pict, is_standard_metafile, prepend_wmf_placeable_header, save_jpeg_resolution_jfif
from aspose.foundation.images.imageutil_partial_part_2 import convert_to_bmp_format, convert_to_png, get_jpeg_size, get_tiff_size, is_16_bpp_rgb_tiff, is_mov, is_svg, is_web_p, read_resolution_exif, read_resolution_jfif
from aspose.foundation.images.imageutil_partial_part_3 import get_image_type, is_bmp, is_dib, is_emf, is_gif, is_ico, is_image, is_jpeg, is_pdf, is_pict_file, is_placeable_metafile, is_png, is_tiff
from aspose.foundation.images.imageutil_partial_part_4 import get_16_bit_data, get_24_bit_data, get_gif_size, get_ico_size, get_jpeg_orientation, get_web_p_size, is_cmyk_or_ycck
from aspose.foundation.images.imageutil_partial_part_5 import build_bmp, build_color_table_data, ddb_to_bmp, get_bmp_size, get_color_table, get_image_size, get_metafile_size, get_palette_size, is_metafile, prepend_bmp_header
import math
import threading
import typing

from aspose.foundation.io import bigendianbinaryreader
from aspose.foundation.io import bigendianbinarywriter
from aspose.foundation.skia.images.pal import bitmapdatapal
from aspose.foundation.skia.images.pal import bitmappal
from aspose.foundation.crypto import crc32
from aspose.foundation.drawing import drcolorutil
from aspose.foundation.base import imageconstants
from aspose.foundation.images import imageutil_partial_part_1
from aspose.foundation.images import imageutil_partial_part_2
from aspose.foundation.images import imageutil_partial_part_3
from aspose.foundation.images import imageutil_partial_part_4
from aspose.foundation.images import imageutil_partial_part_5
from aspose.foundation.io import streamutil
from aspose.foundation.common import systempal
from dotnet.encoding import BinaryWriter, Encoding, MemoryStream, streams
from aspose.foundation.images.imagesizecore import ImageSizeCore


__no_image_cache_sync_root: threading.RLock = threading.RLock()
__no_image_cache: list[int] | None = None


def _double_to_int32(value: float) -> int:
    # C# (int) cast of a double: truncates toward zero and saturates; NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _to_int16(value: int) -> int:
    # C# (short) cast of an integer: keeps the low 16 bits.
    return ((value + 2 ** 15) & 0xFFFF) - 2 ** 15


def _to_int32(value: int) -> int:
    # C# (int) cast of an integer: keeps the low 32 bits.
    return ((value + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31


def can_be_xml(stream: typing.IO[bytes]) -> bool:
    # Xml can starts with space/tab/linefeed.
    # 200 first bytes should be enough for common xml.
    # Valid xml must have the first significant char '<', no matter '<?' or '<svg_or_anyxmltag'.
    # Another point is that false positive is acceptable, and false negative is not.
    # If check individual chars, not the whole string, we don't care about byte order and UTF-8/16/32.
    max_length = 200
    stream_length = streams.length(stream)
    data_length = max_length if stream_length > max_length else stream_length
    data = [0] * 200
    streamutil.read(stream, data, 0, data_length)
    stream.seek(0)

    for i in range(data_length):
        tmp = data[i]

        if is_ignored_value(tmp):
            continue

        return tmp == 0x3C

    return False


def convert_pp_ito_ppm(resolution: float) -> int:
    # Defines meter to unit conversion coefficient.
    meters_in_inch = 0.0254

    return round(resolution / meters_in_inch)


def dpi_to_ppm(dpi: float) -> int:
    return _double_to_int32(dpi * imageconstants.InchesPerMeter)


def get_no_image_bytes() -> list[int]:
    global __no_image_cache
    # double-checked locking pattern.
    if __no_image_cache is None:
        with __no_image_cache_sync_root:
            if __no_image_cache is None:
                stream = systempal.fetch_resource_stream("Aspose.Resources.NoImage.png")
                with stream:
                    __no_image_cache = streamutil.copy_stream_to_byte_array(stream)

    return __no_image_cache


def get_no_image_stream() -> typing.IO[bytes]:
    return MemoryStream(get_no_image_bytes())


def get_wmf_placeable_header(imageSize: ImageSizeCore) -> list[int]:
    with MemoryStream() as result:
        writer = BinaryWriter(result, Encoding.unicode)

        checksum = 0

        magic_low = 0xCDD7
        magic_high = 0x9AC6
        writer.write_u_int_16(magic_low)  # magic number
        checksum ^= magic_low
        writer.write_u_int_16(magic_high)
        checksum ^= magic_high

        writer.write_int_16(0)  # handle
        checksum ^= 0

        writer.write_int_16(_to_int16(imageSize.left))
        checksum ^= imageSize.left

        writer.write_int_16(_to_int16(imageSize.top))
        checksum ^= imageSize.top

        writer.write_int_16(_to_int16(imageSize.right))
        checksum ^= imageSize.right

        writer.write_int_16(_to_int16(imageSize.bottom))
        checksum ^= imageSize.bottom

        # Lets write horizontal resolution.
        horizontal_resolution = _double_to_int32(imageSize.horizontal_resolution)
        writer.write_int_16(_to_int16(horizontal_resolution))  # units per inch
        checksum ^= horizontal_resolution

        writer.write_int_16(0)  # reserved
        checksum ^= 0
        writer.write_int_16(0)  # reserved
        checksum ^= 0

        writer.write_u_int_16(checksum & 0xFFFF)

        return result.to_array()


def has_alpha_channel(imageBytes: list[int]) -> bool:
    # Platform-specific code is moved to BitmapPal.
    # Ideally we should write optimized low-level code here, something like GetImageSize().
    return bitmappal.BitmapPal.image_has_alpha_channel(imageBytes)


def is_ignored_value(value: int) -> bool:
    # Different byte order marks.
    # Insignificant symbols and nil.
    ignored = (0xFE, 0xFF, 0xEF, 0xBB, 0xBF, 0x00, ord('\r'), ord('\n'), ord('\t'), ord(' '))

    for item in ignored:
        if item == value:
            return True

    return False


def is_image_colored(imageBytes: list[int]) -> bool:
    with bitmappal.BitmapPal(imageBytes) as bitmap:
        with bitmap.convert_to_32_bpp_argb() as bitmap_argb:
            bitmap_data = bitmap_argb.lock_bits()
            pixel_count = len(bitmap_data.argb_data) // 4

            for i in range(pixel_count):
                r = bitmap_data.get_r(i)
                g = bitmap_data.get_g(i)
                b = bitmap_data.get_b(i)

                rg = abs(r - g)
                gb = abs(g - b)
                br = abs(b - r)

                color_diff = max(rg, max(gb, br))
                if color_diff > drcolorutil.ColorDifferenceThreshold:
                    bitmap_data.unlock_bits()
                    return True

            bitmap_data.unlock_bits()

    return False


def ppm_to_dpi(pixelsPerMeter: int) -> float:
    return float(pixelsPerMeter) / imageconstants.InchesPerMeter


def save_png_resolution(inputStream: typing.IO[bytes], outputStream: typing.IO[bytes], horizontalResolution: float, verticalResolution: float) -> None:
    inputStream.seek(0)

    br = bigendianbinaryreader.BigEndianBinaryReader(inputStream)
    bw = bigendianbinarywriter.BigEndianBinaryWriter(outputStream)

    # Read/write png signature
    b = br.read_bytes(8)
    bw.write_bytes(b, 0, 8)

    # Flags that pHYs chunk already present or written in data
    p_hys_written = False

    # Start chunk read/write cycle
    while True:
        length = br.read_u_int_32()  # Read chunk length
        cname = br.read_bytes(4)  # Read chunk name
        data = br.read_bytes(_to_int32(length))  # Read chunk data
        crc = br.read_u_int_32()  # Read CRC

        sname = Encoding.ASCII.get_string(cname)

        # Check if pixel dimensions chunk already stored in file
        if sname == "pHYs":
            p_hys_written = True

        # According to PNG 1.2 specification pHYs chunk should be before IDAT chunk
        # Png file may contain several IDAT chunks.
        # So if IDAT chunk in process and pHYs is not already present/written write them
        if sname == "IDAT" and not p_hys_written:
            # always 9 bytes length
            bw.write_u_int_32(9)

            with MemoryStream() as memory_stream:
                phys_bw = bigendianbinarywriter.BigEndianBinaryWriter(memory_stream)

                # pHYs chunk signature
                phys_bw.write_bytes([ord('p'), ord('H'), ord('Y'), ord('s')], 0, 4)
                phys_bw.write_u_int_32(convert_pp_ito_ppm(horizontalResolution))
                phys_bw.write_u_int_32(convert_pp_ito_ppm(verticalResolution))
                # Meter unit
                phys_bw.write_byte(1)
                phys_bw.flush()

                buffer = memory_stream.get_buffer()
                bw.write_bytes(buffer, 0, _to_int32(memory_stream.length))

                # Write CRC
                bw.write_u_int_32(crc32.compute_crc(buffer, 0, _to_int32(memory_stream.length)))

            p_hys_written = True

        # Copy chunk that has been recently read into output stream
        bw.write_u_int_32(length)
        bw.write_bytes(cname, 0, 4)
        bw.write_bytes(data, 0, _to_int32(length))
        bw.write_u_int_32(crc)

        # IEND is strictly last chunk in file
        if sname == "IEND":
            break

    bw.flush()