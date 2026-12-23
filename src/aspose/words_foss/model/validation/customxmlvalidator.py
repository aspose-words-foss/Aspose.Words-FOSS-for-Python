from __future__ import annotations
import re
import uuid

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from dotnet.globalization import DateTimeFormatting
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class CustomXmlValidator:
    __guid_regex: re.Pattern[str] = re.compile(
        r"^[{|(]?[0-9A-F]{8}[-]?([0-9A-F]{4}[-]?){3}[0-9A-F]{12}[)|}]?$",
        re.IGNORECASE)

    def __init__(self, saveInfo: SaveInfo) -> None:
        self.__save_info: SaveInfo = saveInfo
        self.__id_mapping: StringToObjDictionary[str] = StringToObjDictionary()

    @property
    def compliance(self) -> OoxmlComplianceCore:
        save_options = self.__save_info.SaveOptions
        return OoxmlComplianceInfo.get_compliance(
            self.__save_info.Document.compliance_info,
            save_options if isinstance(save_options, OoxmlSaveOptions) else None)

    @staticmethod
    def get_xml_parts_with_non_guid_id(doc: Document) -> list[CustomXmlPart]:
        xml_parts: list[CustomXmlPart] = []
        for xml_part in doc.custom_xml_parts:
            if stringutil.has_chars(xml_part.id) and not CustomXmlValidator.is_valid_guid(xml_part.id):
                xml_parts.append(xml_part)
        return xml_parts

    @staticmethod
    def is_valid_guid(value: str) -> bool:
        return CustomXmlValidator.__guid_regex.search(value) is not None

    def validate_custom_xml_content(self, doc: Document) -> None:
        # WORDSNET-9970 Check, that specified XML is well formed (XML, which adheres to the XML standard).
        # Otherwise output document can not be opened by the Word.
        for i in range(doc.custom_xml_parts.count - 1, -1, -1):
            custom_xml_part = doc.custom_xml_parts[i]
            if not custom_xml_part.validate_custom_xml_data():
                # Remove invalid parts. See "TestJira9970Fopc" for details.
                doc.custom_xml_parts.remove_at(i)
                part_id = custom_xml_part.id
                self.warn(WarningType.DataLossCategory, WarningSource.Validator,
                          "Custom XML part with id={0} has invalid content and was removed.".format(
                              '' if part_id is None else str(part_id)))

    def visit_document_start(self, doc: Document) -> None:
        if isinstance(self.__save_info.SaveOptions, OoxmlSaveOptions):
            self.validate_custom_xml_content(doc)

        if not self.__save_info.is_docx_format:
            return

        self.__id_mapping.clear()
        xml_parts = CustomXmlValidator.get_xml_parts_with_non_guid_id(doc)

        for xml_part in xml_parts:
            if self.compliance != OoxmlComplianceCore.Ecma376:
                old_id = xml_part.id
                xml_part.id = "{" + str(uuid.uuid4()).upper() + "}"

                self.__id_mapping.add(old_id, xml_part.id)

                self.warn(WarningType.MinorFormattingLoss, WarningSource.Validator,
                          warningstrings.ChangedXmlPartId.format(old_id, xml_part.id))
            else:
                self.warn(WarningType.Hint, WarningSource.Validator,
                          warningstrings.NonGuidXmlPartId.format(xml_part.id))

    def visit_structured_document_tag_start(self, sdt: StructuredDocumentTag, xmlMappingContext: XmlMappingContext) -> None:
        if not self.__save_info.is_docx_format:
            return

        # Now reference to a custom XML part is stored directly in XmlMapping, but let's keep this check
        # for more care.
        mapping = sdt.xml_mapping
        if mapping.is_empty:
            return

        if mapping.custom_xml_part is None:
            if self.__id_mapping.contains_key(mapping.store_item_id):
                mapping.store_item_id = self.__id_mapping[mapping.store_item_id]
        else:
            # Note, for a moment only SDT of type Date may need to update its content.
            if sdt.need_to_update_content:
                mapping.set_value(DateTimeFormatting.format(sdt.full_date, sdt.date_display_format, None))
                # Reset cache to get correctly updated SDT on the validation stage.
                # See, "TestJira15651" for details.
                xmlMappingContext.remove(mapping.store_item_id)

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        if self.__save_info.Document.warning_callback is not None:
            self.__save_info.Document.warning_callback.warning(WarningInfo(type, source, description))