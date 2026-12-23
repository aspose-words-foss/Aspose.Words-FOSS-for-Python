from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import skia


@dataclass(frozen=True)
class SKRect:
    """Immutable float rectangle (left/top/right/bottom), mirroring SkiaSharp's SKRect.

    SkiaSharp's SKRect is a mutable struct (its fields have setters); this port
    keeps it immutable, per the package's convention for value types that
    implement IEquatable<T> in the original library. Members that mutate in
    C# (Inflate, Offset, Intersect, Union) return a new SKRect here instead.
    """

    left: float = 0.0
    top: float = 0.0
    right: float = 0.0
    bottom: float = 0.0

    def __init__(
        self,
        left: float = 0.0,
        top: float = 0.0,
        right: float = 0.0,
        bottom: float = 0.0,
        *,
        _native: Optional["skia.Rect"] = None,
    ) -> None:
        if _native is not None:
            left = float(_native.left())
            top = float(_native.top())
            right = float(_native.right())
            bottom = float(_native.bottom())
        else:
            left = float(left)
            top = float(top)
            right = float(right)
            bottom = float(bottom)
        object.__setattr__(self, "left", left)
        object.__setattr__(self, "top", top)
        object.__setattr__(self, "right", right)
        object.__setattr__(self, "bottom", bottom)

    # -- factories ----------------------------------------------------

    @staticmethod
    def create(x: float, y: float, width: float, height: float) -> "SKRect":
        """SKRect.Create(x, y, width, height)."""
        return SKRect(x, y, x + width, y + height)

    @staticmethod
    def union(a: "SKRect", b: "SKRect") -> "SKRect":
        """Static SKRect.Union(a, b): smallest rect containing both."""
        return SKRect(
            min(a.left, b.left),
            min(a.top, b.top),
            max(a.right, b.right),
            max(a.bottom, b.bottom),
        )

    @staticmethod
    def intersect(a: "SKRect", b: "SKRect") -> Optional["SKRect"]:
        """Static SKRect.Intersect(a, b). C# uses a bool return plus an out
        parameter; since SKRect is immutable here and Python has no out
        parameters, this returns the intersection or None when it is empty.
        """
        left = max(a.left, b.left)
        top = max(a.top, b.top)
        right = min(a.right, b.right)
        bottom = min(a.bottom, b.bottom)
        if left >= right or top >= bottom:
            return None
        return SKRect(left, top, right, bottom)

    # -- properties -----------------------------------------------------

    @property
    def width(self) -> float:
        return self.right - self.left

    @property
    def height(self) -> float:
        return self.bottom - self.top

    @property
    def mid_x(self) -> float:
        return (self.left + self.right) / 2.0

    @property
    def mid_y(self) -> float:
        return (self.top + self.bottom) / 2.0

    @property
    def is_empty(self) -> bool:
        return not (self.left < self.right and self.top < self.bottom)

    # -- instance members -------------------------------------------------

    def contains(self, *args) -> bool:
        """Contains(x, y) or Contains(SKRect) depending on the arguments."""
        if len(args) == 2:
            x, y = args
            return self.left <= x < self.right and self.top <= y < self.bottom
        if len(args) == 1:
            other = args[0]
            return (
                self.left <= other.left
                and other.right <= self.right
                and self.top <= other.top
                and other.bottom <= self.bottom
            )
        raise TypeError("contains() expects (x, y) or (SKRect,)")

    def intersects_with(self, other: "SKRect") -> bool:
        return (
            self.left < other.right
            and other.left < self.right
            and self.top < other.bottom
            and other.top < self.bottom
        )

    def inflate(self, dx: float, dy: float) -> "SKRect":
        """Non-mutating counterpart of SkiaSharp's Inflate(dx, dy): returns a
        new, larger SKRect rather than mutating this one in place.
        """
        return SKRect(self.left - dx, self.top - dy, self.right + dx, self.bottom + dy)

    def offset(self, dx: float, dy: float) -> "SKRect":
        """Non-mutating counterpart of SkiaSharp's Offset(dx, dy): returns a
        new, shifted SKRect rather than mutating this one in place.
        """
        return SKRect(self.left + dx, self.top + dy, self.right + dx, self.bottom + dy)

    # -- native interop ----------------------------------------------------

    @property
    def native(self) -> "skia.Rect":
        return skia.Rect.MakeLTRB(self.left, self.top, self.right, self.bottom)


SKRect.empty = SKRect(0.0, 0.0, 0.0, 0.0)
