from __future__ import annotations

import builtins
import os
import typing
from typing import TYPE_CHECKING, overload

from dotnet.exceptions import Exception
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common import compresseddata
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.images import imageutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.fileformatutil import to_image_type
    from aspose.words_foss.model.drawing.core import imagedatautil
    from aspose.words_foss.model.drawing.imagesize import ImageSize
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    to_image_type = _lazy_import(globals(), 'to_image_type', 'aspose.words_foss.model.document.fileformatutil', 'to_image_type')
    imagedatautil = _lazy_import(globals(), 'imagedatautil', 'aspose.words_foss.model.drawing.core', 'imagedatautil')
    ImageSize = _lazy_import(globals(), 'ImageSize', 'aspose.words_foss.model.drawing.imagesize', 'ImageSize')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.drawing.core.iimagedatasource import IImageDataSource
    from aspose.words_foss.model.drawing.imagetype import ImageType


class ImageDataCore:
    __extract_images_to_folder: str | None = None
    __save_image_idx: int = 0

    def __init__(self, document: Document, imageDataSource: IImageDataSource) -> None:
        self.__document = document
        self.__image_data_source = imageDataSource
        self.__image_size_cache: ImageSize | None = None

    @property
    def file_format(self) -> FileFormat:
        if self.has_image_bytes:
            return imageutil.get_image_type(self.image_bytes)
        elif self.is_link:
            return fileformatcore.from_ext(
                uriutil.get_extension(None, self.__image_data_source.source_full_name))
        else:
            return FileFormat.Unknown

    @overload
    @staticmethod
    def get_ico_image_bytes(stream: typing.IO[bytes], imageIndex: int, /) -> list[int]: ...
    @overload
    @staticmethod
    def get_ico_image_bytes(imageBytes: list[int], imageIndex: int, /) -> list[int]: ...
    @staticmethod
    def get_ico_image_bytes(stream: typing.IO[bytes] | list[int], imageIndex: int, /) -> list[int]:
        if isinstance(stream, list):
            with MemoryStream(stream) as memory_stream:
                return ImageDataCore.get_ico_image_bytes(memory_stream, imageIndex)

        reader = BinaryReader(stream)

        reserved = reader.read_u_int_16()
        type_ = reader.read_u_int_16()
        nr_entries = reader.read_u_int_16()

        if imageIndex < 0 or imageIndex >= nr_entries:
            raise ArgumentException(
                "Couldn't extract image with index " + str(imageIndex)
                + " from .ico file, because it contains only " + str(nr_entries) + " image(s).")

        for i in range(nr_entries):
            # Specifies image width in pixels. Value 0 means image width is 256 pixels.
            width = reader.read_byte()
            width = 256 if width == 0 else width
            # Specifies image height in pixels. Value 0 means image height is 256 pixels.
            height = reader.read_byte()
            height = 256 if height == 0 else height

            # Skip unused nrColorPalette.
            reader.read_byte()
            reserved_byte = reader.read_byte()
            nr_color_panes = reader.read_u_int_16()
            # Skip unused bitsPerPixel.
            reader.read_u_int_16()
            size_in_bytes = ((reader.read_u_int_32() + 2147483648) & 0xFFFFFFFF) - 2147483648
            offset = reader.read_u_int_32()
            if i == imageIndex:
                image_bytes = [0] * size_in_bytes
                pos = stream.tell()
                stream.seek(offset)
                reader.read(image_bytes, 0, size_in_bytes)
                if nr_entries > 1 and pos != offset:
                    stream.seek(offset)
                else:
                    stream.seek(pos)

                # WORDSNET-18086 Added support for .ICO files containing PNG images.
                if imageutil.is_png(image_bytes):
                    return image_bytes
                return imageutil.prepend_bmp_header(reader, size_in_bytes, width, height)

        raise InvalidOperationException("Couldn't extract BMP/PNG image from .ico file.")

    @staticmethod
    def get_ico_images_count(icoBytes: list[int]) -> int:

        # The number of images in the file is stored in two little-endian bytes started from offset 4.
        offset = 4
        if not (0 <= offset < len(icoBytes)):
            raise IndexOutOfRangeException()
        low = icoBytes[offset]
        if not (0 <= offset + 1 < len(icoBytes)):
            raise IndexOutOfRangeException()
        return low + (icoBytes[offset + 1] << 8)

    @staticmethod
    def get_image_bytes(imageBytes: list[int]) -> list[int]:
        if imageBytes is None:
            return None

        imageBytes = compresseddata.get_data(imageBytes)
        if ImageDataCore.is_format_supported(imageBytes):
            # When image type is natively supported by MS Word, just store the bytes.

            # We do not let metafiles without a placeable header to lurk in our model.
            if imageutil.is_standard_metafile(imageBytes):
                imageBytes = imageutil.prepend_wmf_placeable_header(
                    imageBytes, imageutil.get_metafile_size(imageBytes))
        else:
            # When image type is not natively supported by MS Word, load it with the platform
            # codecs and convert to PNG, then store the bytes in the model.
            imageBytes = imageutil.convert_to_png(imageBytes)

        return imageBytes

    @staticmethod
    def get_next_image_index() -> int:
        ImageDataCore.__save_image_idx += 1
        return ImageDataCore.__save_image_idx

    @property
    def has_image(self) -> bool:
        return self.has_image_bytes or self.is_link

    @property
    def has_image_bytes(self) -> bool:
        return self.__image_data_source.has_image_bytes

    @property
    def image_bytes(self) -> list[int]:
        return self.__image_data_source.image_bytes

    @image_bytes.setter
    def image_bytes(self, value: list[int]) -> None:
        self.__image_size_cache = None

        if not arrayutil.has_data(value):
            self.__image_data_source.image_bytes = None
            return

        old = self.__image_data_source.image_bytes

        # WORDSJAVA-1333 In case of ICO file, analyze ico header and extract internal bmp/png image.
        if imageutil.is_ico(value):
            self.__image_data_source.image_bytes = ImageDataCore.get_ico_image_bytes(value, 0)
        else:
            self.__image_data_source.image_bytes = ImageDataCore.get_image_bytes(value)

        # why: the validator sets the same bytes on saving; getattr - a glossary document has no load format
        if self.is_link and self.__image_data_source.image_bytes != old and getattr(self.__document, "original_load_format", None) == LoadFormat.Markdown:
            self.__image_data_source.source_full_name = ""

    @property
    def image_size(self) -> ImageSize:
        if self.__image_size_cache is None:
            if self.has_image_bytes:
                self.__image_size_cache = ImageSize(imageutil.get_image_size(self.image_bytes))
            else:
                self.__image_size_cache = ImageSize(0, 0)
        return self.__image_size_cache

    @property
    def image_type(self) -> ImageType:
        return to_image_type(self.file_format)

    @overload
    @staticmethod
    def is_format_supported(imageData: list[int], /) -> bool: ...
    @overload
    @staticmethod
    def is_format_supported(imageType: FileFormat, /) -> bool: ...
    @staticmethod
    def is_format_supported(imageData: list[int] | FileFormat, /) -> bool:
        if isinstance(imageData, FileFormat):
            # Formats MS Word stores directly; the others are converted to PNG.
            return imageData in (
                FileFormat.Wmf,
                FileFormat.Emf,
                FileFormat.Jpeg,
                FileFormat.Png,
                FileFormat.Pict,
                FileFormat.Ico,
            )
        return ImageDataCore.is_format_supported(imageutil.get_image_type(imageData))

    @property
    def is_link(self) -> bool:
        return stringutil.has_chars(self.__image_data_source.source_full_name)

    @property
    def is_link_only(self) -> bool:
        return self.is_link and not self.has_image_bytes

    def load_image_bytes(self) -> list[int]:
        return imagedatautil.load_image_bytes(
            self.__image_data_source.source_full_name, self.__document)

    def load_image_bytes_no_image_fallback(self) -> list[int]:
        image_bytes = self.load_image_bytes()
        return image_bytes if image_bytes is not None else imageutil.get_no_image_bytes()

    @overload
    def save(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def save(self, fileName: str, /) -> None: ...
    def save(self, stream: typing.IO[bytes] | str, /) -> None:
        if isinstance(stream, str):
            argumentutil.check_has_chars(stream, "fileName")
            with File.create(stream) as file_stream:
                self.save(file_stream)
            return

        if stream is None:
            raise ArgumentNullException("stream")

        with self.to_stream() as src_stream:
            streamutil.copy_stream(src_stream, stream)

    def save_image_to_file(self, imageBytes: list[int]) -> None:
        try:
            if not os.path.isdir(ImageDataCore.__extract_images_to_folder):
                os.makedirs(ImageDataCore.__extract_images_to_folder)

            path = (ImageDataCore.__extract_images_to_folder + os.sep
                    + os.path.basename(self.__document.original_file_name or "") + "."
                    + str(ImageDataCore.get_next_image_index()) + "."
                    + fileformatcore.to_ext(imageutil.get_image_type(imageBytes)))

            with File.create(path) as stream:
                streams.write(stream, imageBytes, 0, len(imageBytes))
                stream.flush()
        except (Exception, OSError) as e:
            pass

    @staticmethod
    def set_extract_original_images(imageFolderName: str) -> None:
        ImageDataCore.__extract_images_to_folder = imageFolderName

    @overload
    def set_image(self, image: SKBitmap, /) -> None: ...
    @overload
    def set_image(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def set_image(self, fileName: str, /) -> None: ...
    def set_image(self, image: SKBitmap | typing.IO[bytes] | str, /) -> None:
        if image is None:
            raise ArgumentNullException("image")

        if isinstance(image, str):
            argumentutil.check_has_chars(image, "fileName")
            self.image_bytes = imagedatautil.load_image_bytes(image, self.__document)
        elif hasattr(image, "read"):
            self.image_bytes = streamutil.copy_stream_to_byte_array(image)
        else:
            with MemoryStream() as stream:
                BitmapPal.save_native_image_for_word_97(image, stream)
                self.set_image(stream)

    def set_image_safe(self, imageBytes: list[int]) -> bool:
        try:
            if ImageDataCore.__extract_images_to_folder is not None:
                self.save_image_to_file(imageBytes)
            self.image_bytes = imageBytes
            result = True
        except builtins.Exception:
            # Silence all exceptions because this is what we want to do.
            result = False
        return result

    @property
    def source_full_name(self) -> str:
        return self.__image_data_source.source_full_name

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.__image_data_source.source_full_name = value

    def to_byte_array(self) -> list[int]:
        image_bytes = self.image_bytes
        if arrayutil.has_data(image_bytes):
            return image_bytes
        return self.load_image_bytes_no_image_fallback()

    def to_image(self) -> SKBitmap:
        # The stream stays open while the image exists, as in .NET.
        return BitmapPal.load_native_image(self.to_stream())

    def to_stream(self) -> typing.IO[bytes]:
        image_bytes = self.image_bytes
        if arrayutil.has_data(image_bytes):
            return MemoryStream(image_bytes)

        try:
            # Do not use load_image_bytes_no_image_fallback here, to avoid creating and disposing NoImage stream.
            image_bytes = self.load_image_bytes()
            if image_bytes is not None:
                image_stream = MemoryStream(image_bytes)
            else:
                image_stream = imageutil.get_no_image_stream()
        except builtins.Exception:
            image_stream = imageutil.get_no_image_stream()

        return image_stream