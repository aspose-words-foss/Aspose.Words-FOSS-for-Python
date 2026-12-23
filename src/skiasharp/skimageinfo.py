"""Wrapper for SkiaSharp.SKImageInfo over skia.ImageInfo.

SKImageInfo is a C# struct (value type, IEquatable<SKImageInfo>) describing
the dimensions, colour layout and colour space of a bitmap. It is kept here
as an immutable Python object holding the same five fields, with `native`
lazily building the corresponding `skia.ImageInfo` for siblings (SKBitmap,
SKCodec, SKCanvas, ...) that need to pass it into skia-python calls.
"""
from __future__ import annotations

from typing import Optional

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from skiasharp.skalphatype import SKAlphaType
    from skiasharp.skcolorspace import SKColorSpace
    from skiasharp.skcolortype import SKColorType
else:
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp.skalphatype', 'SKAlphaType')
    SKColorSpace = _lazy_import(globals(), 'SKColorSpace', 'skiasharp.skcolorspace', 'SKColorSpace')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp.skcolortype', 'SKColorType')


class SKImageInfo:
    """Immutable value type: width, height, colour type, alpha type, colour space."""

    def __init__(
        self,
        width: int = 0,
        height: int = 0,
        color_type: Optional[SKColorType] = None,
        alpha_type: Optional[SKAlphaType] = None,
        color_space: Optional[SKColorSpace] = None,
        *,
        _native=None,
    ) -> None:
        if _native is not None:
            # Built around an info Skia already has — SKCodec.Info, SKBitmap.Info.
            # The fields have to be read off it: caching the native alone leaves
            # every such info reporting 0x0 and Unknown, which is what
            # BitmapCorePal.LoadImageWithCodec would then allocate.
            width = _native.width()
            height = _native.height()
            color_type = SKColorType(_native.colorType())
            alpha_type = SKAlphaType(_native.alphaType())
            space = _native.colorSpace()
            color_space = SKColorSpace(_native=space) if space is not None else None
        self._width = int(width)
        self._height = int(height)
        self._color_type = color_type if color_type is not None else SKColorType.Unknown
        self._alpha_type = alpha_type if alpha_type is not None else SKAlphaType.Unknown
        self._color_space = color_space
        self._native_cache = _native

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    @property
    def color_type(self) -> SKColorType:
        return self._color_type

    @property
    def alpha_type(self) -> SKAlphaType:
        return self._alpha_type

    @property
    def color_space(self) -> Optional[SKColorSpace]:
        return self._color_space

    @property
    def native(self):
        """The underlying skia.ImageInfo, built on first access and cached."""
        if self._native_cache is None:
            import skia

            if self._color_space is not None:
                self._native_cache = skia.ImageInfo.Make(
                    self._width,
                    self._height,
                    self._color_type.value,
                    self._alpha_type.value,
                    self._color_space.native,
                )
            else:
                self._native_cache = skia.ImageInfo.Make(
                    self._width,
                    self._height,
                    self._color_type.value,
                    self._alpha_type.value,
                )
        return self._native_cache

    @property
    def bytes_size(self) -> int:
        # skia.ImageInfo.computeByteSize requires an explicit rowBytes; SkiaSharp's
        # parameterless SKImageInfo.BytesSize uses the info's own minimal row stride.
        native = self.native
        return int(native.computeByteSize(native.minRowBytes()))

    @property
    def row_bytes(self) -> int:
        return int(self.native.minRowBytes())

    @property
    def is_opaque(self) -> bool:
        return bool(self.native.isOpaque())

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SKImageInfo):
            return NotImplemented
        return (
            self._width == other._width
            and self._height == other._height
            and self._color_type == other._color_type
            and self._alpha_type == other._alpha_type
            and self._color_space == other._color_space
        )

    def __hash__(self) -> int:
        try:
            cs_hash = hash(self._color_space)
        except TypeError:
            cs_hash = id(self._color_space)
        return hash((self._width, self._height, self._color_type, self._alpha_type, cs_hash))

    def __repr__(self) -> str:
        return (
            f"SKImageInfo(width={self._width}, height={self._height}, "
            f"color_type={self._color_type!r}, alpha_type={self._alpha_type!r}, "
            f"color_space={self._color_space!r})"
        )
