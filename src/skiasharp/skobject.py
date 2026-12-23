from __future__ import annotations

from typing import Any, Optional

from skiasharp.sknativeobject import SKNativeObject


class SKObject(SKNativeObject):
    """SkiaSharp.SKObject: the common ancestor of wrappers over Skia's native objects.

    Inherits from SKNativeObject: that one carries `dispose()`, `_check_not_disposed()`
    and `__enter__`/`__exit__` (the Python equivalent of `using`); SKObject
    adds only what is specific to storing the native object itself —
    a constructor with `_native=` and a `native` property that returns it,
    but only while the object is alive: after `dispose()`, accessing `native` raises
    `ValueError`, as SkiaSharp throws `ObjectDisposedException`.
    """

    def __init__(self, *, _native: Optional[Any] = None) -> None:
        self._native = _native

    @property
    def native(self):
        self._check_not_disposed()
        return self._native
