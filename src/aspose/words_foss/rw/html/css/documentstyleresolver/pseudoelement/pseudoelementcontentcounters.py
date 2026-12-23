from __future__ import annotations

from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounterfunction import PseudoElementContentCounterFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class PseudoElementContentCounters(PseudoElementContentCounterFunction):
    def __init__(self, counterName: str, separator: str, counterStyle: NumberStyle) -> None:
        super().__init__(counterName, counterStyle)
        self.__separator: str = separator

    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        visitor.visit_counters(self.counter_name, self.__separator, self.counter_style)

    @staticmethod
    def parse(value: CssFunctionValue) -> PseudoElementContentCounters:
        syntax_is_valid = (
            (value.name == "counters")
            and PseudoElementContentCounterFunction.arguments_are_comma_separated(value.arguments)
            and ((value.arguments.count == 3) or (value.arguments.count == 5))
        )
        if not syntax_is_valid:
            # Error. Either function name or function syntax is invalid.
            return None

        counter_name = PseudoElementContentCounterFunction.parse_counter_parameter(value.arguments[0])
        if counter_name is None:
            # Error. The counter name must be a non-reserved identifier.
            return None

        # Parameter indexes are shifted because of comma separators.
        second_parameter = value.arguments[2]
        if second_parameter.value_type != CssValueType.String:
            # Error. The separator parameter must be a string.
            return None
        separator = second_parameter.value

        number_style = PseudoElementContentCounterFunction._default_number_style
        if value.arguments.count == 5:
            # Parameter indexes are shifted because of comma separators.
            counter_style = PseudoElementContentCounterFunction.parse_counter_parameter(value.arguments[4])
            if counter_style is None:
                # Error. The counter style must be a non-reserved identifier.
                return None
            number_style = PseudoElementContentCounterFunction.counter_style_to_number_style(counter_style)

        return PseudoElementContentCounters(counter_name, separator, number_style)

    def to_string(self) -> str:
        return "counters(" + self.counter_name + ', "' + self.__separator + '")'

    def __str__(self) -> str:
        return self.to_string()