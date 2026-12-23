import typing
from typing import overload

from aspose.foundation.common import fileformatcore
from aspose.foundation.images import imageutil
from aspose.foundation.io import streamutil
from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
from dotnet.drawing import SizeF
from dotnet.encoding import MemoryStream, streams
from aspose.foundation.base.fileformat import FileFormat
from aspose.foundation.fonts.ifontprovider import IFontProvider
from skiasharp import SKBitmap


@overload
def convert_metafile_to_bitmap_using_gdi_plus(imageBytes: list[int], resolution: SizeF, emulateRasterOperations: bool, /) -> list[int]: ...
@overload
def convert_metafile_to_bitmap_using_gdi_plus(imageStream: typing.IO[bytes], resolution: SizeF, emulateRasterOperations: bool, fontProvider: IFontProvider, /) -> list[int]: ...
def convert_metafile_to_bitmap_using_gdi_plus(imageBytes: list[int] | typing.IO[bytes], resolution: SizeF, emulateRasterOperations: bool, fontProvider: IFontProvider = ..., /) -> list[int]:
    if isinstance(imageBytes, list):
        with MemoryStream(imageBytes) as stream:
            return convert_metafile_to_bitmap_using_gdi_plus(stream, resolution, emulateRasterOperations, None)
    imageStream = imageBytes
    resultImgBytes = None
    with BitmapPal(imageStream) as bitmap, MemoryStream() as memoryStream:
        # Copy bitmap as a png file into a byte array.
        bitmap.save(memoryStream, FileFormat.Png)
        resultImgBytes = streamutil.copy_stream_to_byte_array(memoryStream)
    if resultImgBytes is None or len(resultImgBytes) <= 0:
        resultImgBytes = streamutil.copy_stream_to_byte_array(imageStream)
    return resultImgBytes


def save_image_bytes(imageBytes: list[int], fileName: str) -> None:
    type = imageutil.get_image_type(imageBytes)
    ext = fileformatcore.to_ext(type)
    with open(fileName + "." + ext, "w+b") as stream:
        streams.write(stream, imageBytes, 0, len(imageBytes))


def save_native_image_to_png_file(image: SKBitmap, fileName: str) -> None:
    with open(fileName + ".png", "w+b") as stream:
        bitmap = BitmapPal(image)
        bitmap.save_png(stream)