from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.numbering.numberconverter import number_to_string
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    number_to_string = _lazy_import(globals(), 'number_to_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_string')


class GeneratedContentTextBuilder(IPseudoElementContentPartVisitor):
    def __init__(self, counters: CssCounters, element: IHtmlElementProvider) -> None:

        self.__element: IHtmlElementProvider = element
        self.__counters: CssCounters = counters
        self.__text: StringBuilder = StringBuilder()

    @staticmethod
    def get_text(content: PseudoElementContent, counters: CssCounters, element: IHtmlElementProvider) -> str:
        builder = GeneratedContentTextBuilder(counters, element)
        content.accept(builder)
        return builder.__text.to_string()

    def visit_attr(self, attributeName: str) -> None:
        attributeValue: str = self.__element.get_attribute_value(attributeName, "")
        self.__text.append(attributeValue)

    def visit_counter(self, counterName: str, counterStyle: NumberStyle) -> None:
        numberValue: int = self.__counters.get_value(counterName)

        valueString: str = number_to_string(numberValue, counterStyle, True)
        self.__text.append(valueString)

    def visit_counters(self, counterName: str, separator: str, counterStyle: NumberStyle) -> None:
        numberValues: list[int] = self.__counters.get_all_values(counterName)

        for i in range(len(numberValues)):
            valueString: str = number_to_string(numberValues[i], counterStyle, True)
            self.__text.append(valueString)

            if i != len(numberValues) - 1:
                self.__text.append(separator)

    def visit_text(self, text: str) -> None:
        self.__text.append(text)