from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import skia

from skiasharp.iskskipobjectregistration import ISKSkipObjectRegistration
from skiasharp.skobject import SKObject

if TYPE_CHECKING:
    from skiasharp.skmatrix import SKMatrix


class SKPath(SKObject, ISKSkipObjectRegistration):
    """The Python counterpart of SkiaSharp.SKPath — a thin wrapper over skia.Path."""

    def __init__(self, *, _native: Optional["skia.Path"] = None) -> None:
        self._native = _native if _native is not None else skia.Path()

    @property
    def native(self) -> "skia.Path":
        return self._native

    def transform(self, matrix: "SKMatrix") -> None:
        """SKPath.Transform(in SKMatrix) -> native.transform.

        Transforms the path in place, as SkiaSharp does: `MatrixPal`
        .CreateTransformedShape builds the shape exactly this way.
        """
        self._native.transform(matrix.native)
