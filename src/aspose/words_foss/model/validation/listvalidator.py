from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ListValidator:
    def __init__(self, lists: ListCollection, saveInfo: SaveInfo, warningCallback: IWarningCallback) -> None:
        self.__lists: ListCollection = lists
        # Check this once and cache result for speed reason.
        self.__is_translation_required: bool = self.is_translation_required
        self.__save_info: SaveInfo = saveInfo
        self.__warning_callback: IWarningCallback = warningCallback

    def check_durable_ids(self) -> None:
        if self.is_user_defined_compliance and (self.ooxml_compliance == OoxmlComplianceCore.Ecma376):
            return  # DurableId is not preserved.

        durable_ids = HashSetGeneric()

        # New lists are added to the end of mLists, so a simple mList enumeration preserves DurableId for older lists.
        for list_ in self.__lists:
            durable_id = list_.durable_id
            if durable_id != 0:
                OoxmlComplianceInfo.mark_as_has_docx_extensions_of(
                    self.__save_info.Document, MsWordVersionCore.Word2016)

                if not durable_ids.contains(durable_id):
                    durable_ids.add(durable_id)
                else:
                    list_.durable_id = 0  # Remove duplicate.

    def is_custom_number_style_supported(self) -> bool:
        save_format = self.__save_info.save_format
        return not (
            (self.__save_info.is_ooxml_format and (self.ooxml_compliance == OoxmlComplianceCore.Ecma376))
            or (save_format == SaveFormat.Doc)
            or (save_format == SaveFormat.Dot)
            or (save_format == SaveFormat.WordML)
            or (save_format == SaveFormat.Rtf)
        )

    @property
    def is_list_defs_sorted(self) -> bool:
        if self.__lists.list_def_count == 0:
            return True

        prev = -2147483648  # int.MinValue
        list_defs = self.__lists.list_defs
        for list_def in list_defs:
            if list_def.list_def_id <= prev:
                return False

            prev = list_def.list_def_id

        return True

    @staticmethod
    def is_place_holder(numberFormat: str) -> bool:
        return len(numberFormat) > 0 and ord(numberFormat[0]) < 10

    @property
    def is_translation_required(self) -> bool:
        # Don't need translation of empty lists.
        if self.__lists.count == 0:
            return False

        # Translation key-values should be the same.
        enumerator = self.__lists.list_id_translation_table.get_enumerator()
        while enumerator.move_next():
            if enumerator.current_key != enumerator.current_value:
                return True

        # Translation is needed if lists are not 1-based array.
        first_list_id = self.__lists.list_id_translation_table[1]
        if IntToIntDictionary.is_null_substitute(first_list_id):
            raise InvalidOperationException()

        return first_list_id != 1

    @property
    def is_user_defined_compliance(self) -> bool:
        ooxml_save_options = self.__save_info.SaveOptions
        if not isinstance(ooxml_save_options, OoxmlSaveOptions):
            return False
        return bool(ooxml_save_options.user_set_compliance)

    @property
    def ooxml_compliance(self) -> OoxmlComplianceCore:
        save_options = self.__save_info.SaveOptions
        if not isinstance(save_options, OoxmlSaveOptions):
            save_options = None
        return OoxmlComplianceInfo.get_compliance(self.__save_info.Document.compliance_info, save_options)

    def translate_list_id(self, paraPr: ParaPr) -> None:
        # Do not translate if it's not a list item.
        if paraPr.list_id == 0:
            return

        paraPr.list_id = self.__lists.get_translated_list_id(paraPr.list_id)

    def validate_list_defs(self) -> None:
        list_defs = list(self.__lists.list_defs)

        for list_def in list_defs:
            for level in list_def.levels:
                if level.number_style == NumberStyle.Bullet and self.is_place_holder(level.number_format):
                    level.number_format = ""

                if (level.number_style == NumberStyle.Custom) and not self.is_custom_number_style_supported():
                    self.warn(
                        WarningType.MinorFormattingLoss,
                        warningstrings.NotSupportedNumberStyle.format(
                            level.number_style.name, self.__save_info.save_format.name))
                    level.number_style = NumberStyle.Arabic

            # WORDSNET-11410 MS Word removes reference to style from the list definition if
            # list definition of this style hasn't reference to the style.
            # Despite we do this verification in DocxDocumentReaderBase.EnsureStylePointsToExistingList(),
            # the document might be changed later (see for example TestJira7405). So, we do this here again.
            style = list_def.style
            if (style is not None) and (style.list is not None) and (style.list.list_def is not None):
                reference_style_of_style_list_def = style.list.list_def.style
                if reference_style_of_style_list_def is None:
                    list_def.list_style_istd = styleindex.NoList

    def validate_picture_bullets(self) -> None:
        i = 0
        while i < self.__lists.picture_bullet_count:
            shape = self.__lists.get_picture_bullet(i)
            shape.fix_zero_size(False)
            i += 1

    def visit_document_end(self) -> None:
        if self.__is_translation_required:
            # Update lists with 1-based ListId.
            self.__lists.remove_translation()

        # Remove duplicated list definitions.
        list_def_by_id = IntToObjDictionary()
        index = 0
        while index < len(self.__lists.list_defs):
            list_def = self.__lists.list_defs[index]

            if list_def_by_id[list_def.list_def_id] is not None:
                self.warn(WarningType.MinorFormattingLoss, warningstrings.ListValidatorNonUniqueDefinition)
                self.__lists.list_defs.pop(index)
            else:
                list_def_by_id.add(list_def.list_def_id, list_def)
                index += 1

        self.validate_list_defs()

        # Sort list definitions.
        if not self.is_list_defs_sorted:
            self.__lists.list_defs.sort(key=lambda d: d.list_def_id)

        self.validate_picture_bullets()

        self.check_durable_ids()

    def visit_document_start(self) -> None:
        # WORDSNET-27209 List ID translation in document styles must be performed at document start because
        # TableFormattingExpander may expand list ID attributes from styles to paragraph properties at visiting
        # a table end.
        if self.__is_translation_required:
            styles = self.__lists.document.styles
            for style in styles:
                self.translate_list_id(style.para_pr)

    def visit_paragraph_start(self, paragraph: Paragraph) -> None:

        if self.__is_translation_required:
            self.translate_list_id(paragraph.para_pr)

            if paragraph.para_pr.has_format_revision:
                self.translate_list_id(paragraph.para_pr.format_revision.rev_pr)

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(warningType, WarningSource.Validator, description))