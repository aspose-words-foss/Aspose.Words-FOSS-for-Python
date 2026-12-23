"""Python stand-in for SkiaSharp.SKShader (skia.Shader underneath).

The project never calls a member of SKShader directly: it only ever names
the type (`SKPaint.Shader` returns and accepts one). This class is
therefore a thin holder around the native `skia.Shader` object, following
the package convention of `_native` / `native`.
"""
from __future__ import annotations

from skiasharp.iskreferencecounted import ISKReferenceCounted
from skiasharp.skobject import SKObject


class SKShader(SKObject):
    """Stand-in for SkiaSharp.SKShader.

    Wraps whatever `skia.Shader` another part of this package produced
    (for example `SKPaint.shader`'s getter around `paint.refShader()`), so
    that a `SKShader` value can be passed back into skia-python calls via
    `.native` without re-creating the underlying shader.

    SkiaSharp's SKShader implements both SKObject and ISKReferenceCounted.
    ISKReferenceCounted already reaches every SKObject through SKObject's
    own inheritance chain, so declaring it again here as an extra base
    (`class SKShader(SKObject, ISKReferenceCounted)`) hands Python two
    inconsistent orderings for the same ancestor, and the MRO cannot be
    built (`TypeError: Cannot create a consistent method resolution
    order`) - the same failure SKData ran into and worked around. Since
    the interface has no members to inherit, registering SKShader as its
    virtual subclass keeps `isinstance(shader, ISKReferenceCounted)` true
    without folding it into the class's linearization.
    """

    def __init__(self, *, _native=None):
        super().__init__()
        self._native = _native

    @property
    def native(self):
        """The wrapped skia.Shader object, for passing into skia-python calls."""
        return self._native


ISKReferenceCounted.register(SKShader)
