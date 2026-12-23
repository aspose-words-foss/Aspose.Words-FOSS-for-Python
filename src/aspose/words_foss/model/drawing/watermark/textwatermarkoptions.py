from __future__ import annotations
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.watermark.watermarklayout import WatermarkLayout
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.document import wordutil
else:
    WatermarkLayout = _lazy_import(globals(), 'WatermarkLayout', 'aspose.words_foss.model.drawing.watermark.watermarklayout', 'WatermarkLayout')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')


class TextWatermarkOptions:
    __auto_size: float = 0.0

    def __init__(self) -> None:
        self.__font_family: str = "Calibri"
        # Color.Silver: the package has no named colours, so its ARGB value is used.
        self.__color: Color = Color.from_argb(255, 192, 192, 192)
        self.__is_semitransparent: bool = True
        self.__font_size: float = TextWatermarkOptions.__auto_size
        self.__layout: WatermarkLayout = WatermarkLayout.Diagonal

    @property
    def color(self) -> Color:
        return self.__color

    @color.setter
    def color(self, value: Color) -> None:
        self.__color = value

    @property
    def font_family(self) -> str:
        return self.__font_family

    @font_family.setter
    def font_family(self, value: str) -> None:
        self.__font_family = value

    @property
    def font_size(self) -> float:
        return self.__font_size

    @font_size.setter
    def font_size(self, value: float) -> None:
        self.set_font_size_internal(value)

    @property
    def is_auto_size(self) -> bool:
        return self.__font_size == TextWatermarkOptions.__auto_size

    @property
    def is_semitrasparent(self) -> bool:
        return self.__is_semitransparent

    @is_semitrasparent.setter
    def is_semitrasparent(self, value: bool) -> None:
        self.__is_semitransparent = value

    @property
    def layout(self) -> WatermarkLayout:
        return self.__layout

    @layout.setter
    def layout(self, value: WatermarkLayout) -> None:
        self.__layout = value

    def set_font_size_internal(self, value: float) -> None:
        self.__font_size = float(argumentutil.validate_range(
            value,
            TextWatermarkOptions.__auto_size,
            TextWatermarkOptions.__auto_size,
            wordutil.MaxFontSize,
            wordutil.MaxFontSize,
            True,
            "Size",
        ))