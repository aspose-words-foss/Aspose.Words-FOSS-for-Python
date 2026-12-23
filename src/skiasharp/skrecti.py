from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

try:
    import skia
except ImportError:  # pragma: no cover - environment without system libEGL/libGL
    skia = None


@dataclass(frozen=True, init=False, eq=True)
class SKRectI:
    """SkiaSharp.SKRectI — an immutable rectangle with integer bounds.

    Stores Left/Top/Right/Bottom, like the original struct. Outward, to skia-python,
    it is returned through the ``native`` property as ``skia.IRect``; a wrapper can be built
    around an already-made ``skia.IRect`` by passing it as the keyword
    argument ``_native`` — this is how the package's neighboring types assemble SKRectI around
    a result that Skia already returned to them.
    """

    left: int
    top: int
    right: int
    bottom: int

    def __init__(
        self,
        left: int = 0,
        top: int = 0,
        right: int = 0,
        bottom: int = 0,
        *,
        _native: Optional[Any] = None,
    ) -> None:
        if _native is not None:
            left = int(_native.left())
            top = int(_native.top())
            right = int(_native.right())
            bottom = int(_native.bottom())
        object.__setattr__(self, "left", left)
        object.__setattr__(self, "top", top)
        object.__setattr__(self, "right", right)
        object.__setattr__(self, "bottom", bottom)

    @property
    def width(self) -> int:
        """SKRectI.Width — Right - Left."""
        return self.right - self.left

    @property
    def height(self) -> int:
        """SKRectI.Height — Bottom - Top."""
        return self.bottom - self.top

    @property
    def native(self) -> Any:
        """Returns the rectangle as ``skia.IRect`` for passing into Skia."""
        if skia is None:
            raise NotImplementedError(
                "skia-python is unavailable (system libEGL.so.1 and "
                "libGL.so.1 are needed) — without it there is no skia.IRect that the "
                "native SKRectI"
            )
        return skia.IRect.MakeLTRB(self.left, self.top, self.right, self.bottom)
