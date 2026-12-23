from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.docx.reader.docxsdtreader_partial_part_1 import DocxSdtReader_partial_part_1
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.markup.sdt.sdtcheckbox import SdtCheckBox
    from aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo import SdtCheckBoxStateInfo
    from aspose.words_foss.model.markup.sdt.sdtdate import SdtDate
    from aspose.words_foss.model.markup.sdt.sdtdocpart import SdtDocPart
    from aspose.words_foss.model.markup.sdt.sdtdropdownlistbase import SdtDropDownListBase
    from aspose.words_foss.model.markup.sdt.sdtlistitem import SdtListItem
    from aspose.words_foss.model.markup.sdt.sdtlistitemcollection import SdtListItemCollection
    from aspose.words_foss.model.markup.sdt.sdttext import SdtText
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    SdtCheckBoxStateInfo = _lazy_import(globals(), 'SdtCheckBoxStateInfo', 'aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo', 'SdtCheckBoxStateInfo')
    SdtDate = _lazy_import(globals(), 'SdtDate', 'aspose.words_foss.model.markup.sdt.sdtdate', 'SdtDate')
    SdtListItem = _lazy_import(globals(), 'SdtListItem', 'aspose.words_foss.model.markup.sdt.sdtlistitem', 'SdtListItem')
    SdtText = _lazy_import(globals(), 'SdtText', 'aspose.words_foss.model.markup.sdt.sdttext', 'SdtText')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader


class DocxSdtReader(DocxSdtReader_partial_part_1):
    @overload
    def __init__(self, inlineReader: "DocxInlineReader", level: MarkupLevel, /) -> None: ...
    @overload
    def __init__(self, inlineReader: "DocxInlineReader", level: MarkupLevel, objPr: TablePr, /) -> None: ...
    def __init__(self, inlineReader: "DocxInlineReader", level: MarkupLevel, objPr: TablePr = ..., /) -> None:
        self.__inline_reader: "DocxInlineReader" = inlineReader
        self.__level: MarkupLevel = level
        self.__obj_pr: TablePr = None if objPr is ... else objPr

    @staticmethod
    def parse_char_code(charCode: str, defaultCharCode: int) -> int:
        result = formatterpal.try_parse_hex(charCode)
        return result if result != -2147483648 else defaultCharCode

    @staticmethod
    def read_checkbox(reader: NrxDocumentReaderBase, checkbox: SdtCheckBox) -> None:
        xml_reader = reader.xml_reader
        while xml_reader.read_child("checkbox"):
            local_name = xml_reader.local_name
            if local_name == "checked":
                checkbox.checked = xml_reader.read_int_val() != 0
            elif local_name in ("checkedState", "uncheckedState"):
                # WORDSNET-24098 Use default attribute values while reading a checkbox properties.
                font_name = xml_reader.read_attribute("font", "MS Gothic")
                char_code = xml_reader.read_val()
                if xml_reader.local_name == "checkedState":
                    # Set read properties as checked state info.
                    checkbox.checked_state_info = SdtCheckBoxStateInfo(
                        font_name,
                        DocxSdtReader.parse_char_code(
                            char_code,
                            SdtCheckBoxStateInfo.DefaultCheckedStateInfo.character_code))
                else:
                    # Set read properties as unchecked state info.
                    checkbox.unchecked_state_info = SdtCheckBoxStateInfo(
                        font_name,
                        DocxSdtReader.parse_char_code(
                            char_code,
                            SdtCheckBoxStateInfo.DefaultUncheckedStateInfo.character_code))
            else:
                xml_reader.ignore_element()

    @staticmethod
    def read_data_binding(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag, namespaceURI: str) -> None:
        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        prefix_mappings = ""
        store_item_id = ""
        x_path = ""
        store_item_checksum = ""
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "prefixMappings":
                prefix_mappings = xml_reader.value
            elif local_name == "storeItemID":
                store_item_id = xml_reader.value
            elif local_name == "xpath":
                x_path = xml_reader.value
            elif local_name == "storeItemChecksum":
                store_item_checksum = xml_reader.value
            else:
                # Do nothing
                pass

        # w15:dataBinding conforms to [MS-DOCX]: Word Extensions to the Office Open XML (.docx) File
        if namespaceURI == DocxNamespaces.get_namespace(
                DocxNamespace.W15Markup,
                compliance_info.compliance == OoxmlComplianceCore.IsoStrict):
            compliance_info.is_docx_extensions = True

        if stringutil.has_chars(x_path):  # required attribute, if it is empty, then dataBinding is invalid.
            sdt.xml_mapping.set_mapping(
                store_item_id,
                x_path,
                prefix_mappings if stringutil.has_chars(prefix_mappings) else "")

        if stringutil.has_chars(store_item_checksum):
            sdt.xml_mapping.store_item_checksum = store_item_checksum

    @staticmethod
    def read_date(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag) -> None:
        xml_reader = reader.xml_reader

        date = SdtDate()
        sdt.control_properties = date

        # read attributes
        while xml_reader.move_to_next_attribute():
            if xml_reader.local_name == "fullDate":
                date.full_date = formatterpal.xml_to_date_time(xml_reader.value)

        xml_reader.move_to_element()
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            local_name = xml_reader.local_name
            if local_name == "calendar":
                date.calendar_type = docxenum.docx_to_caledar_type(xml_reader.read_val())
            elif local_name == "dateFormat":
                date.date_format = xml_reader.read_val()
            elif local_name == "lid":
                lid = xml_reader.read_val()
                if stringutil.has_chars(lid):
                    date.lid = localeconverter.docx_tag_to_locale(lid)
            elif local_name == "storeMappedDataAs":
                date.store_mapped_data_as = docxenum.docx_to_sdt_date_storage_format(xml_reader.read_val())
            else:
                xml_reader.ignore_element()
        date.need_to_update_content = False

    @staticmethod
    def read_doc_part(reader: NrxDocumentReaderBase, docPart: SdtDocPart) -> None:
        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            local_name = xml_reader.local_name
            if local_name == "docPartCategory":
                docPart.building_block_category = xml_reader.read_val()
            elif local_name == "docPartGallery":
                docPart.building_block_type = xml_reader.read_val()
            elif local_name == "docPartUnique":
                docPart.is_unique = xml_reader.read_bool_val()
            else:
                xml_reader.ignore_element()

    @staticmethod
    def read_list_base(reader: NrxDocumentReaderBase, listContainer: SdtDropDownListBase) -> None:
        xml_reader = reader.xml_reader

        # read attributes
        last_value = ""
        while xml_reader.move_to_next_attribute():
            if xml_reader.local_name == "lastValue":
                last_value = xml_reader.value

        xml_reader.move_to_element()
        tag_name = xml_reader.local_name
        while xml_reader.read_child(tag_name):
            if xml_reader.local_name == "listItem":
                DocxSdtReader.read_list_item(reader, listContainer)
            else:
                xml_reader.ignore_element()

        listContainer.list_items.last_item_value = last_value
        if stringutil.has_chars(last_value):
            DocxSdtReader.set_last_value(last_value, listContainer.list_items)

    @staticmethod
    def read_list_item(reader: NrxDocumentReaderBase, listContainer: SdtDropDownListBase) -> None:
        xml_reader = reader.xml_reader

        display_text = ""
        value = ""
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "displayText":
                display_text = xml_reader.value
            elif local_name == "value":
                value = xml_reader.value
            else:
                # Do nothing
                pass

        # WORDSNET-24793 Allow empty value list item during roundtrip.
        if stringutil.has_chars(value):
            list_item = SdtListItem(display_text, value)
        else:
            list_item = SdtListItem()
            list_item.display_text = display_text

        listContainer.list_items.add(list_item)

    @staticmethod
    def read_placeholder(reader: NrxDocumentReaderBase, tag: StructuredDocumentTag) -> None:
        xml_reader = reader.xml_reader
        while xml_reader.read_child("placeholder"):
            if xml_reader.local_name == "docPart":
                tag.set_placeholder_name_core(xml_reader.read_val())
            else:
                xml_reader.ignore_element()

    def read_sdt_content(self, reader: NrxDocumentReaderBase) -> None:
        level = self.__level
        if level == MarkupLevel.Inline:
            self.__inline_reader.read_children(reader)
        elif level == MarkupLevel.Block:
            from aspose.words_foss.rw.docx.reader import docxreaderfactory
            docxreaderfactory.story_reader().read_children(reader)
        elif level == MarkupLevel.Row:
            from aspose.words_foss.rw.docx.reader import docxtablereader
            docxtablereader.read_children(reader, self.__obj_pr)
        elif level == MarkupLevel.Cell:
            from aspose.words_foss.rw.docx.reader import docxrowreader
            docxrowreader.read_children(reader, self.__obj_pr)
        else:
            raise InvalidOperationException("Please report exception.")

    @staticmethod
    def read_text(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag, isRichText: bool) -> None:
        text = SdtText(isRichText)
        sdt.control_properties = text
        xml_reader = reader.xml_reader

        # read attributes
        while xml_reader.move_to_next_attribute():
            if xml_reader.local_name == "multiLine":
                text.is_multiline = xml_reader.value_as_bool

    @staticmethod
    def remove_last_indexer(xPath: str) -> str:
        # Find start of last node selector.
        start = xPath.rfind("/")

        # Find indexer opening character.
        start = xPath.find("[", start + 1)
        if start == -1:
            return None

        # Find indexer closing character.
        end = xPath.find("]", start + 1)
        if end == -1:
            return None

        # Remove indexer.
        return xPath[:start] + xPath[end + 1:]

    @staticmethod
    def set_last_value(lastValue: str, listItems: SdtListItemCollection) -> None:
        index = listItems.index_of_item_value(lastValue)
        if index >= 0:
            listItems.set_selected_value_internal(listItems[index])

    @staticmethod
    def set_revision(sdt: StructuredDocumentTag, revision: RevisionBase) -> None:
        edit_revision = revision if isinstance(revision, EditRevision) else None
        if edit_revision is not None:
            if edit_revision.type_ == EditRevisionType.Deletion:
                sdt.delete_revision = edit_revision.clone()
            else:
                sdt.insert_revision = edit_revision.clone()
        else:
            move_revision = revision if isinstance(revision, MoveRevision) else None
            if move_revision is not None:
                move_type = move_revision.type_
                if move_type == MoveRevisionType.MoveFrom:
                    sdt.move_from_revision = move_revision.clone()
                elif move_type == MoveRevisionType.MoveTo:
                    sdt.move_to_revision = move_revision.clone()
                elif move_type == MoveRevisionType.None_:
                    # Skip.
                    pass
                else:
                    pass
