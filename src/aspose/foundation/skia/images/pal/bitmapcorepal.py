from __future__ import annotations
import typing
from typing import overload


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing import Rectangle
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKCanvas
    from skiasharp import SKCodec
    from skiasharp import SKColor
    from skiasharp import SKColorSpace
    from skiasharp import SKColorType
    from skiasharp import SKData
    from skiasharp import SKImageInfo
    from skiasharp import SKPaint
    from skiasharp import SKRect
    from aspose.foundation.base import arrayutil
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.images.pal.cantcreatebitmapexception import CantCreateBitmapException
    from aspose.foundation.base.colormodel import ColorModel
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.drpixels import DrPixels
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.skia.images.pal.graphicsqualityoptions import GraphicsQualityOptions
    from aspose.foundation.images.imageutil import get_no_image_bytes
    from aspose.foundation.images.imageutil import is_metafile
    from aspose.foundation.skia.system.drawing.imaging.pixelformat import PixelFormat
    from aspose.foundation.skia.images.pal.graphics.decoder.tiff.tiffdecoder import TiffDecoder
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKCanvas = _lazy_import(globals(), 'SKCanvas', 'skiasharp', 'SKCanvas')
    SKCodec = _lazy_import(globals(), 'SKCodec', 'skiasharp', 'SKCodec')
    SKColor = _lazy_import(globals(), 'SKColor', 'skiasharp', 'SKColor')
    SKColorSpace = _lazy_import(globals(), 'SKColorSpace', 'skiasharp', 'SKColorSpace')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKData = _lazy_import(globals(), 'SKData', 'skiasharp', 'SKData')
    SKImageInfo = _lazy_import(globals(), 'SKImageInfo', 'skiasharp', 'SKImageInfo')
    SKPaint = _lazy_import(globals(), 'SKPaint', 'skiasharp', 'SKPaint')
    SKRect = _lazy_import(globals(), 'SKRect', 'skiasharp', 'SKRect')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    CantCreateBitmapException = _lazy_import(globals(), 'CantCreateBitmapException', 'aspose.foundation.images.pal.cantcreatebitmapexception', 'CantCreateBitmapException')
    ColorModel = _lazy_import(globals(), 'ColorModel', 'aspose.foundation.base.colormodel', 'ColorModel')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DrPixels = _lazy_import(globals(), 'DrPixels', 'aspose.foundation.drawing.drpixels', 'DrPixels')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    GraphicsQualityOptions = _lazy_import(globals(), 'GraphicsQualityOptions', 'aspose.foundation.skia.images.pal.graphicsqualityoptions', 'GraphicsQualityOptions')
    get_no_image_bytes = _lazy_import(globals(), 'get_no_image_bytes', 'aspose.foundation.images.imageutil', 'get_no_image_bytes')
    is_metafile = _lazy_import(globals(), 'is_metafile', 'aspose.foundation.images.imageutil', 'is_metafile')
    PixelFormat = _lazy_import(globals(), 'PixelFormat', 'aspose.foundation.skia.system.drawing.imaging.pixelformat', 'PixelFormat')
    TiffDecoder = _lazy_import(globals(), 'TiffDecoder', 'aspose.foundation.skia.images.pal.graphics.decoder.tiff.tiffdecoder', 'TiffDecoder')


def draw_image(srcBitmap: SKBitmap, srcRect: Rectangle, dstBitmap: SKBitmap, dstRect: Rectangle, backgroundColor: DrColor = ..., /) -> None:
    BitmapCorePal.draw_image(srcBitmap, srcRect, dstBitmap, dstRect, backgroundColor)


class BitmapCorePal:
    def __init__(self) -> None:
        pass

    @overload
    @staticmethod
    def draw_image(srcBitmap: SKBitmap, srcRect: Rectangle, dstBitmap: SKBitmap, dstRect: Rectangle, /) -> None: ...

    @overload
    @staticmethod
    def draw_image(srcBitmap: SKBitmap, srcRect: Rectangle, dstBitmap: SKBitmap, dstRect: Rectangle, backgroundColor: DrColor, /) -> None: ...

    @staticmethod
    def draw_image(srcBitmap: SKBitmap, srcRect: Rectangle, dstBitmap: SKBitmap, dstRect: Rectangle, backgroundColor: DrColor = ..., /) -> None:
        if backgroundColor is ...:
            backgroundColor = None

        dest = SKRect(dstRect.left, dstRect.top, dstRect.right, dstRect.bottom)
        src = SKRect(srcRect.left, srcRect.top, srcRect.right, srcRect.bottom)

        if dstBitmap is None:
            dstBitmap = SKBitmap(dstRect.width, dstRect.height, srcBitmap.color_type, srcBitmap.alpha_type)

        canvas = SKCanvas(dstBitmap)
        paint = SKPaint()
        if backgroundColor is not None and DrColor.op_inequality(backgroundColor, DrColor.Empty):
            canvas.clear(SKColor(backgroundColor.to_argb() & 0xFFFFFFFF))

        GraphicsQualityOptions.apply_default(paint)
        canvas.draw_bitmap(srcBitmap, src, dest, paint)

    @staticmethod
    def get_bitmap_type(pixelFormat: PixelFormat) -> SKColorType:
        if pixelFormat == PixelFormat.Format24bppRgb:
            return SKColorType.Rgb565
        if pixelFormat == PixelFormat.Format32bppArgb:
            return BitmapPal.DefaultColorType
        if pixelFormat == PixelFormat.Format32bppPArgb:
            return BitmapPal.DefaultColorType
        return BitmapPal.DefaultColorType

    @staticmethod
    def get_color_model(pixelFormat: SKColorType) -> ColorModel:
        if pixelFormat in (
            SKColorType.Bgra8888,
            SKColorType.RgbaF16,
            SKColorType.Rgba8888,
            SKColorType.Argb4444,
            SKColorType.Rgb565,
        ):
            return ColorModel.Rgb
        if pixelFormat == SKColorType.Alpha8:
            return ColorModel.Indexed
        if pixelFormat == SKColorType.Gray8:
            return ColorModel.GrayScale
        raise InvalidOperationException("Unknown bitmap type.")

    @staticmethod
    def get_no_image_bitmap() -> SKBitmap:
        return SKBitmap.decode(get_no_image_bytes())

    @staticmethod
    def get_scaled_instance(image: SKBitmap, targetWidth: int, targetHeight: int) -> SKBitmap:
        targetWidth = abs(targetWidth)
        targetHeight = abs(targetHeight)
        # Do not "scale" image to zero as .Net Graphics.DrawImage() does.
        if targetWidth == 0 or targetHeight == 0:
            return image

        srcWidth = image.width
        srcHeight = image.height

        if srcWidth == targetWidth and srcHeight == targetHeight:
            return image

        # The original image is disposed by the C# using block; the port keeps the
        # object alive and returns the scaled copy.
        result = SKBitmap(targetWidth, targetHeight, image.color_type, image.alpha_type)
        image.scale_pixels(result, GraphicsQualityOptions.default_sampling_options())
        return result

    @overload
    @staticmethod
    def image_from_stream(stream: typing.IO[bytes], imageType: FileFormat, /) -> SKBitmap: ...

    @overload
    @staticmethod
    def image_from_stream(stream: typing.IO[bytes], imageType: FileFormat, emulateRasterOperations: bool, /) -> tuple[SKBitmap, bool]: ...

    @staticmethod
    def image_from_stream(stream: typing.IO[bytes], imageType: FileFormat, emulateRasterOperations: bool = ..., isDownSampled: bool = ..., /) -> SKBitmap:
        two_args = emulateRasterOperations is ...
        emulate = True if two_args else emulateRasterOperations

        # Throw this to make our image behave more like GDI+ images.
        if imageType == FileFormat.Unknown:
            raise ArgumentException("The image format is unsupported.")

        # By default false.
        is_down_sampled = False

        stream.seek(0)

        # Metafile rasterization requires the rendering engine that is not part of the FOSS build.
        if is_metafile(imageType):
            raise CantCreateBitmapException("Metafile rasterization is not supported. FileFormat=" + imageType.name)

        if imageType == FileFormat.Tiff:
            bitmap = BitmapCorePal.load_tiff(stream)
        else:
            bitmap = BitmapCorePal.load_image_by_skia(stream, imageType)

        if two_args:
            return bitmap
        return bitmap, is_down_sampled

    @staticmethod
    def image_has_alpha_channel(src: SKBitmap) -> bool:
        return src.alpha_type != SKAlphaType.Opaque and src.alpha_type != SKAlphaType.Unknown

    @staticmethod
    def load_image_by_skia(stream: typing.IO[bytes], imageType: FileFormat) -> SKBitmap:
        if stream is None or streams.length(stream) == 0:
            return BitmapCorePal.get_no_image_bitmap()

        try:
            # Workaround of a SkiaSharp bug, see https://github.com/mono/SkiaSharp/issues/1846
            data = SKData.create(stream)
            if imageType == FileFormat.Jpeg:
                result = BitmapCorePal.load_image_with_codec(data)
            else:
                result = SKBitmap.decode(data)
        except Exception:
            result = BitmapCorePal.get_no_image_bitmap()

        # If the image fails to load, return the default "no image" bitmap.
        return BitmapCorePal.get_no_image_bitmap() if result is None else result

    @staticmethod
    def load_image_with_codec(data: SKData) -> SKBitmap:
        # SKBitmap.Decode() doesn't process the JPG color profiles, so the codec is used.
        codec = SKCodec.create(data)
        info_src = codec.info
        # Set the destination ColorSpace (i.e. sRGB).
        info = SKImageInfo(
            info_src.width,
            info_src.height,
            info_src.color_type,
            info_src.alpha_type,
            SKColorSpace.create_srgb(),
        )
        # Skia converts the source ColorSpace to the destination ColorSpace (sRGB).
        result = SKBitmap.decode(codec, info)
        return result

    @staticmethod
    def load_tiff(stream: typing.IO[bytes]) -> SKBitmap:
        pos = 0
        result = None
        try:
            pos = stream.tell()
            stream.seek(0)
            decoder = TiffDecoder(stream)
            result = decoder.get_native_bitmap()  # first frame only
        except Exception:
            result = BitmapCorePal.get_no_image_bitmap()
        finally:
            stream.seek(pos)

        return result

    @staticmethod
    def parse_gray_scale(bitmap: SKBitmap) -> DrPixels:
        bits_per_pixel = 8
        return DrPixels(bitmap.bytes, [], False, ColorModel.GrayScale, bits_per_pixel, None)

    @staticmethod
    def parse_indexed(bitmap: SKBitmap) -> DrPixels:
        # alexnosk: I am not sure about this, but seems it should work as expected.
        bits_per_component = 8

        color_values = [0] * (bitmap.width * bitmap.height)

        has_alpha_values = BitmapCorePal.image_has_alpha_channel(bitmap)
        alpha_values = [0] * (bitmap.width * bitmap.height if has_alpha_values else 0)
        alpha_idx = 0
        has_transparent_pixels = False

        color_value_idx = 0

        is_alpha_only = bitmap.color_type == SKColorType.Alpha8

        # Wrap SKBitmap into BitmapPal to use the fix for the SKBitmap.GetPixel bug.
        bitmap_pal = BitmapPal(bitmap)
        try:
            for y in range(bitmap.height):
                # If we need to get alpha channel, we have to parse image data.
                for x in range(bitmap.width):
                    color_values[color_value_idx] = 0 if is_alpha_only else bitmap.bytes[y * bitmap.width + x]
                    color_value_idx += 1

                    if has_alpha_values:
                        pixel = bitmap_pal.get_pixel(x, y)
                        pixel_color = DrColor(pixel)
                        alpha_value = pixel_color.a & 0xFF
                        alpha_values[alpha_idx] = alpha_value
                        alpha_idx += 1

                        if alpha_value < 0xFF:
                            has_transparent_pixels = True
        except Exception:
            # Silent the exception.
            pass

        return DrPixels(color_values, alpha_values, has_transparent_pixels, ColorModel.Indexed, bits_per_component, None)

    @staticmethod
    def parse_rgb(bitmap: SKBitmap, extractOnlyAlphaChannel: bool) -> DrPixels:
        has_alpha_channel = BitmapCorePal.image_has_alpha_channel(bitmap)

        # If there is no alpha in the image and we need only alpha then we could stop here.
        if not has_alpha_channel and extractOnlyAlphaChannel:
            return DrPixels(arrayutil.EmptyByteArray, arrayutil.EmptyByteArray, False, ColorModel.Rgb, 8, None)

        # We want exactly 3 color component RGB in this array.
        color_values = [0] * (0 if extractOnlyAlphaChannel else bitmap.width * bitmap.height * 3)
        alpha_values = [0] * (bitmap.width * bitmap.height if has_alpha_channel else 0)

        has_transparent_pixels = False
        color_value_idx = 0
        alpha_value_idx = 0

        pixels = bitmap.pixels
        for pixel in pixels:
            r = pixel.red
            g = pixel.green
            b = pixel.blue

            if has_alpha_channel:
                alpha_value = pixel.alpha
                alpha_values[alpha_value_idx] = alpha_value
                alpha_value_idx += 1

                if (alpha_value & 0xFF) < 0xFF:
                    has_transparent_pixels = True

            if not extractOnlyAlphaChannel:
                color_values[color_value_idx] = r
                color_value_idx += 1
                color_values[color_value_idx] = g
                color_value_idx += 1
                color_values[color_value_idx] = b
                color_value_idx += 1

        return DrPixels(color_values, alpha_values, has_transparent_pixels, ColorModel.Rgb, 8, None)

    @staticmethod
    def to_sk_rgba_pixels(bytes: list[int], stride: int, width: int, height: int) -> list[SKColor]:
        # C# integer division truncates toward zero.
        quotient = abs(stride) // abs(width)
        comp = quotient if (stride >= 0) == (width >= 0) else -quotient
        pixels: list[SKColor] = [None] * (width * height)

        i = 0
        for y in range(height):
            # The stride may be larger than comp * width; the loop starts each row at y * stride.
            i = y * stride
            for x in range(width):
                a = (bytes[i + 3] & 0xFF) if comp > 3 else 255
                r = bytes[i + 2] & 0xFF
                g = bytes[i + 1] & 0xFF
                b = bytes[i + 0] & 0xFF
                i += comp

                pixels[y * width + x] = SKColor(r, g, b, a)
        return pixels