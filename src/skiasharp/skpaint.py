from __future__ import annotations

from typing import TYPE_CHECKING

import skia

from skiasharp.skobject import SKObject
from skiasharp.iskskipobjectregistration import ISKSkipObjectRegistration

if TYPE_CHECKING:
    from skiasharp.skcolor import SKColor
    from skiasharp.skpaintstyle import SKPaintStyle
    from skiasharp.skblendmode import SKBlendMode
    from skiasharp.skshader import SKShader


class SKPaint(SKObject, ISKSkipObjectRegistration):
    """Wraps skia.Paint, mirroring SkiaSharp.SKPaint's public surface."""

    def __init__(self, *, _native=None):
        if _native is not None:
            self._native = _native
        else:
            self._native = skia.Paint()

    @property
    def native(self):
        """The underlying skia.Paint, for siblings that need to hand it to Skia."""
        return self._native

    @property
    def color(self) -> "SKColor":
        from skiasharp.skcolor import SKColor

        return SKColor(self._native.getColor())

    @color.setter
    def color(self, value: "SKColor") -> None:
        self._native.setColor(value.native)

    @property
    def is_antialias(self) -> bool:
        return bool(self._native.isAntiAlias())

    @is_antialias.setter
    def is_antialias(self, value: bool) -> None:
        self._native.setAntiAlias(bool(value))

    @property
    def style(self) -> "SKPaintStyle":
        from skiasharp.skpaintstyle import SKPaintStyle

        return SKPaintStyle(self._native.getStyle())

    @style.setter
    def style(self, value: "SKPaintStyle") -> None:
        self._native.setStyle(value.value)

    @property
    def blend_mode(self) -> "SKBlendMode":
        from skiasharp.skblendmode import SKBlendMode

        return SKBlendMode(self._native.getBlendMode())

    @blend_mode.setter
    def blend_mode(self, value: "SKBlendMode") -> None:
        self._native.setBlendMode(value.value)

    @property
    def shader(self) -> "SKShader | None":
        native_shader = self._native.refShader()
        if native_shader is None:
            return None
        from skiasharp.skshader import SKShader

        return SKShader(_native=native_shader)

    @shader.setter
    def shader(self, value: "SKShader | None") -> None:
        if value is None:
            # skia.Paint.setShader() only accepts an SkShader, it has no way
            # to take a null argument to clear the shader (unlike SkiaSharp's
            # SKPaint.Shader setter, which does). Rebuild the native paint
            # from scratch instead, carrying over the properties this
            # wrapper tracks: a fresh skia.Paint() starts out with no shader.
            old = self._native
            fresh = skia.Paint()
            fresh.setColor(old.getColor())
            fresh.setAntiAlias(old.isAntiAlias())
            fresh.setStyle(old.getStyle())
            fresh.setBlendMode(old.getBlendMode())
            self._native = fresh
        else:
            self._native.setShader(value.native)
