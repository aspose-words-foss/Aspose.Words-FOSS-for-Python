from __future__ import annotations
from skiasharp import SKFilterMode
from skiasharp import SKMipmapMode
from skiasharp import SKSamplingOptions
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from skiasharp import SKPaint


class GraphicsQualityOptions:
    __default_filter_mode: SKFilterMode = SKFilterMode.Linear
    __default_mipmap_mode: SKMipmapMode = SKMipmapMode.Linear
    __default_anti_aliasing: bool = True
    __default_sampling_options: SKSamplingOptions = SKSamplingOptions(SKFilterMode.Linear, SKMipmapMode.Linear)

    def __init__(self) -> None:
        self.__filter_mode: SKFilterMode = GraphicsQualityOptions.__default_filter_mode
        self.__mipmap_mode: SKMipmapMode = GraphicsQualityOptions.__default_mipmap_mode
        self.__text_anti_aliasing: bool = GraphicsQualityOptions.__default_anti_aliasing
        self.__graphics_anti_aliasing: bool = GraphicsQualityOptions.__default_anti_aliasing

    def apply(self, paint: SKPaint, isText: bool) -> None:
        paint.is_antialias = self.__text_anti_aliasing if isText else self.__graphics_anti_aliasing

    @staticmethod
    def apply_default(paint: SKPaint) -> None:
        paint.is_antialias = GraphicsQualityOptions.__default_anti_aliasing

    @staticmethod
    def default_sampling_options() -> SKSamplingOptions:
        return GraphicsQualityOptions.__default_sampling_options

    @property
    def filter_mode(self) -> SKFilterMode:
        return self.__filter_mode

    @filter_mode.setter
    def filter_mode(self, value: SKFilterMode) -> None:
        self.__filter_mode = value

    def get_sampling_options(self) -> SKSamplingOptions:
        return SKSamplingOptions(self.__filter_mode, self.__mipmap_mode)

    @property
    def graphics_anti_aliasing(self) -> bool:
        return self.__graphics_anti_aliasing

    @graphics_anti_aliasing.setter
    def graphics_anti_aliasing(self, value: bool) -> None:
        self.__graphics_anti_aliasing = value

    @property
    def mipmap_mode(self) -> SKMipmapMode:
        return self.__mipmap_mode

    @mipmap_mode.setter
    def mipmap_mode(self, value: SKMipmapMode) -> None:
        self.__mipmap_mode = value

    @property
    def text_anti_aliasing(self) -> bool:
        return self.__text_anti_aliasing

    @text_anti_aliasing.setter
    def text_anti_aliasing(self, value: bool) -> None:
        self.__text_anti_aliasing = value