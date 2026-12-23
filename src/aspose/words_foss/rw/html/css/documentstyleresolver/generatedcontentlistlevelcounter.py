from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


def _utf16_units(text: str) -> list[int]:
    data = text.encode("utf-16-le", "surrogatepass")
    return [data[i] | (data[i + 1] << 8) for i in range(0, len(data), 2)]


class GeneratedContentListLevelCounter(IPseudoElementContentPartVisitor):
    def __init__(self, counters: CssCounters, element: IHtmlElementProvider) -> None:

        self.__counters: CssCounters = counters
        self.__element: IHtmlElementProvider = element
        self.__list_level_count: int = 0

    @staticmethod
    def get_list_level_count(content: PseudoElementContent, counters: CssCounters, element: IHtmlElementProvider) -> int:
        counter = GeneratedContentListLevelCounter(counters, element)
        content.accept(counter)
        return counter.__list_level_count

    def handle_text(self, text: str) -> None:
        list_level_count = 0

        units = _utf16_units(text)
        offset = 0
        while offset < len(units):
            number_offset = offset
            while offset < len(units) and stringutil.is_digit(units[offset]):
                offset += 1

            number_length = offset - number_offset
            if number_length > 0:
                list_level_count += 1

            while offset < len(units) and not stringutil.is_digit(units[offset]):
                offset += 1

        self.__list_level_count += list_level_count

    def visit_attr(self, attributeName: str) -> None:
        attribute_value = self.__element.get_attribute_value(attributeName, "")
        self.handle_text(attribute_value)

    def visit_counter(self, counterName: str, counterStyle: NumberStyle) -> None:
        self.__list_level_count += 1

    def visit_counters(self, counterName: str, separator: str, counterStyle: NumberStyle) -> None:
        number_values = self.__counters.get_all_values(counterName)
        self.__list_level_count += len(number_values)

    def visit_text(self, text: str) -> None:
        self.handle_text(text)