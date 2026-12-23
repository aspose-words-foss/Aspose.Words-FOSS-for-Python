from __future__ import annotations

from typing import overload

from aspose.foundation.images.pal.cantcreatebitmapexception import CantCreateBitmapException
from dotnet.exceptions import EndOfStreamException
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images import imageutil
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
else:
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    ImageDataCore = _lazy_import(globals(), 'ImageDataCore', 'aspose.words_foss.model.drawing.core.imagedatacore', 'ImageDataCore')


def create_radio_button_image(doc: Document, selected: bool) -> list[int]:
    raise NotSupportedException("FOSS")


def get_supported_image_bytes(imageBytes: list[int]) -> list[int]:
    try:
        return ImageDataCore.get_image_bytes(imageBytes)
    except CantCreateBitmapException:
        return None


def is_bmp(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        return imageutil.is_bmp(imageStream)
    except EndOfStreamException:
        # Format detection failed. This is not a BMP image.
        return False


def is_gif(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        if imageutil.is_gif(imageStream):
            return True
    except EndOfStreamException:
        # Format detection failed. This is not a GIF image.
        pass

    return False


def is_ico(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        return imageutil.is_ico(imageStream)
    except EndOfStreamException:
        # Format detection failed. This is not an ICO image.
        return False


@overload
def is_insertable_image(imageStream: MemoryStream, /) -> bool: ...
@overload
def is_insertable_image(imageBytes: list[int], /) -> bool: ...
def is_insertable_image(imageStream: MemoryStream | list[int], /) -> bool:
    if isinstance(imageStream, (list, bytes, bytearray, memoryview)):
        if len(imageStream) == 0:
            return False
        with MemoryStream(list(imageStream)) as ms:
            return is_insertable_image(ms)

    if imageStream is None:
        return False

    if is_jpeg(imageStream):
        return True

    if is_png(imageStream):
        return True

    if is_gif(imageStream):
        return True

    if is_svg(imageStream):
        return True

    try:
        image_data = imageStream.to_array()
        return is_supported_image(image_data) or imageutil.is_pict_file(image_data)
    except EndOfStreamException:
        # Format detection failed. This image format is not supported.
        return False


def is_jpeg(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        if imageutil.is_jpeg(imageStream):
            return True
    except EndOfStreamException:
        # Format detection failed. This is not a JPEG image.
        pass

    return False


def is_png(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        if imageutil.is_png(imageStream):
            return True
    except EndOfStreamException:
        # Format detection failed. This is not a PNG image.
        pass

    return False


def is_supported_attached_image_format(imageStream: MemoryStream) -> bool:
    if imageStream is None:
        return False

    return (
        is_jpeg(imageStream)
        or is_png(imageStream)
        or is_gif(imageStream)
        or is_ico(imageStream)
        or is_bmp(imageStream)
    )


def is_supported_image(imageBytes: list[int]) -> bool:
    return get_supported_image_bytes(imageBytes) is not None


def is_svg(imageStream: MemoryStream) -> bool:
    try:
        imageStream.seek(0)
        return imageutil.is_svg(imageStream)
    except EndOfStreamException:
        # Format detection failed. This is not a SVG image.
        return False