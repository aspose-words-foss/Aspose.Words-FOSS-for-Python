from __future__ import annotations
from aspose.words_foss.model.numbering.numberstyle import NumberStyle
from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentpart import PseudoElementContentPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class PseudoElementContentCounterFunction(PseudoElementContentPart):
    _default_number_style: NumberStyle = NumberStyle.Arabic

    def __init__(self, counterName: str, counterStyle: NumberStyle) -> None:
        super().__init__()
        self.__counter_name = counterName
        self.__counter_style = counterStyle

    @staticmethod
    def arguments_are_comma_separated(arguments: CssValueList) -> bool:
        # Both 'counter' and 'counters' functions have common syntax: they accept a comma-separated list of arguments.

        # All even arguments must be commas so the total number of arguments must be odd.
        if (arguments.count % 2) != 1:
            # Error. Arguments are not separated by commas.
            return False
        for i in range(1, arguments.count, 2):
            if arguments[i].value_type != CssValueType.Comma:
                # Error. Arguments are not separated by commas.
                return False

        return True

    @property
    def counter_name(self) -> str:
        return self.__counter_name

    @property
    def counter_style(self) -> NumberStyle:
        return self.__counter_style

    @staticmethod
    def counter_style_to_number_style(counterStyle: str) -> NumberStyle:
        # Here we check only values, which are also used in HtmlListItemMarker class (except bullet values).
        # counter style values are case-insensitive.
        style = counterStyle.lower()
        if style in ("decimal", "arabic-indic"):
            # WORDSNET-26977 Add support for "arabic-indic" list style.
            return NumberStyle.Arabic
        if style == "decimal-leading-zero":
            return NumberStyle.LeadingZero
        if style in ("lower-latin", "lower-alpha", "lower-greek"):
            return NumberStyle.LowercaseLetter
        if style in ("upper-latin", "upper-alpha", "upper-greek"):
            return NumberStyle.UppercaseLetter
        if style == "lower-roman":
            return NumberStyle.LowercaseRoman
        if style == "upper-roman":
            return NumberStyle.UppercaseRoman
        return PseudoElementContentCounterFunction._default_number_style

    @staticmethod
    def parse_counter_parameter(parameter: CssValue) -> str:
        if parameter.value_type == CssValueType.Identifier:
            return parameter.value
        return None