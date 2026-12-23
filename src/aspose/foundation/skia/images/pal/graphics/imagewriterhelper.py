import typing
from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
from aspose.foundation.skia.images.pal.graphics.encoder.bmp.bmpimagewriter import BmpImageWriter
from dotnet.encoding import MemoryStream, streams
from aspose.foundation.skia.images.pal.graphics.encoder.gif.gifencoder import GifEncoder
from aspose.foundation.images import imageutil
from aspose.foundation.images.imagebinarizationmethodcore import ImageBinarizationMethodCore
from aspose.foundation.skia.system.drawing.imaging.pixelformat import PixelFormat
from skiasharp import SKEncodedImageFormat
from aspose.foundation.images.tiffcompressioncore import TiffCompressionCore
from aspose.foundation.skia.images.pal.tiffwriterpal import TiffWriterPal


def save_bmp_core(image: BitmapPal, stream: typing.IO[bytes]) -> None:
    # Only default color type is supported.
    image.convert_to_default_color_type()

    writer = BmpImageWriter()
    writer.set_output(stream)
    writer.write(image)
    writer.flush()


def save_core(image: BitmapPal, imageFormat: SKEncodedImageFormat, quality: int, dstStream: typing.IO[bytes]) -> None:
    native_bmp = image.get_native_bitmap()
    if native_bmp is not None:
        native_bmp.encode(dstStream, imageFormat, quality)
    else:
        no_image_bytes = imageutil.get_no_image_bytes()
        streams.write(dstStream, no_image_bytes, 0, len(no_image_bytes))


def save_gif_core(image: BitmapPal, stream: typing.IO[bytes]) -> None:
    encoder = GifEncoder()
    encoder.start(stream)
    encoder.add_frame(image.get_native_bitmap())
    encoder.finish()


def save_jpeg_core(image: BitmapPal, stream: typing.IO[bytes], jpegQuality: int) -> None:
    save_core(image, SKEncodedImageFormat.Jpeg, jpegQuality, stream)
    imageutil.save_jpeg_resolution_jfif(stream, image.horizontal_resolution, image.vertical_resolution)


def save_png_core(image: BitmapPal, stream: typing.IO[bytes]) -> None:
    # Temporary stream is required to write resolution to PNG since it is written as a separate structure
    # in the middle of the PNG file.
    with MemoryStream() as tmp_stream:
        save_core(image, SKEncodedImageFormat.Png, 100, tmp_stream)
        imageutil.save_png_resolution(tmp_stream, stream, image.horizontal_resolution, image.vertical_resolution)


def save_tiff_core(image: BitmapPal, stream: typing.IO[bytes], compression: TiffCompressionCore, binarizationMethod: ImageBinarizationMethodCore, threshold: int) -> None:
    with TiffWriterPal() as tiff_writer:
        tiff_writer.save_first_frame(stream, compression, binarizationMethod, threshold, PixelFormat.Format32bppArgb, image, False)


def save_web_p_core(image: BitmapPal, stream: typing.IO[bytes]) -> None:
    save_core(image, SKEncodedImageFormat.Webp, 100, stream)