from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import ziputilpal
    from aspose.foundation.common.zipmethod import ZipMethod
    from aspose.foundation.images import imageutil
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    ziputilpal = _lazy_import(globals(), 'ziputilpal', 'aspose.foundation.common', 'ziputilpal')
    ZipMethod = _lazy_import(globals(), 'ZipMethod', 'aspose.foundation.common.zipmethod', 'ZipMethod')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


def is_image_packed(imageBytes: list[int]) -> bool:
    from aspose.words_foss.rw.vml import vmlutil

    # I have seen this header as 1F 8B 08 00 00 00 00 00 02 0B
    #                   and also 1F 8B 08 00 00 00 00 00 04 0B
    # As I do not know the format of this header I will check only first four bytes.
    # I think it is safe and reliable enough, at least for now.
    number_of_bytes_to_check = 4

    if imageBytes is None or len(imageBytes) < number_of_bytes_to_check:
        return False

    header = vmlutil.__packed_image_header
    for i in range(number_of_bytes_to_check):
        if imageBytes[i] != header[i]:
            return False

    return True


def is_word_art(shapeType: ShapeType, isGeoTextOn: bool) -> bool:
    if shapeType in (
        ShapeType.NonPrimitive,
        ShapeType.TextSimple,
        ShapeType.TextOctagon,
        ShapeType.TextHexagon,
        ShapeType.TextCurve,
        ShapeType.TextWave,
        ShapeType.TextRing,
        ShapeType.TextOnCurve,
        ShapeType.TextOnRing,
        ShapeType.TextPlainText,
        ShapeType.TextStop,
        ShapeType.TextTriangle,
        ShapeType.TextTriangleInverted,
        ShapeType.TextChevron,
        ShapeType.TextChevronInverted,
        ShapeType.TextRingInside,
        ShapeType.TextRingOutside,
        ShapeType.TextArchUpCurve,
        ShapeType.TextArchDownCurve,
        ShapeType.TextCircleCurve,
        ShapeType.TextButtonCurve,
        ShapeType.TextArchUpPour,
        ShapeType.TextArchDownPour,
        ShapeType.TextCirclePour,
        ShapeType.TextButtonPour,
        ShapeType.TextCurveUp,
        ShapeType.TextCurveDown,
        ShapeType.TextCascadeUp,
        ShapeType.TextCascadeDown,
        ShapeType.TextWave1,
        ShapeType.TextWave2,
        ShapeType.TextWave3,
        ShapeType.TextWave4,
        ShapeType.TextInflate,
        ShapeType.TextDeflate,
        ShapeType.TextInflateBottom,
        ShapeType.TextDeflateBottom,
        ShapeType.TextInflateTop,
        ShapeType.TextDeflateTop,
        ShapeType.TextDeflateInflate,
        ShapeType.TextDeflateInflateDeflate,
        ShapeType.TextFadeRight,
        ShapeType.TextFadeLeft,
        ShapeType.TextFadeUp,
        ShapeType.TextFadeDown,
        ShapeType.TextSlantUp,
        ShapeType.TextSlantDown,
        ShapeType.TextCanUp,
        ShapeType.TextCanDown,
    ):
        return isGeoTextOn
    return False


def pack_image(imageBytes: list[int]) -> list[int]:
    from aspose.words_foss.rw.vml import vmlutil

    imageBytes = ziputilpal.deflate(imageBytes, ZipMethod.Deflate)

    header = vmlutil.__packed_image_header
    packed_image_bytes = [0] * (len(imageBytes) + len(header))
    for i in range(len(imageBytes)):
        packed_image_bytes[len(header) + i] = imageBytes[i]

    for i in range(len(header)):
        packed_image_bytes[i] = header[i]

    return packed_image_bytes


def pack_pict_image(imageBytes: list[int]) -> list[int]:
    # PICT image bytes taken from DOC contain two blocks of data: header and body.
    # Header has length 0x22 and contains PICT image parameters,
    # such as length of uncompressed image file (Int32, goes first), width, height and some others.
    # Body is a zipped stream of image bytes.

    # Build uncompressed PICT image here.
    # It consists of the starter, which is 512 bytes long, and image data proper.
    image_stream = MemoryStream()
    writer = BinaryWriter(image_stream)

    # Write prefix.
    prefix = "MSOFFICE9.0"
    for ch in prefix:
        writer.write_byte(ord(ch) & 0xFF)

    writer.write_u_int_32(len(imageBytes))

    # Write image bytes.
    image_size = imageutil.get_pict_size(imageBytes)
    writer.write_int_32(image_size.left)
    writer.write_int_32(image_size.top)
    writer.write_int_32(image_size.right)
    writer.write_int_32(image_size.bottom)
    writer.write_int_32(image_size.width_emus)
    writer.write_int_32(image_size.height_emus)

    # This should be a size of compressed image bytes. Beats me why it should be stored here in uncompressed image.
    # Writing 0 seems to be ok.
    writer.write_u_int_32(0)

    # MS Word stores 0xfe00 here. Can be as well put to 0 as it seems nobody cares about it.
    writer.write_u_int_16(0xFE00)

    # Fill the rest of the starter bytes with 0. May be this is excessive and they are 0 anyway?
    for _ in range(467):
        writer.write_byte(0)

    # Write image bytes.
    writer.write_bytes(imageBytes)

    # Pack image into compressed form.
    return pack_image(image_stream.to_array())


def unpack_image(imageBytes: list[int]) -> list[int]:
    if is_image_packed(imageBytes):
        # Skip first 10 bytes of the header.
        image_stream = MemoryStream(imageBytes, 10, len(imageBytes) - 10)
        unpacked_image_bytes = ziputilpal.inflate(image_stream, 0, ZipMethod.Deflate)
        return unpacked_image_bytes

    return imageBytes


def unpack_pict_image(packedBytes: list[int]) -> list[int]:
    unpacked_bytes = unpack_image(packedBytes)

    # See PackPictImage. It seems there is a 512 bytes header. We don't need it in the model.
    length = len(unpacked_bytes) - 512
    if length < 0:
        # A negative array size throws in .NET.
        raise OverflowError("Arithmetic operation resulted in an overflow.")

    image_bytes = list(unpacked_bytes[512:])
    return image_bytes