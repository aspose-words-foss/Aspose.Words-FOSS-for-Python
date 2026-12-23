"""Python stand-in for SkiaSharp.SKDynamicMemoryWStream, backed by skia.DynamicMemoryWStream."""
from __future__ import annotations

from typing import TYPE_CHECKING

import skia

from skiasharp.skwstream import SKWStream

if TYPE_CHECKING:
    from skiasharp.skdata import SKData


class SKDynamicMemoryWStream(SKWStream):
    """Growable in-memory write stream that SKBitmap.Encode (and friends) write into,
    later collected with detach_as_data() as SkiaSharp's SKDynamicMemoryWStream does."""

    def __init__(self, *, _native=None):
        self._native = _native if _native is not None else skia.DynamicMemoryWStream()

    @property
    def native(self):
        return self._native

    def write(self, data: bytes) -> bool:
        """Appends bytes to the stream, mirroring SkiaSharp's SKWStream.Write(byte[])."""
        return bool(self._native.write(bytes(data)))

    def detach_as_data(self) -> "SKData":
        """Returns everything written so far as an immutable SKData and resets the stream,
        as SkiaSharp's SKDynamicMemoryWStream.DetachAsData does."""
        from skiasharp.skdata import SKData

        return SKData(_native=self._native.detachAsData())
