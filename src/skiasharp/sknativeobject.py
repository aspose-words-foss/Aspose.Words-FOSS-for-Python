"""Python stand-in for SkiaSharp.SKNativeObject.

SKNativeObject is the SkiaSharp base for wrapper types that own a native
Skia object and implement ``IDisposable``. Concrete package types (SKBitmap,
SKImage, SKPaint, ...) derive from it and store the wrapped skia-python
object in ``self._native``, set from their own ``__init__``.
"""
from __future__ import annotations

from typing import Any, Optional


class SKNativeObject:
    """Base for SkiaSharp types that own a native skia-python object.

    In SkiaSharp this class is abstract: it is never instantiated on its
    own, only through a concrete subclass that sets ``self._native`` to
    the wrapped skia-python object. That subclass is also where the
    ``native`` read-only property is expected to live, since the type of
    ``_native`` differs per subclass.

    ``dispose`` releases the reference held in ``_native`` (sets it to
    ``None``) and is idempotent, matching SkiaSharp's ``Dispose``. Skia's
    own reference counting has no equivalent here: the underlying
    skia-python object is reclaimed by the garbage collector once nothing
    references it any more, ``dispose`` merely drops this wrapper's own
    reference so the wrapper itself reports itself as disposed.

    Accessing a member that needs ``_native`` after disposal is where
    SkiaSharp would raise ``ObjectDisposedException``; a subclass mirrors
    that by calling :meth:`_check_not_disposed` at the top of such members,
    which raises ``ValueError`` instead.
    """

    _native: Optional[Any]

    def dispose(self) -> None:
        """Release the wrapped native object. Safe to call more than once."""
        self._native = None

    def _check_not_disposed(self) -> None:
        """Raise ValueError if this object has already been disposed.

        A subclass calls this at the start of any member that touches
        ``_native``, so using the wrapper after :meth:`dispose` fails the
        way SkiaSharp's ``ObjectDisposedException`` would, instead of
        failing deep inside skia-python with an unrelated error.
        """
        if getattr(self, "_native", None) is None:
            raise ValueError(
                f"{type(self).__name__} has been disposed and can no "
                "longer be used"
            )

    def __enter__(self) -> "SKNativeObject":
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.dispose()
