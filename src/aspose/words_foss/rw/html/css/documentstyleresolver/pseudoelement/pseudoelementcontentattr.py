from __future__ import annotations

from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentpart import PseudoElementContentPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
else:
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class PseudoElementContentAttr(PseudoElementContentPart):
    def __init__(self, attributeName: str) -> None:
        super().__init__()
        self.__attribute_name: str = attributeName

    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        visitor.visit_attr(self.__attribute_name)

    @staticmethod
    def parse(value: CssFunctionValue) -> PseudoElementContentAttr:
        if value.name != "attr" or value.arguments.count != 1:
            # Error. Either function name or function syntax is invalid.
            return None

        first_parameter = value.arguments[0]
        if first_parameter.value_type != CssValueType.Identifier:
            # Error. Attribute name must be an identifier.
            return None

        identifier: CssIdentifierValue = first_parameter
        attribute_name = identifier.value

        # ToLowerInvariant maps each char on its own, so the length stays the same;
        # Python's str.lower() may expand one char (U+0130) into two, so take the first.
        attribute_name = "".join(c.lower()[0] for c in attribute_name)

        return PseudoElementContentAttr(attribute_name)

    def to_string(self) -> str:
        return "attr(" + self.__attribute_name + ")"

    def __str__(self) -> str:
        return self.to_string()