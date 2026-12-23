from __future__ import annotations

import re


from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import datetimeutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.globalization import DateTimeFormatting
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.properties.documentproperty import DocumentProperty
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.properties.propertytype import PropertyType
    from aspose.words_foss.model.fields.expressions.constants.stringconstant import StringConstant
else:
    datetimeutil = _lazy_import(globals(), 'datetimeutil', 'aspose.foundation.base', 'datetimeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    PropertyType = _lazy_import(globals(), 'PropertyType', 'aspose.words_foss.model.properties.propertytype', 'PropertyType')
    StringConstant = _lazy_import(globals(), 'StringConstant', 'aspose.words_foss.model.fields.expressions.constants.stringconstant', 'StringConstant')


class FieldDocProperty(Field):
    __date_time_format_format: str = "{0} {1}'{2}'mm"
    __default_time_separator: str = ":"
    __default_hour_format: str = "H"
    __hour_format_group_index: int = 2
    __hour_format_regex: re.Pattern[str] = re.compile(r"\A([^']*'[^']*')*?[^']*?((h|H)\3?)")
    # The C# pattern starts with \G, which Python's re does not have; the
    # replacement loop below anchors each match at the end of the previous one instead.
    __year_format_regex: re.Pattern[str] = re.compile(r"(([^']*'[^']*')*?[^']*?)y(y?)y*")
    __year_format_replace_pattern: str = "$1yy$3$3"
    __property_name_argument_index: int = 0

    def get_unformatted_date_time_result(self, property: DocumentProperty, isCustomProperty: bool) -> str:
        # WORDSNET-4290 Value of date/time document property is truncated to date during DocumentProperty.ToString call.
        # Also it is not converted to local time value. So we need to handle it separately.

        pre_process_culture = self.fetch_document().field_options.pre_process_culture

        # MS Word always stores date/time document property value in UTC (truncated to minutes)
        # and converts it to local time at this point.
        value = datetimeutil.to_local_time(property.to_date_time())

        # MS Word uses current locale short date pattern to represent date part of date/time
        # document property value in field result by default (when no picture switch is provided).
        # But it converts year format in its own fashion:
        # "yyyy" -> "yyyy", "yy" -> "yyyy", "y" -> "yy".
        date_format = formatterpal.get_short_date_pattern_for_culture(pre_process_culture)

        template = re.sub(r"\$(\d+)", r"\\g<\1>", self.__year_format_replace_pattern)
        year_regex = self.__year_format_regex
        parts = []
        pos = 0
        while True:
            year_match = year_regex.match(date_format, pos)
            if year_match is None:
                break
            parts.append(year_match.expand(template))
            pos = year_match.end()
        parts.append(date_format[pos:])
        date_format = "".join(parts)

        # MS Word truncates custom date/time document property value to date and displays only date part by default.
        if isCustomProperty:
            return DateTimeFormatting.format(value, date_format)

        # MS Word uses first occurrence of hour format in current locale long time pattern.
        # If it's not present then "H" is the default.
        time_format = formatterpal.get_long_time_pattern_for_culture(pre_process_culture)
        match = self.__hour_format_regex.search(time_format)
        hour_format = match.group(self.__hour_format_group_index) if match is not None else self.__default_hour_format

        # MS Word uses first occurrence of time separator in current locale long time pattern.
        # But if it's not present or its length is not equal to one then ":" is used instead.
        time_separator = formatterpal.get_time_separator_for_culture(pre_process_culture)
        default_separator_length = len(self.__default_time_separator.encode("utf-16-le", "surrogatepass")) // 2
        if time_separator is None or (len(time_separator.encode("utf-16-le", "surrogatepass")) // 2) != default_separator_length:
            time_separator = self.__default_time_separator

        # MS Word uses pattern "<ShortDate> <Hour><TimeSeparator>mm" relative to current locale to represent
        # built-in date/time document property value by default (when no picture switch is provided).
        date_time_format = self.__date_time_format_format.format(date_format, hour_format, time_separator)

        return DateTimeFormatting.format(value, date_time_format)

    def get_unformatted_result(self, property: DocumentProperty, isCustomProperty: bool) -> Constant:
        property_type = property.type_
        if property_type == PropertyType.DateTime:
            return StringConstant(self.get_unformatted_date_time_result(property, isCustomProperty))
        if property_type == PropertyType.Double:
            return DoubleConstant(property.to_double())
        return StringConstant(property.to_string())

    @property
    def property_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__property_name_argument_index)

    @property_name.setter
    def property_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__property_name_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        if not stringutil.has_chars(self.property_name):
            return FieldUpdateActionInsertErrorMessage(self, "Error! No property name supplied.")

        doc = self.fetch_document()

        # WORDSNET-10809 First try to find the property in custom, then in built in document properties.
        property_ = doc.custom_document_properties[self.property_name]
        is_custom_property = property_ is not None
        if not is_custom_property:
            property_ = doc.built_in_document_properties[self.property_name]

        if property_ is None:
            return FieldUpdateActionInsertErrorMessage(self, "Error! Unknown document property name.")

        return FieldUpdateActionApplyResult(self, self.get_unformatted_result(property_, is_custom_property))