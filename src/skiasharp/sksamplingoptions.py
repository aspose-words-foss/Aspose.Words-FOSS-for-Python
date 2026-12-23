"""Python stand-in for SkiaSharp.SKSamplingOptions.

Immutable struct describing how Skia samples pixels when scaling or
transforming an image. Wraps skia.SamplingOptions; the wrapped native
object is handed out through ``native`` so sibling wrappers (SKCanvas,
SKBitmap) can pass it straight into skia-python.

Only the plain filter/mipmap constructors are modelled. SkiaSharp also
offers an SKCubicResampler overload, but nothing in this port builds an
SKSamplingOptions from a cubic resampler, so that overload is left out
rather than half-implemented.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import skia

if TYPE_CHECKING:
    from skiasharp.skfiltermode import SKFilterMode
    from skiasharp.skmipmapmode import SKMipmapMode


class SKSamplingOptions:
    """Struct-like value type; equality and hashing follow the C# fields."""

    __slots__ = ("_filter", "_mipmap", "_native")

    def __init__(
        self,
        filter: "SKFilterMode | None" = None,
        mipmap: "SKMipmapMode | None" = None,
        *,
        _native=None,
    ):
        if _native is not None:
            native = _native
        elif filter is None:
            native = skia.SamplingOptions()
        elif mipmap is None:
            native = skia.SamplingOptions(filter.value)
        else:
            native = skia.SamplingOptions(filter.value, mipmap.value)

        self._filter = filter
        self._mipmap = mipmap
        self._native = native

    @property
    def native(self):
        return self._native

    def __eq__(self, other):
        if not isinstance(other, SKSamplingOptions):
            return NotImplemented
        return self._filter == other._filter and self._mipmap == other._mipmap

    def __ne__(self, other):
        result = self.__eq__(other)
        if result is NotImplemented:
            return result
        return not result

    def __hash__(self):
        return hash((self._filter, self._mipmap))

    def __repr__(self):
        return f"SKSamplingOptions(filter={self._filter!r}, mipmap={self._mipmap!r})"


SKSamplingOptions.default = SKSamplingOptions()
