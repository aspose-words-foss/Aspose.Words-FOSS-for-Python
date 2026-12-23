from __future__ import annotations

import skia

from skiasharp.skobject import SKObject
from skiasharp.isknonvirtualreferencecounted import ISKNonVirtualReferenceCounted


class SKColorSpace(SKObject):
    """Python stand-in for SkiaSharp.SKColorSpace, backed by skia.ColorSpace.

    In C#, SKColorSpace implements SKObject and ISKNonVirtualReferenceCounted.
    ISKReferenceCounted already arrives through SKObject's inheritance chain
    (see skdata.py), so direct inheritance from ISKNonVirtualReferenceCounted
    together with SKObject gives Python two incompatible requirements on the order of the same
    ancestors, and breaks MRO construction. The interface is empty (no members),
    so it is enough to register SKColorSpace as its virtual
    subclass: the isinstance check works, and the interface does not enter the
    class's linearization.

    Only the sRGB factory and resource disposal are needed here: these are the only
    members that the ported project uses (see ctx.uses).
    """

    def __init__(self, *, _native=None):
        self._native = _native

    @staticmethod
    def create_srgb() -> "SKColorSpace":
        return SKColorSpace(_native=skia.ColorSpace.MakeSRGB())

    @property
    def native(self):
        return self._native

    def dispose(self) -> None:
        """Release the wrapped native object. Idempotent, like SKNativeObject.Dispose
        (the concrete Dispose contract this class stands behind).
        """
        self._native = None

    def __enter__(self) -> "SKColorSpace":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.dispose()


ISKNonVirtualReferenceCounted.register(SKColorSpace)
