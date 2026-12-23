from __future__ import annotations

import skia


class SKColor:
    """SkiaSharp.SKColor: an immutable 32-bit ARGB color.

    Stores a single packed value in ARGB format, as
    skia-python (skia.ColorGetA/R/G/B, skia.Color). Outward, to skia-python,
    it is returned as a plain int through `native`.
    """

    __slots__ = ("_argb",)

    def __init__(
        self,
        red: int = 0,
        green: int | None = None,
        blue: int | None = None,
        alpha: int | None = None,
        *,
        _native: int | None = None,
    ) -> None:
        if _native is not None:
            argb = int(_native) & 0xFFFFFFFF
        elif green is None and blue is None:
            if alpha is not None:
                raise TypeError("SKColor(alpha=...) requires red, green and blue")
            argb = int(red) & 0xFFFFFFFF
        else:
            r = int(red)
            g = int(green) if green is not None else 0
            b = int(blue) if blue is not None else 0
            a = int(alpha) if alpha is not None else 255
            argb = int(skia.Color(r, g, b, a)) & 0xFFFFFFFF
        object.__setattr__(self, "_argb", argb)

    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError("SKColor is immutable")

    @property
    def red(self) -> int:
        return skia.ColorGetR(self._argb)

    @property
    def green(self) -> int:
        return skia.ColorGetG(self._argb)

    @property
    def blue(self) -> int:
        return skia.ColorGetB(self._argb)

    @property
    def alpha(self) -> int:
        return skia.ColorGetA(self._argb)

    @property
    def native(self) -> int:
        return self._argb

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SKColor):
            return NotImplemented
        return self._argb == other._argb

    def __hash__(self) -> int:
        return hash(self._argb)

    def __repr__(self) -> str:
        return (
            f"SKColor(red={self.red}, green={self.green}, "
            f"blue={self.blue}, alpha={self.alpha})"
        )
