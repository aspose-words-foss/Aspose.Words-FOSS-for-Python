from __future__ import annotations

import typing
from typing import overload

from dotnet.exceptions import EndOfStreamException
from aspose.foundation.base.imageconstants import StandardResolution
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.base.bitutil import swap_u_int_16
    from aspose.foundation.base.bitutil import swap_u_int_32
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.images.exiforientation import ExifOrientation
    from aspose.foundation.images.tiffcompressioncore import TiffCompressionCore
    from aspose.foundation.images.tiffinksetcore import TiffInkSetCore
    from aspose.foundation.images.tiffphotometricinterpretationcore import TiffPhotometricInterpretationCore
    from aspose.foundation.images.tiffplanarconfigurationcore import TiffPlanarConfigurationCore
    from aspose.foundation.images.tiffresolutionunitcore import TiffResolutionUnitCore
else:
    BigEndianBinaryReader = _lazy_import(globals(), 'BigEndianBinaryReader', 'aspose.foundation.io.bigendianbinaryreader', 'BigEndianBinaryReader')
    swap_u_int_16 = _lazy_import(globals(), 'swap_u_int_16', 'aspose.foundation.base.bitutil', 'swap_u_int_16')
    swap_u_int_32 = _lazy_import(globals(), 'swap_u_int_32', 'aspose.foundation.base.bitutil', 'swap_u_int_32')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ExifOrientation = _lazy_import(globals(), 'ExifOrientation', 'aspose.foundation.images.exiforientation', 'ExifOrientation')
    TiffCompressionCore = _lazy_import(globals(), 'TiffCompressionCore', 'aspose.foundation.images.tiffcompressioncore', 'TiffCompressionCore')
    TiffInkSetCore = _lazy_import(globals(), 'TiffInkSetCore', 'aspose.foundation.images.tiffinksetcore', 'TiffInkSetCore')
    TiffPhotometricInterpretationCore = _lazy_import(globals(), 'TiffPhotometricInterpretationCore', 'aspose.foundation.images.tiffphotometricinterpretationcore', 'TiffPhotometricInterpretationCore')
    TiffPlanarConfigurationCore = _lazy_import(globals(), 'TiffPlanarConfigurationCore', 'aspose.foundation.images.tiffplanarconfigurationcore', 'TiffPlanarConfigurationCore')
    TiffResolutionUnitCore = _lazy_import(globals(), 'TiffResolutionUnitCore', 'aspose.foundation.images.tiffresolutionunitcore', 'TiffResolutionUnitCore')


def _to_int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


class TiffDataReader:
    __default_samples_per_pixel: int = 1
    __default_number_of_inks: int = 4

    @overload
    def __init__(self, imageBytes: list[int], /) -> None: ...
    @overload
    def __init__(self, imageStream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, reader: BigEndianBinaryReader, /) -> None: ...
    def __init__(self, imageBytes: list[int] | typing.IO[bytes] | BigEndianBinaryReader, /) -> None:
        self.__tiff_data_offset: int = 0
        self.__width: int = 0
        self.__height: int = 0
        self.__orientation: int = 0
        self.__x_resolution: float = 0.0
        self.__y_resolution: float = 0.0
        self.__photometric_interpretation: TiffPhotometricInterpretationCore = TiffPhotometricInterpretationCore.Unspecified
        self.__resolution_unit: TiffResolutionUnitCore = TiffResolutionUnitCore.Inch
        self.__compression: TiffCompressionCore = TiffCompressionCore.None_
        self.__planar_configuration: TiffPlanarConfigurationCore = TiffPlanarConfigurationCore.Chunky
        self.__ink_set: TiffInkSetCore = TiffInkSetCore.Cmyk
        self.__samples_per_pixel: int = self.__default_samples_per_pixel
        self.__number_of_inks: int = self.__default_number_of_inks
        self.__bits_per_sample: list[int] = [0]

        if isinstance(imageBytes, BigEndianBinaryReader):
            reader = imageBytes
        elif isinstance(imageBytes, list):
            reader = BigEndianBinaryReader(MemoryStream(imageBytes))
        else:
            reader = BigEndianBinaryReader(imageBytes)

        self.__tiff_data_offset = reader.base_stream.tell()
        self.read_tiff_fields(reader)

    @property
    def compression(self) -> TiffCompressionCore:
        return self.__compression

    @property
    def image_height(self) -> int:
        return _to_int32(self.__height) if self.__height != 0 else 100

    @property
    def image_resolution_unit(self) -> TiffResolutionUnitCore:
        return self.__resolution_unit

    @property
    def image_width(self) -> int:
        return _to_int32(self.__width) if self.__width != 0 else 100

    @property
    def image_x_resolution(self) -> float:
        # There is tiff with 1 resolution value and ImageResolutionUnit none. It Seems standard resolution must be used in this case.
        # See TestTiffLibTiffPic("Images/Tiff/libtiffpic/strike.tif")
        if self.image_resolution_unit == TiffResolutionUnitCore.None_:
            return StandardResolution
        return self.__x_resolution

    @property
    def image_y_resolution(self) -> float:
        if self.image_resolution_unit == TiffResolutionUnitCore.None_:
            return StandardResolution
        return self.__y_resolution

    def is_16_bpp_rgb(self) -> bool:
        bps = self.__bits_per_sample
        return (self.__photometric_interpretation == TiffPhotometricInterpretationCore.Rgb
                and len(bps) == 3
                and bps[0] == 16
                and bps[1] == 16
                and bps[2] == 16)

    @property
    def is_compression_allow_bi_level(self) -> bool:
        # In case of Bilevel, compression can be 1(None), 2(Rle), 3(Ccitt3), 4(Ccitt4), 5(Lzw) or 32773(PackBits).
        c = self.__compression
        if c == TiffCompressionCore.None_:
            return True
        if c == TiffCompressionCore.Rle:
            return True
        if c == TiffCompressionCore.Ccitt3:
            return True
        if c == TiffCompressionCore.Ccitt4:
            return True
        if c == TiffCompressionCore.Lzw:
            return True
        if c == TiffCompressionCore.PackBits:
            return True
        return False

    @property
    def is_compression_allow_cmyk(self) -> bool:
        # For CMYK compression should be 1(None), 5(Lzw), 6(Jpeg) or 32773(PackBits).
        c = self.__compression
        if c == TiffCompressionCore.None_:
            return True
        if c == TiffCompressionCore.Lzw:
            return True
        if c == TiffCompressionCore.Jpeg:
            return True
        if c == TiffCompressionCore.PackBits:
            return True
        return False

    @property
    def is_compression_allow_grayscale(self) -> bool:
        # In case of Grayscale image, compression can be 1(None), 2(Rle) or 32773(PackBits).
        c = self.__compression
        if c == TiffCompressionCore.None_:
            return True
        if c == TiffCompressionCore.Rle:
            return True
        if c == TiffCompressionCore.PackBits:
            return True
        return False

    @property
    def is_compression_allow_palette(self) -> bool:
        # For RgbPalette Compression should be 1(None), 5(Lzw) or 32773(PackBits).
        c = self.__compression
        if c == TiffCompressionCore.None_:
            return True
        if c == TiffCompressionCore.Lzw:
            return True
        if c == TiffCompressionCore.PackBits:
            return True
        return False

    @property
    def is_compression_allow_rgb(self) -> bool:
        # For RGB compression should be 1(None), 5(Lzw), 6(Jpeg) or 32773(PackBits).
        c = self.__compression
        if c == TiffCompressionCore.None_:
            return True
        if c == TiffCompressionCore.Lzw:
            return True
        if c == TiffCompressionCore.Jpeg:
            return True
        if c == TiffCompressionCore.PackBits:
            return True
        return False

    @property
    def is_conform_xps_specification(self) -> bool:
        if (self.__resolution_unit != TiffResolutionUnitCore.None_
                and self.__resolution_unit != TiffResolutionUnitCore.Inch
                and self.__resolution_unit != TiffResolutionUnitCore.Centimeter):
            return False

        pi = self.photometric_interpretation
        if pi == TiffPhotometricInterpretationCore.BlackIsZero or pi == TiffPhotometricInterpretationCore.WhiteIsZero:
            return self.is_valid_bilevel_tiff or self.is_valid_grayscale_tiff
        if pi == TiffPhotometricInterpretationCore.RgbPalette:
            return self.is_valid_palette_color_tiff
        if pi == TiffPhotometricInterpretationCore.Rgb:
            return self.is_valid_rgb_tiff
        if pi == TiffPhotometricInterpretationCore.Cmyk:
            return self.is_valid_cmyk_tiff
        return False

    @overload
    @staticmethod
    def is_tiff(data: list[int], /) -> bool: ...
    @overload
    @staticmethod
    def is_tiff(stream: typing.IO[bytes], /) -> bool: ...
    @staticmethod
    def is_tiff(data: list[int] | typing.IO[bytes], /) -> bool:
        if isinstance(data, list):
            with MemoryStream(data) as stream:
                return TiffDataReader.is_tiff(stream)

        reader = BinaryReader(data)
        try:
            # The byte order used within the file. We can use it to detect if this is TIFF or not.
            byte_order = reader.read_int_16()
            return (byte_order == 0x4949) or (byte_order == 0x4D4D)
        except EndOfStreamException:
            # The input stream is too short.
            return False

    @property
    def is_valid_bilevel_tiff(self) -> bool:
        # If BitsPerSample is not defined, i.e is 0, this is Bilevel image.
        return self.__bits_per_sample[0] == 0 and self.is_compression_allow_bi_level

    @property
    def is_valid_cmyk_inks(self) -> bool:
        # InkSet (332) should be 1(Cmyk).
        # NumberOfInks (334) should be 4.
        return (self.__ink_set == TiffInkSetCore.Cmyk
                and self.__number_of_inks == self.__default_number_of_inks)

    @property
    def is_valid_cmyk_tiff(self) -> bool:
        # PlanarConfiguration (284) should be 1(Chunky).
        if self.__planar_configuration != TiffPlanarConfigurationCore.Chunky:
            return False
        if not self.is_compression_allow_cmyk:
            return False
        if not self.is_valid_cmyk_inks:
            return False
        # If ExtraSamples (338) is 0 - BitsPerSample should be [8,8,8,8] or [16,16,16,16], SamplesPerPixel (277) should be 4.
        # if ExtraSamples is 1 or 2 - BitsPerSample should be [8,8,8,8,8] or [16,16,16,16,16], SamplesPerPixel (277) should be 5.
        return self.is_valid_rgb_cmyk_bits_per_sample

    @property
    def is_valid_grayscale_tiff(self) -> bool:
        # In case of Grayscale image, BitsPerSample (258) should be 4, 8 or 16.
        first = self.__bits_per_sample[0]
        is_valid_bits_per_sample = first == 4 or first == 8 or first == 16
        return is_valid_bits_per_sample and self.is_compression_allow_grayscale

    @property
    def is_valid_palette_color_tiff(self) -> bool:
        # In case of Palette color image, BitsPerSample (258) should be 1, 4 or 8.
        first = self.__bits_per_sample[0]
        is_valid_bits_per_sample = first == 1 or first == 4 or first == 8
        return is_valid_bits_per_sample and self.is_compression_allow_palette

    @property
    def is_valid_rgb_cmyk_bits_per_sample(self) -> bool:
        bps = self.__bits_per_sample
        if len(bps) != self.__samples_per_pixel:
            return False

        # Check if all items in bitsPerSample array are equal and is 8 or 16.
        # This option has no matter when there is only one item in the BitsPerSample array.
        is_bits_per_sample_valid = bps[0] == 8 or bps[0] == 16
        for i in range(len(bps)):
            is_bits_per_sample_valid = is_bits_per_sample_valid and bps[i] == bps[0]

        return is_bits_per_sample_valid

    @property
    def is_valid_rgb_tiff(self) -> bool:
        # PlanarConfiguration (284) should be 1(Chunky).
        if self.__planar_configuration != TiffPlanarConfigurationCore.Chunky:
            return False
        if not self.is_compression_allow_rgb:
            return False
        # In case of RGB image, BitsPerSample (258) should be an array with length 3 or 4.
        # If ExtraSamples (338) is 0 - BitsPerSample should be [8,8,8] or [16,16,16], SamplesPerPixel (277) should be 3.
        # if ExtraSamples is 1 or 2 - BitsPerSample should be [8,8,8,8] or [16,16,16,16], SamplesPerPixel (277) should be 4.
        return self.is_valid_rgb_cmyk_bits_per_sample

    @property
    def orientation(self) -> ExifOrientation:
        if self.__orientation != 0:
            return ExifOrientation(self.__orientation)
        return ExifOrientation.Horizontal

    @property
    def photometric_interpretation(self) -> TiffPhotometricInterpretationCore:
        return self.__photometric_interpretation

    def read_tag(self, reader: BigEndianBinaryReader, isBigEndian: bool, tagType: int, tagDataType: int, numberOfValues: int) -> None:
        # Read tags, which are needed to determine size and resolution of the TIFF image.
        if tagType == 0x0100:
            self.__width = self.read_tiff_int_16(reader, isBigEndian) if tagDataType == 3 else self.read_tiff_int_32(reader, isBigEndian)
        elif tagType == 0x0101:
            self.__height = self.read_tiff_int_16(reader, isBigEndian) if tagDataType == 3 else self.read_tiff_int_32(reader, isBigEndian)
        elif tagType == 0x011A:
            self.__x_resolution = self.read_tiff_rational(reader, isBigEndian)
        elif tagType == 0x011B:
            self.__y_resolution = self.read_tiff_rational(reader, isBigEndian)
        # Read tags, which are needed to check TIFF image conformance.
        elif tagType == 0x0106:
            self.__photometric_interpretation = TiffPhotometricInterpretationCore(self.read_tiff_int_16(reader, isBigEndian))
        elif tagType == 0x0128:
            self.__resolution_unit = TiffResolutionUnitCore(self.read_tiff_int_16(reader, isBigEndian))
        elif tagType == 0x0103:
            self.__compression = TiffCompressionCore(self.read_tiff_int_16(reader, isBigEndian))
        elif tagType == 0x0102:
            self.__bits_per_sample = self.read_tiff_int_16_array(reader, isBigEndian, numberOfValues)
        elif tagType == 0x011C:
            self.__planar_configuration = TiffPlanarConfigurationCore(self.read_tiff_int_16(reader, isBigEndian))
        elif tagType == 0x0115:
            self.__samples_per_pixel = self.read_tiff_int_16(reader, isBigEndian)
        elif tagType == 0x014C:
            self.__ink_set = TiffInkSetCore(self.read_tiff_int_16(reader, isBigEndian))
        elif tagType == 0x014E:
            self.__number_of_inks = self.read_tiff_int_16(reader, isBigEndian)
        # Orientation.
        elif tagType == 0x0112:
            self.__orientation = self.read_tiff_int_16(reader, isBigEndian)
        else:
            # Ignore unknown tags.
            pass

    def read_tiff_fields(self, reader: BigEndianBinaryReader) -> None:
        # First two bytes of tiff file indicates byte order that is used within a file.
        byte_order = reader.read_int_16()

        # If it is 0x4949 little-endian is used, if 0x4d4d - big-endian.
        is_big_endian = (byte_order == 0x4D4D)

        # Next two bytes always = 42, that further identifies the file as a TIFF file.
        tiff_identifier = self.read_tiff_int_16(reader, is_big_endian)

        # If this value is not 42, then file is invalid and we will stop parsing.
        if tiff_identifier != 42:
            return

        # Next 4 bytes are offset of the first image file directory (IFD).
        ifd_offset = self.read_tiff_int_32(reader, is_big_endian)

        # Move reader to the first IFD.
        reader.base_stream.seek(self.__tiff_data_offset + ifd_offset)

        # Get number of TIFF tags within IFD.
        # This is the first 2 bytes in IFD.
        tags_count = self.read_tiff_int_16(reader, is_big_endian)

        # Every tag takes up exactly 12 bytes: tag identifier (word), datatype (word),
        # number of values (unsigned long), then the tag data or an offset to it.
        current_offset = reader.base_stream.tell()
        # Read tag by tag.
        for _tag_idx in range(tags_count):
            # Move to the next tag.
            reader.base_stream.seek(current_offset)
            current_offset += 12

            # Read tag identifier.
            tag_type = self.read_tiff_int_16(reader, is_big_endian)

            # Read type of tag value.
            tag_data_type = self.read_tiff_int_16(reader, is_big_endian)

            # Next 4 bytes is number of values.
            number_of_values = self.read_tiff_int_32(reader, is_big_endian)

            # WORDSNET-20914 Skip empty tag reading.
            if number_of_values == 0:
                continue

            # Determine if value of the field fits 4 bytes.
            # If not, value of the field is offset to the position where the actual value is stored.
            if (((tag_data_type == 1 or tag_data_type == 2) and number_of_values > 4)
                    or ((tag_data_type == 3) and number_of_values > 2)
                    or ((tag_data_type == 4) and number_of_values > 1)
                    or (tag_data_type == 5)):
                offset = self.__tiff_data_offset + self.read_tiff_int_32(reader, is_big_endian)

                # WORDSNET-26291
                # In case of invalid offset just stop reading without the exception.
                if offset >= streams.length(reader.base_stream):
                    return

                reader.base_stream.seek(offset)

            self.read_tag(reader, is_big_endian, tag_type, tag_data_type, number_of_values)

    @staticmethod
    def read_tiff_int_16(reader: BigEndianBinaryReader, isBigEndian: bool) -> int:
        value = reader.read_u_int_16()
        if not isBigEndian:
            value = swap_u_int_16(value)
        return value

    @staticmethod
    def read_tiff_int_16_array(reader: BigEndianBinaryReader, isBigEndian: bool, numberOfItems: int) -> list[int]:
        values = [0] * _to_int32(numberOfItems)
        for i in range(len(values)):
            values[i] = TiffDataReader.read_tiff_int_16(reader, isBigEndian)
        return values

    @staticmethod
    def read_tiff_int_32(reader: BigEndianBinaryReader, isBigEndian: bool) -> int:
        value = reader.read_u_int_32()
        if not isBigEndian:
            value = swap_u_int_32(value)
        return value

    @staticmethod
    def read_tiff_rational(reader: BigEndianBinaryReader, isBigEndian: bool) -> float:
        # Two LONGs: the first represents the numerator of a fraction; the second, the denominator.
        numerator = TiffDataReader.read_tiff_int_32(reader, isBigEndian)
        denominator = TiffDataReader.read_tiff_int_32(reader, isBigEndian)
        # WORDSNET-11932 Avoid dividing by zero. C# divides two uints, so the division truncates.
        return float(numerator // denominator) if denominator != 0 else 0.0