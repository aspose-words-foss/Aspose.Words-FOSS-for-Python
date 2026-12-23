from __future__ import annotations

from typing import TYPE_CHECKING

import skia

from skiasharp.iskskipobjectregistration import ISKSkipObjectRegistration
from skiasharp.skobject import SKObject

if TYPE_CHECKING:
    from skiasharp.skdata import SKData
    from skiasharp.skimageinfo import SKImageInfo


class SKCodec(SKObject, ISKSkipObjectRegistration):
    """SkiaSharp.SKCodec on top of skia.Codec: a decoder given its own data."""

    def __init__(self, *, _native=None):
        super().__init__(_native=_native)

    @classmethod
    def create(cls, data: "SKData") -> "SKCodec | None":
        """SKCodec.Create(SKData) -> skia.Codec.MakeFromData.

        Skia does not always recognize the format; then, as SkiaSharp does, we return None,
        rather than raising an exception.
        """
        try:
            native = skia.Codec.MakeFromData(data.native)
        except RuntimeError:
            # skia-python raises "Failed to make codec" where the C++ API
            # returns a null pointer; SkiaSharp hands back null, so do the same.
            return None
        if native is None:
            return None
        return cls(_native=native)

    @property
    def info(self) -> "SKImageInfo":
        """SKCodec.Info -> native.getInfo(), wrapped in SKImageInfo."""
        from skiasharp.skimageinfo import SKImageInfo

        return SKImageInfo(_native=self.native.getInfo())
