from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.skia.images.pal.graphicsqualityoptions import GraphicsQualityOptions
    from skiasharp import SKBitmap
    from skiasharp import SKColor
    from skiasharp import SKDynamicMemoryWStream
    from skiasharp import SKEncodedImageFormat
    from skiasharp import SKPaint
    from skiasharp import SKPaintStyle
    from skiasharp import SKShader
else:
    GraphicsQualityOptions = _lazy_import(globals(), 'GraphicsQualityOptions', 'aspose.foundation.skia.images.pal.graphicsqualityoptions', 'GraphicsQualityOptions')
    SKColor = _lazy_import(globals(), 'SKColor', 'skiasharp', 'SKColor')
    SKDynamicMemoryWStream = _lazy_import(globals(), 'SKDynamicMemoryWStream', 'skiasharp', 'SKDynamicMemoryWStream')
    SKEncodedImageFormat = _lazy_import(globals(), 'SKEncodedImageFormat', 'skiasharp', 'SKEncodedImageFormat')
    SKPaint = _lazy_import(globals(), 'SKPaint', 'skiasharp', 'SKPaint')
    SKPaintStyle = _lazy_import(globals(), 'SKPaintStyle', 'skiasharp', 'SKPaintStyle')


class NativeBrushPal:
    def __init__(self) -> None:
        self._bitmap: SKBitmap = None
        self.__shader: SKShader = None
        self.__paint: SKPaint = SKPaint()
        GraphicsQualityOptions.apply_default(self.__paint)

        # This is brush, so style is always Fill.
        self.__paint.style = SKPaintStyle.Fill

    @property
    def bitmap(self) -> SKBitmap:
        return self._bitmap

    @property
    def color(self) -> SKColor:
        return self.__paint.color

    @color.setter
    def color(self, value: SKColor) -> None:
        self.__paint.color = value

    @overload
    def dispose(self) -> None: ...
    @overload
    def dispose(self, disposing: bool, /) -> None: ...
    def dispose(self, disposing: bool = ..., /) -> None:
        # Dispose shader.
        if self.__shader is not None:
            self.__shader.dispose()

        # Dispose bitmap. No need to check if bitmap is recycled, this check is made inside its Dispose method.
        if self._bitmap is not None:
            self._bitmap.dispose()

        # Dispose Paint.
        if self.__paint is not None:
            self.__paint.dispose()

    @staticmethod
    def dr_color_to_sk_color(c: DrColor) -> SKColor:
        sk_color = SKColor(c.to_argb() & 0xFFFFFFFF)
        return sk_color

    @staticmethod
    def dr_colors_to_sk_colors(colors: list[DrColor]) -> list[SKColor]:
        sk_colors: list[SKColor] = []
        for color in colors:
            sk_colors.append(NativeBrushPal.dr_color_to_sk_color(color))
        return sk_colors

    @property
    def paint(self) -> SKPaint:
        return self.__paint

    def set_shader(self, shader: SKShader) -> None:
        self.__shader = shader
        self.__paint.shader = shader

    @property
    def shader(self) -> SKShader:
        return self.__shader

    @staticmethod
    def to_byte_array(bmp: SKBitmap) -> list[int]:
        with SKDynamicMemoryWStream() as sk_stream:
            bmp.encode(sk_stream, SKEncodedImageFormat.Png, 100)
            with sk_stream.detach_as_data() as data:
                return data.to_array()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
