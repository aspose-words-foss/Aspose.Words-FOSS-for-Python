from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.model.drawing.textpathalignment import TextPathAlignment
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    TextPathAlignment = _lazy_import(globals(), 'TextPathAlignment', 'aspose.words_foss.model.drawing.textpathalignment', 'TextPathAlignment')


class TextPath:
    def __init__(self, parent: IShapeAttrSource) -> None:
        self.__parent: IShapeAttrSource = parent

    @property
    def bold(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextBold)

    @bold.setter
    def bold(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextBold, value)

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_shape_attr(key)

    @property
    def fit_path(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextBestFit)

    @fit_path.setter
    def fit_path(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextBestFit, value)

    @property
    def fit_shape(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextStretch)

    @fit_shape.setter
    def fit_shape(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextStretch, value)

    @property
    def font_family(self) -> str:
        return self.fetch_attr(shapeattr.GeoTextFont)

    @font_family.setter
    def font_family(self, value: str) -> None:
        self.set_attr(shapeattr.GeoTextFont, value)

    @property
    def italic(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextItalic)

    @italic.setter
    def italic(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextItalic, value)

    @property
    def kerning(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextKerning)

    @kerning.setter
    def kerning(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextKerning, value)

    @property
    def on(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextOn)

    @on.setter
    def on(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextOn, value)

    @property
    def reverse_rows(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextReverseRows)

    @reverse_rows.setter
    def reverse_rows(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextReverseRows, value)

    @property
    def rotate_letters(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextVertical)

    @rotate_letters.setter
    def rotate_letters(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextVertical, value)

    @property
    def same_letter_heights(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextNormalize)

    @same_letter_heights.setter
    def same_letter_heights(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextNormalize, value)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_shape_attr(key, value)

    @property
    def shadow(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextShadow)

    @shadow.setter
    def shadow(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextShadow, value)

    @property
    def size(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.GeoTextSize)))

    @size.setter
    def size(self, value: float) -> None:
        self.set_attr(shapeattr.GeoTextSize, convertutilcore.double_to_fixed(value))

    @property
    def small_caps(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextSmallCaps)

    @small_caps.setter
    def small_caps(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextSmallCaps, value)

    @property
    def spacing(self) -> float:
        return convertutilcore.fixed_to_double(int(self.fetch_attr(shapeattr.GeoTextSpacing)))

    @spacing.setter
    def spacing(self, value: float) -> None:
        self.set_attr(shapeattr.GeoTextSpacing, convertutilcore.double_to_fixed(value))
        self.set_attr(shapeattr.GeoTextTight, True)

    @property
    def strike_through(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextStrikeThrough)

    @strike_through.setter
    def strike_through(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextStrikeThrough, value)

    @property
    def text(self) -> str:
        return self.fetch_attr(shapeattr.GeoTextText)

    @text.setter
    def text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(shapeattr.GeoTextText, value)

    @property
    def text_path_alignment(self) -> TextPathAlignment:
        return TextPathAlignment(self.fetch_attr(shapeattr.GeoTextAlign))

    @text_path_alignment.setter
    def text_path_alignment(self, value: TextPathAlignment) -> None:
        self.set_attr(shapeattr.GeoTextAlign, value)

    @property
    def trim(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextShrinkFit)

    @trim.setter
    def trim(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextShrinkFit, value)

    @property
    def underline(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextUnderline)

    @underline.setter
    def underline(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextUnderline, value)

    @property
    def x_scale(self) -> bool:
        return self.fetch_attr(shapeattr.GeoTextDxMeasure)

    @x_scale.setter
    def x_scale(self, value: bool) -> None:
        self.set_attr(shapeattr.GeoTextDxMeasure, value)