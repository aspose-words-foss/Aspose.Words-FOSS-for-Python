from __future__ import annotations

from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounterfunction import PseudoElementContentCounterFunction
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle


class PseudoElementContentCounter(PseudoElementContentCounterFunction):
    def __init__(self, counterName: str, counterStyle: NumberStyle) -> None:
        super().__init__(counterName, counterStyle)

    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        visitor.visit_counter(self.counter_name, self.counter_style)

    @staticmethod
    def parse(value: CssFunctionValue) -> PseudoElementContentCounter:
        syntax_is_valid = (
            value.name == "counter"
            and PseudoElementContentCounterFunction.arguments_are_comma_separated(value.arguments)
            and (value.arguments.count == 1 or value.arguments.count == 3)
        )
        if not syntax_is_valid:
            # Error. Either function name or function syntax is invalid.
            return None

        counter_name = PseudoElementContentCounterFunction.parse_counter_parameter(value.arguments[0])
        if counter_name is None:
            # Error. The counter name must be a non-reserved identifier.
            return None

        number_style = PseudoElementContentCounterFunction._default_number_style
        if value.arguments.count == 3:
            # Parameter indexes are shifted because of comma separators.
            counter_style = PseudoElementContentCounterFunction.parse_counter_parameter(value.arguments[2])
            if counter_style is None:
                # Error. The counter style must be a non-reserved identifier.
                return None
            number_style = PseudoElementContentCounterFunction.counter_style_to_number_style(counter_style)

        return PseudoElementContentCounter(counter_name, number_style)

    def to_string(self) -> str:
        return "counter(" + ('' if self.counter_name is None else str(self.counter_name)) + ")"

    def __str__(self) -> str:
        return self.to_string()