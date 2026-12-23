from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels import ExternalActionUpdateListLabels
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions import NodeTextCollectorOptions
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.fields.fields.linksandreferences.stylefinder import StyleFinder
    from aspose.words_foss.model.fields.fields.linksandreferences.stylesearchresult import StyleSearchResult
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ExternalActionUpdateListLabels = _lazy_import(globals(), 'ExternalActionUpdateListLabels', 'aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels', 'ExternalActionUpdateListLabels')
    FieldRefUtil = _lazy_import(globals(), 'FieldRefUtil', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil', 'FieldRefUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    NodeTextCollectorOptions = _lazy_import(globals(), 'NodeTextCollectorOptions', 'aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions', 'NodeTextCollectorOptions')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')
    StyleFinder = _lazy_import(globals(), 'StyleFinder', 'aspose.words_foss.model.fields.fields.linksandreferences.stylefinder', 'StyleFinder')


def _utf16_length(text: str) -> int:
    # C# Length counts UTF-16 code units.
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


def _utf16_prefix(text: str, units: int) -> str:
    # C# Substring(0, units) counts UTF-16 code units.
    return text.encode("utf-16-le", "surrogatepass")[: 2 * units].decode("utf-16-le", "surrogatepass")


class FieldStyleRef(Field, IFieldCodeTokenInfoProvider):
    __style_name_argument_index: int = 0
    __search_from_bottom_switch: str = "\\l"
    __insert_paragraph_number_switch: str = "\\n"
    __insert_trimmed_paragraph_number_switch_undocumented: str = "\\s"
    __insert_relative_position_switch: str = "\\p"
    __insert_paragraph_number_in_relative_context_switch: str = "\\r"
    __suppress_non_delimiters_switch: str = "\\t"
    __insert_paragraph_number_in_full_context_switch: str = "\\w"
    NoTextOfStyleErrorMessage: str = "Error! No text of specified style in document."
    __no_style_name_given_error_message: str = "Error! No style name given."

    def extract_text_from_search_result(self, searchResult: StyleSearchResult) -> str:
        max_text_length = 256  # Word's limitation.

        if searchResult.has_index_range:
            start_index = min(searchResult.start_index, searchResult.end_index)
            end_index = max(searchResult.start_index, searchResult.end_index)

            child_nodes = StyleFinder.get_paragraph_inlines(searchResult.paragraph)
            start = child_nodes[start_index]
            end = child_nodes[end_index]

            collector_options = NodeTextCollectorOptions()
            collector_options.is_field_result_mode = True
            collector_options.allow_hidden_text = False

            result = NodeTextCollector.get_text(start, True, end, True, collector_options)
            result = result.strip()
            result = result.replace(controlchar.NonBreakingSpaceChar, controlchar.SpaceChar)

            if _utf16_length(result) > max_text_length:
                result = _utf16_prefix(result, max_text_length)
        else:
            result = ""

        if _utf16_length(result) < max_text_length and searchResult.is_paragraph_break_included:
            # MS Word inserts a run with the carriage return character instead of a new paragraph here.
            result += controlchar.ParagraphBreak

        return result

    def get_paragraph_number_or_relative_position(self, searchResult: StyleSearchResult) -> str:
        if self.insert_paragraph_number:
            return FieldRefUtil.get_paragraph_number(
                self,
                None,
                searchResult.paragraph,
                self.suppress_non_delimiters,
                self.insert_relative_position)

        if self.insert_trimmed_paragraph_number_undocumented:
            # WORDSNET-11300 MS Word handles the s switch similar to the n switch, but not equally.
            return FieldRefUtil.get_trimmed_paragraph_number(
                self,
                searchResult.paragraph,
                self.insert_relative_position)

        if self.insert_paragraph_number_in_relative_context:
            return FieldRefUtil.get_paragraph_number_in_relative_context(
                self,
                None,
                searchResult.paragraph,
                self.start.parent_paragraph,
                self.suppress_non_delimiters,
                None,
                self.insert_relative_position)

        if self.insert_paragraph_number_in_full_context:
            return FieldRefUtil.get_paragraph_number_in_full_context(
                self,
                None,
                searchResult.paragraph,
                self.suppress_non_delimiters,
                None,
                self.insert_relative_position)

        if self.insert_relative_position:
            result = FieldRefUtil.get_relative_position(self, not searchResult.is_forward_direction)
            if result:
                return result

        return None

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__search_from_bottom_switch,
            self.__insert_paragraph_number_switch,
            self.__insert_trimmed_paragraph_number_switch_undocumented,
            self.__insert_relative_position_switch,
            self.__insert_paragraph_number_in_relative_context_switch,
            self.__suppress_non_delimiters_switch,
            self.__insert_paragraph_number_in_full_context_switch,
        ):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    def get_update_stage(self) -> FieldUpdateStage:
        return FieldUpdateStage.DeferredUpdateRef

    @property
    def insert_paragraph_number(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_switch)

    @insert_paragraph_number.setter
    def insert_paragraph_number(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_switch, value)

    @property
    def insert_paragraph_number_in_full_context(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_in_full_context_switch)

    @insert_paragraph_number_in_full_context.setter
    def insert_paragraph_number_in_full_context(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_in_full_context_switch, value)

    @property
    def insert_paragraph_number_in_relative_context(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_paragraph_number_in_relative_context_switch)

    @insert_paragraph_number_in_relative_context.setter
    def insert_paragraph_number_in_relative_context(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_paragraph_number_in_relative_context_switch, value)

    @property
    def insert_relative_position(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_relative_position_switch)

    @insert_relative_position.setter
    def insert_relative_position(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__insert_relative_position_switch, value)

    @property
    def insert_trimmed_paragraph_number_undocumented(self) -> bool:
        return self.field_code_cache.has_switch(self.__insert_trimmed_paragraph_number_switch_undocumented)

    @property
    def search_from_bottom(self) -> bool:
        return self.field_code_cache.has_switch(self.__search_from_bottom_switch)

    @search_from_bottom.setter
    def search_from_bottom(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__search_from_bottom_switch, value)

    @property
    def style_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__style_name_argument_index)

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__style_name_argument_index, value)

    @property
    def suppress_non_delimiters(self) -> bool:
        return self.field_code_cache.has_switch(self.__suppress_non_delimiters_switch)

    @suppress_non_delimiters.setter
    def suppress_non_delimiters(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__suppress_non_delimiters_switch, value)

    def update_core(self) -> FieldUpdateAction:
        style_name = self.style_name
        if not stringutil.has_chars(style_name):
            return FieldUpdateActionInsertErrorMessage(self, self.__no_style_name_given_error_message)

        # List labels should be up-to-date before the final update of the field.
        self.updater.request_external_action(
            ExternalActionUpdateListLabels(self.fetch_document()),
            FieldUpdateStage.DeferredUpdateRef)

        search_result = StyleFinder.find_style(self, style_name)
        if search_result is None:
            return FieldUpdateActionInsertErrorMessage(self, self.NoTextOfStyleErrorMessage)

        result = self.get_paragraph_number_or_relative_position(search_result)
        if result is not None:
            return FieldUpdateActionApplyResult(self, result)

        return FieldUpdateActionApplyResult(
            self,
            self.extract_text_from_search_result(search_result),
            ParagraphBreakCharReplacement.ParagraphBreakChar)