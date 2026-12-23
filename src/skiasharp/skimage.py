from __future__ import annotations

from typing import TYPE_CHECKING

from skiasharp.skobject import SKObject
from skiasharp.iskreferencecounted import ISKReferenceCounted

if TYPE_CHECKING:
    from skiasharp.skbitmap import SKBitmap
    from skiasharp.skrecti import SKRectI


class SKImage(SKObject, ISKReferenceCounted):
    """SkiaSharp.SKImage — an immutable image snapshot on top of ``skia.Image``.

    The class has no public constructor in C#: instances are assembled
    by factory methods (``FromBitmap`` etc.) or — inside the package — around
    an already-made ``skia.Image`` through the inherited keyword argument
    ``_native``. ``Dispose`` is declared on ``SkiaSharp.SKNativeObject`` and is
    not overridden here: the implementation comes through the chain SKNativeObject →
    SKObject → SKImage.
    """

    @staticmethod
    def from_bitmap(bitmap: "SKBitmap") -> "SKImage":
        """SKImage.FromBitmap(SKBitmap): a snapshot of the bitmap's current pixels.

        The mapping is direct — ``skia.Image.MakeFromBitmap``.
        """
        import skia

        native = skia.Image.MakeFromBitmap(bitmap.native)
        return SKImage(_native=native)

    def subset(self, rect: "SKRectI") -> "SKImage":
        """SKImage.Subset(SKRectI): a new SKImage over a region of the original.

        The mapping is direct — ``skia.Image.makeSubset``.
        """
        native = self.native.makeSubset(rect.native)
        return SKImage(_native=native)
