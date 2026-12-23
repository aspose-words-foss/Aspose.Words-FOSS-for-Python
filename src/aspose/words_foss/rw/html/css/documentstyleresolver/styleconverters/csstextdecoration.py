from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
else:
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    CssTextDecorationPropertyValue = _lazy_import(globals(), 'CssTextDecorationPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue', 'CssTextDecorationPropertyValue')


class CssTextDecoration:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, underline: NullableBool, strikeThrough: NullableBool, underlineColor: DrColor, /) -> None: ...
    def __init__(self, underline: NullableBool = ..., strikeThrough: NullableBool = ..., underlineColor: DrColor = ..., /) -> None:
        if underline is ...:
            # Empty constructor.
            self.__underline = NullableBool.NotDefined
            self.__strike_through = NullableBool.NotDefined
            self.__underline_color = None
            return
        self.__underline = underline
        self.__strike_through = strikeThrough
        self.__underline_color = underlineColor

    def apply(self, declarations: CssDeclarationCollection, clearOnNone: bool) -> CssTextDecoration:
        underline = self.__underline
        strike_through = self.__strike_through
        underline_color = self.__underline_color

        # 'text-decoration: none' is not propagated to inner elements so we don't propagate False values.
        if underline == NullableBool.False_:
            underline = NullableBool.NotDefined
        if strike_through == NullableBool.False_:
            strike_through = NullableBool.NotDefined

        text_decoration_value = CssTextDecoration.get_text_decoration(declarations)
        if text_decoration_value is not None:
            if text_decoration_value.is_none:
                if clearOnNone:
                    underline = NullableBool.False_
                    underline_color = None
                    strike_through = NullableBool.False_
            else:
                if text_decoration_value.is_underline:
                    underline = NullableBool.True_
                    underline_color = declarations.get_color("color")
                if text_decoration_value.is_line_through:
                    strike_through = NullableBool.True_

        return CssTextDecoration(underline, strike_through, underline_color)

    @staticmethod
    def get_text_decoration(declarations: CssDeclarationCollection) -> CssTextDecorationPropertyValue:

        declaration = declarations["text-decoration"]
        if declaration is None:
            return None

        text_declaration_value = declaration.value
        return text_declaration_value if isinstance(text_declaration_value, CssTextDecorationPropertyValue) else None

    @property
    def strike_through(self) -> NullableBool:
        return self.__strike_through

    @property
    def underline(self) -> NullableBool:
        return self.__underline

    @property
    def underline_color(self) -> DrColor:
        return self.__underline_color

    def without_underline(self) -> CssTextDecoration:
        return CssTextDecoration(NullableBool.NotDefined, self.__strike_through, None)