from __future__ import annotations
import os
import typing
from typing import overload

from dotnet.exceptions import EndOfStreamException, Exception, XmlException
from aspose.foundation.io.streamutil import copy_stream_to_byte_array
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.foundation.base.arrayutil import has_data
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.base.convertutilcore import inch_to_cm
    from dotnet.drawing import PointF
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.images.imageutil_partial_part_1 import is_exif_data
    from aspose.foundation.images.jpeg.jpegreader import JpegReader
    from aspose.foundation.images.jpeg.photoshopmetadatareader import read_resolution
    from aspose.foundation.images.tiffdatareader import TiffDataReader
    from aspose.foundation.images.tiffresolutionunitcore import TiffResolutionUnitCore
else:
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    has_data = _lazy_import(globals(), 'has_data', 'aspose.foundation.base.arrayutil', 'has_data')
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    inch_to_cm = _lazy_import(globals(), 'inch_to_cm', 'aspose.foundation.base.convertutilcore', 'inch_to_cm')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    is_exif_data = _lazy_import(globals(), 'is_exif_data', 'aspose.foundation.images.imageutil_partial_part_1', 'is_exif_data')
    JpegReader = _lazy_import(globals(), 'JpegReader', 'aspose.foundation.images.jpeg.jpegreader', 'JpegReader')
    read_resolution = _lazy_import(globals(), 'read_resolution', 'aspose.foundation.images.jpeg.photoshopmetadatareader', 'read_resolution')
    TiffDataReader = _lazy_import(globals(), 'TiffDataReader', 'aspose.foundation.images.tiffdatareader', 'TiffDataReader')
    TiffResolutionUnitCore = _lazy_import(globals(), 'TiffResolutionUnitCore', 'aspose.foundation.images.tiffresolutionunitcore', 'TiffResolutionUnitCore')


def convert_to_bmp_format(bitmap: BitmapPal) -> BitmapPal:
    # This memory stream will be disposed by the BitmapPal.
    stream = MemoryStream()
    bitmap.save(stream, FileFormat.Bmp)
    stream.position = 0
    return BitmapPal(stream)


@overload
def convert_to_png(imageStream: MemoryStream, /) -> list[int]: ...
@overload
def convert_to_png(imageBytes: list[int], /) -> list[int]: ...
def convert_to_png(imageStream: MemoryStream | list[int], /) -> list[int]:
    if isinstance(imageStream, list):
        with MemoryStream(imageStream) as stream:
            return convert_to_png(stream)

    # alexnosk: in .NET Standard the underlying object of BitmapPal is SKBitmap,
    # when create it from stream the stream is disposed. To avoid ObjectDisposedException,
    # check Is16BppRgbTiff before creating a BitmapPal.
    is_16_bpp_rgb_tiff_flag = is_16_bpp_rgb_tiff(imageStream)

    with BitmapPal(imageStream) as bitmap:
        with MemoryStream() as stream:
            # WORDSNET-3898 The system library method Image.Save() incorrectly exports images from the
            # 'Tiff' format with 16-bit per sample RGB color model to the 'Png' format.
            # However, it exports correctly such images to 'Bmp' format.
            if is_16_bpp_rgb_tiff_flag:
                with convert_to_bmp_format(bitmap) as bmp_bitmap:
                    bmp_bitmap.save(stream, FileFormat.Png)
            else:
                bitmap.save(stream, FileFormat.Png)

            return copy_stream_to_byte_array(stream)


def get_jpeg_size(imageStream: typing.IO[bytes]) -> ImageSizeCore:
    try:
        size_found = False
        height = 0
        width = 0
        resolution = PointF.empty

        reader = BigEndianBinaryReader(imageStream)
        jpeg_reader = JpegReader(reader)

        # Skip SOI (Start of Image Marker).
        jpeg_reader.go_to_next_marker()

        # Process segments of the JPEG file.
        jpeg_reader.go_to_next_marker()
        while not size_found:
            segment_length = reader.read_u_int_16()
            next_marker_position = imageStream.tell() + segment_length - 2

            # RK Values 0xFFC0 to 0xFFCF are all SOF (Start of Frame Markers) except 0xFFC4 and 0xFFCC.
            current_marker = jpeg_reader.current_marker
            if ((current_marker & 0xFFF0) == 0xFFC0 and
                    current_marker != 0xFFC4 and
                    current_marker != 0xFFCC):
                # Skip the sample precision field.
                reader.read_byte()
                # Read image size from a frame segment.
                height = reader.read_u_int_16()
                width = reader.read_u_int_16()
                size_found = True
            # APP0 Marker - possible JFIF segment.
            elif current_marker == 0xFFE0:
                resolution = read_resolution_jfif(reader, resolution)
            # APP1 Marker - possible EXIF segment.
            elif current_marker == 0xFFE1:
                resolution = read_resolution_exif(reader, resolution)
            # APP13 Photoshop image resource marker segment. (Saved as: IRB, 8BIM, IPTC)
            elif current_marker == 0xFFED and next_marker_position >= 0x30:
                resolution = read_resolution(reader, resolution)

            # Proceed to the next segment.
            imageStream.seek(next_marker_position)
            jpeg_reader.go_to_next_marker()

        return ImageSizeCore.create_with_resolution(width, height, resolution.x, resolution.y)
    except EndOfStreamException:
        # WORDSNET-10253 If we reach the end of file while looking for its size and resolution, it means that
        # the JPEG file is broken and contains no size information or has invalid segment structure.
        return ImageSizeCore.create_empty()


def get_tiff_size(imageStream: typing.IO[bytes]) -> ImageSizeCore:
    data_reader = TiffDataReader(imageStream)

    return ImageSizeCore.create_with_resolution(
        data_reader.image_width,
        data_reader.image_height,
        data_reader.image_x_resolution,
        data_reader.image_y_resolution)


def is_16_bpp_rgb_tiff(imageStream: MemoryStream) -> bool:
    from aspose.foundation.images import imageutil

    is_16_bpp_rgb = False
    pos = imageStream.position
    if imageutil.is_tiff(imageStream):
        imageStream.position = pos
        reader = TiffDataReader(imageStream)
        is_16_bpp_rgb = reader.is_16_bpp_rgb()

    imageStream.position = pos

    return is_16_bpp_rgb


@overload
def is_mov(data: list[int], /) -> bool: ...
@overload
def is_mov(stream: typing.IO[bytes], /) -> bool: ...
def is_mov(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        with MemoryStream(data) as data_stream:
            return is_mov(data_stream)

    stream = data
    header_size = 16

    # WORDSNET-13374.
    # Check if stream is long enough to have the MOV header.
    if stream.tell() + header_size > streams.length(stream):
        return False

    reader = BinaryReader(stream)
    t = Encoding.ASCII.get_string(reader.read_bytes(header_size), 4, 6)
    # Rewind stream position.
    stream.seek(stream.tell() - header_size)

    return t == "ftypqt"


@overload
def is_svg(data: list[int], /) -> bool: ...
@overload
def is_svg(stream: typing.IO[bytes], /) -> bool: ...
def is_svg(data: list[int] | typing.IO[bytes], /) -> bool:
    if isinstance(data, list):
        if not has_data(data):
            return False

        # Check and convert Java Expected Exception
        try:
            with MemoryStream(data) as data_stream:
                return is_svg(data_stream)
        except Exception:
            return False

    from aspose.foundation.images import imageutil

    stream = data

    # WORDSNET-21302 Fast check if the stream looks like an SVG XML. This reduces the number of exceptions we get
    # later when we try to parse the input as XML.
    if not imageutil.can_be_xml(stream):
        return False

    # Check if the root node is SVG.
    try:
        xml_reader = AnyXmlReader(stream)
        # WORDSNET-21024 We no longer check if the root node of the SVG image has an "xmlns" attribute with
        # the SVG namespace. Standalone SVG images without the namespace declaration are malformed but Aspose.Words
        # supports them.
        return xml_reader.local_name == "svg"
    except XmlException:
        return False


def is_web_p(stream: typing.IO[bytes]) -> bool:
    header_size = 4

    if stream.tell() + header_size > streams.length(stream):
        return False

    reader = BinaryReader(stream)
    t = Encoding.ASCII.get_string(reader.read_bytes(header_size), 0, 4)
    # Rewind stream position.
    stream.seek(stream.tell() - header_size)

    return t == "RIFF"


def read_resolution_exif(reader: BigEndianBinaryReader, resolution: PointF) -> PointF:
    if is_exif_data(reader):
        data_reader = TiffDataReader(reader)

        # RK This code is probably by VS. In this case I think tag 0x0128 ResolutionUnit should
        # also be parsed it could specify units per inch or per centimeter.
        # alexnosk: WORDSNET-5142 The problem occurred because resolution read from Exif is 0 dpi, there is no
        # actual value of resolution.
        # So default resolution was used. To resolve the problem check whether values read from Exif are not zeros.
        if data_reader.image_x_resolution > 0 and data_reader.image_y_resolution > 0:
            # Resolution are always stored in inches in our model.
            image_x_resolution = data_reader.image_x_resolution
            image_y_resolution = data_reader.image_y_resolution

            # WORDSNET-10356 If resolution units read from 'EXIF' are centimeters,
            # then we should convert it to inches for storing in the model.
            # In addition, we should take into account that relationship between
            # image size and resolution is inversed.
            if data_reader.image_resolution_unit == TiffResolutionUnitCore.Centimeter:
                image_x_resolution = inch_to_cm(image_x_resolution)
                image_y_resolution = inch_to_cm(image_y_resolution)

            resolution = PointF(float(image_x_resolution), float(image_y_resolution))

    return resolution


def read_resolution_jfif(reader: BigEndianBinaryReader, resolution: PointF) -> PointF:
    id_length = 5
    version_length = 2

    reader.base_stream.seek(id_length + version_length, os.SEEK_CUR)

    units = reader.read_byte()

    destiny_x = reader.read_u_int_16()
    destiny_y = reader.read_u_int_16()

    if units == 0:
        # No uints, aspect ratio, skip?
        pass
    elif units == 1:
        # Dots per inch.
        resolution = PointF(destiny_x, destiny_y)
    elif units == 2:
        # Dots per cm.
        cm_per_inch = 2.54
        resolution = PointF(float(destiny_x * cm_per_inch), float(destiny_y * cm_per_inch))
    else:
        # Bad value, skip.
        pass

    return resolution