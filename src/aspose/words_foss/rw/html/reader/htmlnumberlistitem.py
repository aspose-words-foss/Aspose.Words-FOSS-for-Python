from __future__ import annotations

from typing import overload

from dotnet.exceptions import FormatException, OverflowException
from aspose.words_foss.model.nrx.docxenum import docx_to_number_style
from aspose.words_foss.rw.html.reader.htmllistitembase import HtmlListItemBase
from aspose.words_foss.model.numbering.numberstyle import NumberStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.reader.htmllistlevelid import HtmlListLevelId
    from aspose.words_foss.rw.html.reader.htmlmarkertype import HtmlMarkerType
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellist import HtmlModelList
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType
    from aspose.words_foss.rw.htmlcommon.htmlutil import get_list_level_number_string
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.numbering.numberconverter import number_to_string
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    HtmlListLevelId = _lazy_import(globals(), 'HtmlListLevelId', 'aspose.words_foss.rw.html.reader.htmllistlevelid', 'HtmlListLevelId')
    HtmlMarkerType = _lazy_import(globals(), 'HtmlMarkerType', 'aspose.words_foss.rw.html.reader.htmlmarkertype', 'HtmlMarkerType')
    HtmlModelListLevelType = _lazy_import(globals(), 'HtmlModelListLevelType', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype', 'HtmlModelListLevelType')
    get_list_level_number_string = _lazy_import(globals(), 'get_list_level_number_string', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'get_list_level_number_string')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    number_to_string = _lazy_import(globals(), 'number_to_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_string')


class HtmlNumberListItem(HtmlListItemBase):
    __list_level_number_value_default: int = 1
    __list_level_number_style_default: NumberStyle = NumberStyle.Arabic

    def __init__(self, listLevelId: HtmlListLevelId, markerType: HtmlMarkerType, listLabelString: str, numberFormat: str, levelNumberToNumberStyleMap: IntToIntDictionary, levelNumberToNumberValueMap: IntToIntDictionary) -> None:
        super().__init__(listLevelId, markerType, listLabelString)
        self.set_list_level_type(HtmlModelListLevelType.Number)
        self.set_number_format(numberFormat)

        number_style_enumerator = levelNumberToNumberStyleMap.get_enumerator()
        while number_style_enumerator.move_next():
            number_style = NumberStyle(number_style_enumerator.current_value)
            self.set_number_style(number_style_enumerator.current_key, number_style)

        number_value_enumerator = levelNumberToNumberValueMap.get_enumerator()
        while number_value_enumerator.move_next():
            self.set_number_value(number_value_enumerator.current_key, number_value_enumerator.current_value)

    @overload
    @staticmethod
    def create(documentFormatter: DocumentFormatter, generatedContent: str, htmlListLevelNumber: int, /) -> HtmlNumberListItem: ...
    @overload
    @staticmethod
    def create(htmlListLevelNumber: int, listLevelNumberValue: int, listLevelNumberStyle: NumberStyle, /) -> HtmlNumberListItem: ...
    @overload
    @staticmethod
    def create(listNumberFormatValue: str, listNumberValuesValue: str, listNumberStylesValue: str, htmlListLevelNumber: int, /) -> HtmlNumberListItem: ...
    @staticmethod
    def create(documentFormatter: DocumentFormatter | int | str, generatedContent: str | int, htmlListLevelNumber: int | NumberStyle | str, htmlListLevelNumber_4: int = ..., /) -> HtmlNumberListItem:
        if htmlListLevelNumber_4 is not ...:
            list_number_format_value = documentFormatter
            list_number_values_value = generatedContent
            list_number_styles_value = htmlListLevelNumber
            html_list_level_number = htmlListLevelNumber_4

            list_level_id = HtmlListLevelId(html_list_level_number)
            number_format = HtmlNumberListItem.get_number_format(list_number_format_value)

            number_styles = HtmlNumberListItem.parse_values(list_number_styles_value)
            level_number_to_number_style_map = HtmlNumberListItem.get_level_number_to_number_style_map(
                number_styles,
                number_format,
                list_level_id.list_level_number)

            number_values = HtmlNumberListItem.parse_values(list_number_values_value)
            level_number_to_number_value_map = HtmlNumberListItem.get_level_number_to_number_value_map(
                number_values,
                number_format,
                level_number_to_number_style_map)

            list_label_string = HtmlNumberListItem.get_list_label_string(
                number_format,
                level_number_to_number_style_map,
                level_number_to_number_value_map)

            return HtmlNumberListItem(
                list_level_id,
                HtmlMarkerType.Aw,
                list_label_string,
                number_format,
                level_number_to_number_style_map,
                level_number_to_number_value_map)

        if isinstance(documentFormatter, int):
            html_list_level_number = documentFormatter
            list_level_number_value = generatedContent
            list_level_number_style = htmlListLevelNumber

            list_level_id = HtmlListLevelId(html_list_level_number)

            list_level_number_string = number_to_string(list_level_number_value, list_level_number_style, True)
            list_label_string = list_level_number_string + "."

            number_format = chr(list_level_id.list_level_number & 0xFFFF) + "."

            level_number_to_number_style_map = IntToIntDictionary()
            level_number_to_number_style_map.add(list_level_id.list_level_number, int(list_level_number_style))

            level_number_to_number_value_map = IntToIntDictionary()
            level_number_to_number_value_map.add(list_level_id.list_level_number, list_level_number_value)

            return HtmlNumberListItem(
                list_level_id,
                HtmlMarkerType.Html,
                list_label_string,
                number_format,
                level_number_to_number_style_map,
                level_number_to_number_value_map)

        list_levels_count = documentFormatter.get_list_level_count()
        documentFormatter.switch_to_part(HtmlElementPart.Element, False)
        documentFormatter.switch_to_part(HtmlElementPart.Before, False)
        documentFormatter.switch_to_part(HtmlElementPart.Before, False)

        if list_levels_count == 0:
            return None

        list_level_id = HtmlListLevelId(htmlListLevelNumber)

        next_list_level_number = list_level_id.list_level_number + 1
        skip_list_levels_count = max(0, list_levels_count - next_list_level_number)
        start_list_level_number = max(0, next_list_level_number - list_levels_count)

        list_label_info = documentFormatter.get_list_label_info(skip_list_levels_count, start_list_level_number)

        documentFormatter.switch_to_part(HtmlElementPart.Element, False)

        number_list_item = HtmlNumberListItem(
            list_level_id,
            HtmlMarkerType.PseudoElement,
            generatedContent,
            list_label_info.number_format,
            list_label_info.level_number_to_number_style_map,
            list_label_info.level_number_to_number_value_map)

        return number_list_item

    @staticmethod
    def get_level_number_to_number_style_map(numberStyles: list[str], numberFormat: str, currentListLevelNumber: int) -> IntToIntDictionary:
        level_number_to_number_style_map = IntToIntDictionary()

        number_index = 0

        for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
            # Number style for current list level should be always specified.
            level_number_char = chr(i & 0xFFFF)
            if (level_number_char in numberFormat) or (i == currentListLevelNumber):
                if number_index < len(numberStyles):
                    level_number_to_number_style_map.add(
                        i,
                        int(HtmlNumberListItem.get_number_style(numberStyles[number_index])))
                else:
                    level_number_to_number_style_map.add(
                        i,
                        int(HtmlNumberListItem.__list_level_number_style_default))

                number_index += 1

        return level_number_to_number_style_map

    @staticmethod
    def get_level_number_to_number_value_map(numberValues: list[str], numberFormat: str, levelNumberToNumberStyleMap: IntToIntDictionary) -> IntToIntDictionary:
        level_number_to_number_value_map = IntToIntDictionary()

        number_index = 0

        for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
            level_number_char = chr(i & 0xFFFF)
            if (level_number_char in numberFormat) and ListLabelUtil.has_counter(NumberStyle(levelNumberToNumberStyleMap[i])):
                if number_index < len(numberValues):
                    level_number_to_number_value_map.add(
                        i,
                        HtmlNumberListItem.get_number_value(numberValues[number_index]))
                else:
                    level_number_to_number_value_map.add(
                        i,
                        HtmlNumberListItem.__list_level_number_value_default)

                number_index += 1

        return level_number_to_number_value_map

    @staticmethod
    def get_list_label_string(numberFormat: str, levelNumberToNumberStyleMap: IntToIntDictionary, levelNumberToNumberValueMap: IntToIntDictionary) -> str:
        list_label_string_builder = StringBuilder(numberFormat)

        for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
            level_number_char = chr(i & 0xFFFF)
            if level_number_char in numberFormat:
                number_style = NumberStyle(levelNumberToNumberStyleMap[i])
                number_value = levelNumberToNumberValueMap[i]

                number_string = number_to_string(number_value, number_style, True)

                list_label_string_builder.replace(level_number_char, number_string)

        return list_label_string_builder.to_string()

    @staticmethod
    def get_number_format(numberFormatValue: str) -> str:
        builder = StringBuilder(numberFormatValue)
        for i in range(ListLevel.MinLevel, ListLevel.MaxLevels):
            builder.replace(get_list_level_number_string(i), chr(i & 0xFFFF))

        return builder.to_string()

    @staticmethod
    def get_number_style(numberStyleValue: str) -> NumberStyle:
        return docx_to_number_style(numberStyleValue)

    @staticmethod
    def get_number_value(numberValueValue: str) -> int:
        try:
            number_value = 0 if numberValueValue is None else NumberParsing.parse_int32(
                numberValueValue,
                NumberStyles.Integer,
                None)
        except FormatException:
            number_value = HtmlNumberListItem.__list_level_number_value_default
        except OverflowException:
            number_value = HtmlNumberListItem.__list_level_number_value_default

        return number_value

    @staticmethod
    def parse_values(values: str) -> list[str]:
        return [part for part in values.split(" ") if part != ""]

    def post_modify_list(self, modelList: HtmlModelList) -> None:
        model_list_level = modelList.get_list_level(self.list_level_id.list_level_number)
        self.remove_font_attributes_for_ordered_list(model_list_level.list_level.run_pr)