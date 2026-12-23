from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfo import GeneratedContentListLabelInfo
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.numbering.numberconverter import number_to_string
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    GeneratedContentListLabelInfo = _lazy_import(globals(), 'GeneratedContentListLabelInfo', 'aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfo', 'GeneratedContentListLabelInfo')
    number_to_string = _lazy_import(globals(), 'number_to_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_string')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


class GeneratedContentListLabelInfoCreator(IPseudoElementContentPartVisitor):
    def __init__(self, counters: CssCounters, element: IHtmlElementProvider, skipListLevelCount: int, startListLevelNumber: int) -> None:
        self.__counters: CssCounters = counters
        self.__element: IHtmlElementProvider = element

        self.__skip_list_level_count: int = skipListLevelCount
        self.__current_list_level_number: int = startListLevelNumber

        self.__number_format_builder: StringBuilder = StringBuilder()
        self.__level_number_to_number_value_map: IntToIntDictionary = IntToIntDictionary()
        self.__level_number_to_number_style_map: IntToIntDictionary = IntToIntDictionary()

    @staticmethod
    def get_list_label_info(content: PseudoElementContent, counters: CssCounters, element: IHtmlElementProvider, skipListLevelCount: int, currentListLevelNumber: int) -> GeneratedContentListLabelInfo:
        creator = GeneratedContentListLabelInfoCreator(counters, element, skipListLevelCount, currentListLevelNumber)

        content.accept(creator)

        return GeneratedContentListLabelInfo(
            creator.__number_format_builder.to_string(),
            creator.__level_number_to_number_value_map,
            creator.__level_number_to_number_style_map,
        )

    def handle_as_list_level_number(self, numberValue: int, counterStyle: NumberStyle) -> None:
        self.__number_format_builder.append(chr(self.__current_list_level_number & 0xFFFF))

        self.__level_number_to_number_value_map.add(self.__current_list_level_number, numberValue)
        self.__level_number_to_number_style_map.add(self.__current_list_level_number, int(counterStyle))

        self.__current_list_level_number += 1

    def handle_as_text(self, numberValue: int, counterStyle: NumberStyle) -> None:
        value_string = number_to_string(numberValue, counterStyle, True)

        self.__number_format_builder.append(value_string)

        self.__skip_list_level_count -= 1

    def handle_text(self, text: str) -> None:
        offset = 0
        while offset < len(text):
            number_offset = offset
            while offset < len(text) and ord(text[offset]) <= 0xFFFF and stringutil.is_digit(ord(text[offset])):
                offset += 1

            number_length = offset - number_offset
            if number_length > 0:
                # String is guaranteed to have only digits.
                number_value_string = text[number_offset:offset]
                number_value = NumberParsing.parse_int32(number_value_string, NumberStyles.Integer, None)

                if self.__skip_list_level_count > 0:
                    self.handle_as_text(number_value, NumberStyle.Arabic)
                else:
                    self.handle_as_list_level_number(number_value, NumberStyle.Arabic)

            while offset < len(text) and not (ord(text[offset]) <= 0xFFFF and stringutil.is_digit(ord(text[offset]))):
                self.__number_format_builder.append(text[offset])
                offset += 1

    def visit_attr(self, attributeName: str) -> None:
        attribute_value = self.__element.get_attribute_value(attributeName, "")
        self.handle_text(attribute_value)

    def visit_counter(self, counterName: str, counterStyle: NumberStyle) -> None:
        number_value = self.__counters.get_value(counterName)

        if self.__skip_list_level_count > 0:
            self.handle_as_text(number_value, counterStyle)
        else:
            self.handle_as_list_level_number(number_value, counterStyle)

    def visit_counters(self, counterName: str, separator: str, counterStyle: NumberStyle) -> None:
        number_values = self.__counters.get_all_values(counterName)

        skip_list_level_count = min(self.__skip_list_level_count, len(number_values))

        for i in range(skip_list_level_count):
            self.handle_as_text(number_values[i], counterStyle)

            if i != len(number_values) - 1:
                self.__number_format_builder.append(separator)

        for i in range(skip_list_level_count, len(number_values)):
            self.handle_as_list_level_number(number_values[i], counterStyle)

            if i != len(number_values) - 1:
                self.__number_format_builder.append(separator)

    def visit_text(self, text: str) -> None:
        self.handle_text(text)