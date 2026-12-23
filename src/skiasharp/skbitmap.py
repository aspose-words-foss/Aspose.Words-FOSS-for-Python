from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

import skia

from .iskskipobjectregistration import ISKSkipObjectRegistration
from .skobject import SKObject
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from .skalphatype import SKAlphaType
    from .skcolor import SKColor
    from .skcolortype import SKColorType
    from .skimageinfo import SKImageInfo
else:
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp.skalphatype', 'SKAlphaType')
    SKColor = _lazy_import(globals(), 'SKColor', 'skiasharp.skcolor', 'SKColor')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp.skcolortype', 'SKColorType')
    SKImageInfo = _lazy_import(globals(), 'SKImageInfo', 'skiasharp.skimageinfo', 'SKImageInfo')

if TYPE_CHECKING:
    from .skcodec import SKCodec
    from .skdata import SKData
    from .skencodedimageformat import SKEncodedImageFormat
    from .skimage import SKImage
    from .skrecti import SKRectI
    from .sksamplingoptions import SKSamplingOptions


class SKBitmap(SKObject, ISKSkipObjectRegistration):
    """Python stand-in for SkiaSharp.SKBitmap, wrapping ``skia.Bitmap``.

    Holds the wrapped ``skia.Bitmap`` in ``_native`` and exposes it through
    ``native``, as every wrapper in this package does, so sibling types can
    pass it straight into skia-python calls.
    """

    def __init__(
        self,
        arg1=None,
        arg2=None,
        arg3=None,
        arg4=None,
        arg5=None,
        *,
        _native=None,
    ) -> None:
        super().__init__()
        self._pixel_buffer = None

        if _native is not None:
            self._native = _native
            return

        native = skia.Bitmap()

        if arg1 is None:
            # SKBitmap()
            self._native = native
            return

        if hasattr(arg1, "native"):
            # SKBitmap(SKImageInfo) / SKBitmap(SKImageInfo, int rowBytes)
            info_native = arg1.native
            if arg2 is not None:
                native.setInfo(info_native, arg2)
            else:
                native.setInfo(info_native)
            native.allocPixels()
            self._native = native
            return

        # SKBitmap(width, height[, isOpaque]) or
        # SKBitmap(width, height, colorType, alphaType[, colorSpace])
        width, height = arg1, arg2
        if isinstance(arg3, SKColorType):
            color_type = arg3.value
            alpha_type = arg4.value if arg4 is not None else skia.AlphaType.kPremul_AlphaType
            if arg5 is not None:
                info = skia.ImageInfo.Make(width, height, color_type, alpha_type, arg5.native)
            else:
                info = skia.ImageInfo.Make(width, height, color_type, alpha_type)
        else:
            is_opaque = bool(arg3) if arg3 is not None else False
            alpha_type = (
                skia.AlphaType.kOpaque_AlphaType if is_opaque else skia.AlphaType.kPremul_AlphaType
            )
            info = skia.ImageInfo.MakeN32(width, height, alpha_type)
        native.setInfo(info)
        native.allocPixels()
        self._native = native

    # -- SKObject / IDisposable -------------------------------------------------

    @property
    def native(self):
        if self._native is None:
            raise ValueError("SKBitmap has been disposed")
        return self._native

    def dispose(self) -> None:
        self._native = None
        self._pixel_buffer = None

    def __enter__(self) -> "SKBitmap":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.dispose()

    # -- simple properties --------------------------------------------------

    @property
    def width(self) -> int:
        return self.native.width()

    @property
    def height(self) -> int:
        return self.native.height()

    @property
    def color_type(self) -> SKColorType:
        return SKColorType(self.native.colorType())

    @property
    def alpha_type(self) -> SKAlphaType:
        return SKAlphaType(self.native.alphaType())

    @property
    def row_bytes(self) -> int:
        return self.native.rowBytes()

    @property
    def info(self) -> SKImageInfo:
        return SKImageInfo(_native=self.native.info())

    @property
    def bytes(self) -> bytes:
        """SKBitmap.Bytes: raw pixel bytes, as ``skia.Bitmap.tobytes()``."""
        return self.native.tobytes()

    @property
    def pixels(self) -> List[SKColor]:
        """SKBitmap.Pixels: one SKColor per pixel, row-major."""
        width, height = self.width, self.height
        return [
            SKColor(int(self.native.getColor(x, y)))
            for y in range(height)
            for x in range(width)
        ]

    @pixels.setter
    def pixels(self, value) -> None:
        width, height = self.width, self.height
        if len(value) != width * height:
            raise ValueError("SKBitmap.pixels: value length must equal width * height")
        for index, color in enumerate(value):
            x = index % width
            y = index // width
            self.set_pixel(x, y, color)

    # -- decoding / encoding --------------------------------------------------

    @staticmethod
    def decode(*args) -> Optional["SKBitmap"]:
        """SKBitmap.Decode: three overloads.

        decode(data: bytes) -> Optional[SKBitmap]
        decode(data: SKData) -> Optional[SKBitmap]
        decode(codec: SKCodec, info: SKImageInfo) -> Optional[SKBitmap]

        ``skia.Bitmap`` has no ``Decode`` of its own: the byte-array and
        SKData overloads go through ``skia.Image.MakeFromEncoded`` plus
        ``asLegacyBitmap``; the codec overload reads pixels straight into a
        buffer of the requested SKImageInfo's size.
        """
        if len(args) == 2:
            codec, info = args
            codec_native = codec.native
            info_native = info.native
            row_bytes = info_native.minRowBytes()
            buf = bytearray(info_native.computeByteSize(row_bytes))
            result = codec_native.getPixels(info_native, buf, row_bytes)
            if result not in (skia.Codec.kSuccess, skia.Codec.kIncompleteInput):
                return None
            native = skia.Bitmap()
            native.setInfo(info_native, row_bytes)
            if not native.installPixels(info_native, buf, row_bytes):
                return None
            bmp = SKBitmap(_native=native)
            bmp._pixel_buffer = buf
            return bmp

        if len(args) == 1:
            source = args[0]
            from .skdata import SKData

            if isinstance(source, SKData):
                raw = bytes(source.native.bytes())
            elif isinstance(source, (bytes, bytearray, memoryview, list, tuple)):
                raw = bytes(source)
            else:
                raise TypeError("SKBitmap.decode expects bytes-like data, a list of byte values or SKData")
            image = skia.Image.MakeFromEncoded(raw)
            if image is None:
                return None
            native = skia.Bitmap()
            if not image.asLegacyBitmap(native):
                return None
            return SKBitmap(_native=native)

        raise TypeError("SKBitmap.decode takes 1 or 2 arguments")

    def encode(self, stream, format: "SKEncodedImageFormat", quality: int) -> bool:
        """SKBitmap.Encode(stream, format, quality).

        ``skia.Bitmap`` has no encoder of its own; encoding lives on
        ``skia.Image``, so this wraps the bitmap into one first. Both the
        SKWStream and the System.IO.Stream overloads land here: the Python
        analogue of a .NET Stream is anything with ``.write``.
        """
        image = skia.Image.MakeFromBitmap(self.native)
        if image is None:
            return False
        data = image.encodeToData(format.value, quality)
        if data is None:
            return False
        raw = bytes(data.bytes()) if hasattr(data, "bytes") else bytes(data)
        target = stream.native if hasattr(stream, "native") else stream
        target.write(raw)
        return True

    # -- pixel access -----------------------------------------------------

    def get_pixel(self, x: int, y: int) -> SKColor:
        return SKColor(int(self.native.getColor(x, y)))

    def set_pixel(self, x: int, y: int, color: SKColor) -> None:
        """SKBitmap.SetPixel: no direct skia-python equivalent, so this
        erases a 1x1 rect at (x, y) with the requested color instead.
        """
        self.native.erase(color.native, skia.IRect.MakeXYWH(x, y, 1, 1))

    def get_pixels(self):
        """SKBitmap.GetPixels(): C# returns an IntPtr into the bitmap's
        memory. In the port an IntPtr is a flat writable memoryview of
        bytes over that memory: Marshal.ReadByte(p, i) is p[i], p + k is
        p[k:], and writes through it change the bitmap.
        """
        return memoryview(self.native.getPixels()).cast("B")

    def install_pixels(self, info: SKImageInfo, pixels, row_bytes: Optional[int] = None, release=None) -> bool:
        """SKBitmap.InstallPixels(SKImageInfo, IntPtr, int, Delegate).

        C# passes an IntPtr, often the address of a pinned array, and the
        bitmap then works on that very memory. In the port the IntPtr is a
        writable buffer -- a memoryview over a bytearray, or the bytearray
        itself -- and it is installed as it is, without a copy, so changes
        are seen from both sides; read-only data and a list of byte values
        are copied first. The release delegate is ignored: the buffer lives
        as long as this SKBitmap holds it.
        """
        info_native = info.native
        rb = row_bytes if row_bytes is not None else info_native.minRowBytes()
        writable = isinstance(pixels, bytearray) or (isinstance(pixels, memoryview) and not pixels.readonly)
        buf = pixels if writable else bytearray(pixels)
        ok = bool(self.native.installPixels(info_native, buf, rb))
        if ok:
            self._pixel_buffer = buf
        return ok

    # -- copying ------------------------------------------------------------

    def copy(self, color_type: Optional[SKColorType] = None) -> Optional["SKBitmap"]:
        """SKBitmap.Copy()/Copy(SKColorType): an independent pixel copy.

        ``extractSubset`` or plain assignment would share the pixel buffer
        with the source, so this copies through readPixels/installPixels
        into a fresh buffer, matching SkiaSharp's independent copy.
        """
        src_info = self.native.info()
        target_color_type = color_type.value if color_type is not None else src_info.colorType()
        dst_info = skia.ImageInfo.Make(
            src_info.width(), src_info.height(), target_color_type, src_info.alphaType(), src_info.colorSpace()
        )
        row_bytes = dst_info.minRowBytes()
        buf = bytearray(dst_info.computeByteSize(row_bytes))
        if not self.native.readPixels(dst_info, buf, row_bytes, 0, 0):
            return None
        dst_native = skia.Bitmap()
        dst_native.setInfo(dst_info, row_bytes)
        if not dst_native.installPixels(dst_info, buf, row_bytes):
            return None
        result = SKBitmap(_native=dst_native)
        result._pixel_buffer = buf
        return result

    def copy_to(self, dst: "SKBitmap", color_type: SKColorType) -> bool:
        copied = self.copy(color_type)
        if copied is None:
            return False
        dst._native = copied.native
        dst._pixel_buffer = copied._pixel_buffer
        return True

    def can_copy_to(self, color_type: SKColorType) -> bool:
        """SKBitmap.CanCopyTo: probes with a single-row buffer instead of
        allocating a full copy, since the caller only wants a yes/no.
        """
        src_info = self.native.info()
        probe_info = skia.ImageInfo.Make(
            src_info.width(), 1, color_type.value, src_info.alphaType(), src_info.colorSpace()
        )
        row_bytes = probe_info.minRowBytes()
        if row_bytes == 0:
            return False
        buf = bytearray(probe_info.computeByteSize(row_bytes))
        return bool(self.native.readPixels(probe_info, buf, row_bytes, 0, 0))

    def scale_pixels(self, dst: "SKBitmap", sampling: "SKSamplingOptions") -> bool:
        """SKBitmap.ScalePixels: not on ``skia.Bitmap`` itself, reached
        through ``skia.Pixmap.scalePixels`` on both bitmaps' pixmaps.
        """
        src_pixmap = skia.Pixmap()
        dst_pixmap = skia.Pixmap()
        if not self.native.peekPixels(src_pixmap):
            return False
        if not dst.native.peekPixels(dst_pixmap):
            return False
        return bool(src_pixmap.scalePixels(dst_pixmap, sampling.native))

    def extract_subset(self, dst: "SKBitmap", rect: "SKRectI") -> bool:
        """SKBitmap.ExtractSubset: unlike copy(), this legitimately shares
        the source's pixel buffer with dst, matching SkiaSharp.
        """
        return bool(self.native.extractSubset(dst.native, rect.native))

    @staticmethod
    def from_image(image: "SKImage") -> "SKBitmap":
        native = skia.Bitmap()
        image.native.asLegacyBitmap(native)
        return SKBitmap(_native=native)
