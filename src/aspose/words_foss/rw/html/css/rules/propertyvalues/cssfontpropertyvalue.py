from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from dotnet.encoding import StringBuilder
else:
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssFontPropertyValue(CssPropertyValue):
    @overload
    def __init__(self, fontStyle: CssValue, fontVariant: CssValue, fontWeight: CssValue, fontSize: CssValue, lineHeight: CssValue, fontFamily: CssValue, /) -> None: ...

    @overload
    def __init__(self, fontSize: CssValue, fontFamily: CssValue, /) -> None: ...

    def __init__(self, fontStyle: CssValue, fontVariant: CssValue, fontWeight: CssValue = ..., fontSize: CssValue = ..., lineHeight: CssValue = ..., fontFamily: CssValue = ..., /) -> None:
        if fontWeight is ... and fontSize is ... and lineHeight is ... and fontFamily is ...:
            # this(null, null, null, fontSize, null, fontFamily)
            fontSize, fontFamily = fontStyle, fontVariant
            fontStyle = fontVariant = fontWeight = lineHeight = None
        fontStyle, fontVariant, fontWeight, fontSize, lineHeight, fontFamily = (
            None if value is ... else value
            for value in (fontStyle, fontVariant, fontWeight, fontSize, lineHeight, fontFamily)
        )
        super().__init__(CssFontPropertyValue.create_values(fontStyle, fontVariant, fontWeight, fontSize, lineHeight, fontFamily))

        self.__font_style: CssValue = fontStyle
        self.__font_variant: CssValue = fontVariant
        self.__font_weight: CssValue = fontWeight
        self.__font_size: CssValue = fontSize
        self.__line_height: CssValue = lineHeight
        self.__font_family: CssValue = fontFamily

    @staticmethod
    def create_values(fontStyle: CssValue, fontVariant: CssValue, fontWeight: CssValue, fontSize: CssValue, lineHeight: CssValue, fontFamily: CssValue) -> CssValueList:

        values = CssValueList()
        if fontStyle is not None:
            values.add(fontStyle)
        if fontVariant is not None:
            values.add(fontVariant)
        if fontWeight is not None:
            values.add(fontWeight)
        values.add(fontSize)
        if lineHeight is not None:
            values.add(lineHeight)
        values.add(fontFamily)
        return values

    def value_to_css(self, sb: StringBuilder) -> None:
        delimiter = ' '
        delimiter_needed = False

        if self.__font_style is not None:
            self.__font_style.to_css(sb)
            delimiter_needed = True

        if self.__font_variant is not None:
            if delimiter_needed:
                sb.append(delimiter)
            self.__font_variant.to_css(sb)
            delimiter_needed = True

        if self.__font_weight is not None:
            if delimiter_needed:
                sb.append(delimiter)
            self.__font_weight.to_css(sb)
            delimiter_needed = True

        if delimiter_needed:
            sb.append(delimiter)
        self.__font_size.to_css(sb)

        if self.__line_height is not None:
            sb.append('/')
            self.__line_height.to_css(sb)

        sb.append(delimiter)
        self.__font_family.to_css(sb)