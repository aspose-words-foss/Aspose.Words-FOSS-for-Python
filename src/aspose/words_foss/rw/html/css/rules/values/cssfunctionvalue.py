from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssFunctionValue(CssValue):
    @overload
    def __init__(self, name: str, arguments: CssValueList, /) -> None: ...
    @overload
    def __init__(self, name: str, value: CssValue, /) -> None: ...
    def __init__(self, name: str, arguments: CssValueList | CssValue, /) -> None:
        if not isinstance(arguments, CssValueList):
            arguments = CssValueList(arguments)
        super().__init__(CssValueType.Function, CssFunctionValue.get_css(name, arguments))
        self.__name: str = name
        self.__arguments: CssValueList = CssValueList(arguments)
        self.__value: str = CssFunctionValue.get_css(self.__name, self.__arguments)

    @property
    def arguments(self) -> CssValueList:
        return self.__arguments

    def do_equals(self, other: CssValue) -> bool:
        other_function: CssFunctionValue = other
        return stringutil.equals_ignore_case(self.__name, other_function.__name) and self.__arguments.equals(other_function.__arguments)

    @staticmethod
    def get_css(name: str, argument: CssValueList) -> str:
        sb = StringBuilder()
        CssFunctionValue.to_css(name, argument, sb)
        return sb.to_string()

    @property
    def name(self) -> str:
        return self.__name

    def parse_as_color(self) -> DrColor:
        from aspose.words_foss.rw.html.css.parser import csscolorparser
        name = self.name
        if name == "rgb":
            return csscolorparser.parse_rgb_function_color(self.arguments)
        if name == "hsl":
            return csscolorparser.parse_hsl_function_color(self.arguments)
        return None

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(name: str, argument: CssValueList, sb: StringBuilder, /) -> None: ...
    def to_css(self, sb: StringBuilder | str, argument: CssValueList = ..., sb_3: StringBuilder = ..., /) -> None:
        if isinstance(self, CssFunctionValue):
            name = self.__name
            arguments = self.__arguments
            builder = sb
        else:
            name = self
            arguments = sb
            builder = argument
        builder.append(name)
        builder.append("(")
        builder.append(arguments.to_css())
        builder.append(")")

    @property
    def value(self) -> str:
        return self.__value