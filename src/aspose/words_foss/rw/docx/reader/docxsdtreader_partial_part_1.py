from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.nrx.nrxxmlutil import xml_to_color
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.document.warningstrings import RepeatingSectionXPathLastIndexerRemoved
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nrx.docxenum import docx_to_sdt_appearance
    from aspose.words_foss.model.nrx.docxenum import docx_to_sdt_lock_type
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.nodeutil import are_nodes_in_same_story
    from aspose.words_foss.model.nodes.nodeutil import get_node_index
    from aspose.words_foss.model.nodes.nodeutil import is_markup_node
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.markup.sdt.sdtbibliography import SdtBibliography
    from aspose.words_foss.model.markup.sdt.sdtbuildingblockgallery import SdtBuildingBlockGallery
    from aspose.words_foss.model.markup.sdt.sdtcheckbox import SdtCheckBox
    from aspose.words_foss.model.markup.sdt.sdtcitation import SdtCitation
    from aspose.words_foss.model.markup.sdt.sdtcombobox import SdtComboBox
    from aspose.words_foss.model.markup.sdt.sdtdocpartobj import SdtDocPartObj
    from aspose.words_foss.model.markup.sdt.sdtdropdownlist import SdtDropDownList
    from aspose.words_foss.model.markup.sdt.sdtentitypicker import SdtEntityPicker
    from aspose.words_foss.model.markup.sdt.sdtequation import SdtEquation
    from aspose.words_foss.model.markup.sdt.sdtgroup import SdtGroup
    from aspose.words_foss.model.markup.sdt.sdtlocktype import SdtLockType
    from aspose.words_foss.model.markup.sdt.sdtpicture import SdtPicture
    from aspose.words_foss.model.markup.sdt.sdtrepeatingsectionitem import SdtRepeatingSectionItem
    from aspose.words_foss.model.markup.sdt.sdttext import SdtText
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship import SdtWebExtensionRelationship
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    docx_to_sdt_appearance = _lazy_import(globals(), 'docx_to_sdt_appearance', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_sdt_appearance')
    docx_to_sdt_lock_type = _lazy_import(globals(), 'docx_to_sdt_lock_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_sdt_lock_type')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    are_nodes_in_same_story = _lazy_import(globals(), 'are_nodes_in_same_story', 'aspose.words_foss.model.nodes.nodeutil', 'are_nodes_in_same_story')
    get_node_index = _lazy_import(globals(), 'get_node_index', 'aspose.words_foss.model.nodes.nodeutil', 'get_node_index')
    is_markup_node = _lazy_import(globals(), 'is_markup_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_markup_node')
    SdtBibliography = _lazy_import(globals(), 'SdtBibliography', 'aspose.words_foss.model.markup.sdt.sdtbibliography', 'SdtBibliography')
    SdtBuildingBlockGallery = _lazy_import(globals(), 'SdtBuildingBlockGallery', 'aspose.words_foss.model.markup.sdt.sdtbuildingblockgallery', 'SdtBuildingBlockGallery')
    SdtCheckBox = _lazy_import(globals(), 'SdtCheckBox', 'aspose.words_foss.model.markup.sdt.sdtcheckbox', 'SdtCheckBox')
    SdtCitation = _lazy_import(globals(), 'SdtCitation', 'aspose.words_foss.model.markup.sdt.sdtcitation', 'SdtCitation')
    SdtComboBox = _lazy_import(globals(), 'SdtComboBox', 'aspose.words_foss.model.markup.sdt.sdtcombobox', 'SdtComboBox')
    SdtDocPartObj = _lazy_import(globals(), 'SdtDocPartObj', 'aspose.words_foss.model.markup.sdt.sdtdocpartobj', 'SdtDocPartObj')
    SdtDropDownList = _lazy_import(globals(), 'SdtDropDownList', 'aspose.words_foss.model.markup.sdt.sdtdropdownlist', 'SdtDropDownList')
    SdtEntityPicker = _lazy_import(globals(), 'SdtEntityPicker', 'aspose.words_foss.model.markup.sdt.sdtentitypicker', 'SdtEntityPicker')
    SdtEquation = _lazy_import(globals(), 'SdtEquation', 'aspose.words_foss.model.markup.sdt.sdtequation', 'SdtEquation')
    SdtGroup = _lazy_import(globals(), 'SdtGroup', 'aspose.words_foss.model.markup.sdt.sdtgroup', 'SdtGroup')
    SdtLockType = _lazy_import(globals(), 'SdtLockType', 'aspose.words_foss.model.markup.sdt.sdtlocktype', 'SdtLockType')
    SdtPicture = _lazy_import(globals(), 'SdtPicture', 'aspose.words_foss.model.markup.sdt.sdtpicture', 'SdtPicture')
    SdtRepeatingSectionItem = _lazy_import(globals(), 'SdtRepeatingSectionItem', 'aspose.words_foss.model.markup.sdt.sdtrepeatingsectionitem', 'SdtRepeatingSectionItem')
    SdtText = _lazy_import(globals(), 'SdtText', 'aspose.words_foss.model.markup.sdt.sdttext', 'SdtText')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SdtWebExtensionRelationship = _lazy_import(globals(), 'SdtWebExtensionRelationship', 'aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship', 'SdtWebExtensionRelationship')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocxSdtReader_partial_part_1:
    def read(self, reader: NrxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.docx.reader.docxsdtreader import DocxSdtReader

        sdt = StructuredDocumentTag(reader.document, self._DocxSdtReader__level)
        reader.markup_start(sdt)

        if reader.current_custom_xml_revision is not None:
            DocxSdtReader.set_revision(sdt, reader.current_custom_xml_revision)

        xml_reader = reader.xml_reader
        while xml_reader.read_child("sdt"):
            name = xml_reader.local_name
            if name == "sdtContent":
                self.read_sdt_content(reader)
                # WORDSNET-26378 When reading the nested empty SDT (<w:sdtContent/>), PossibleSdtEnd node may be very far from the SDT actual
                # possible end or even turn out to be the end of the SDT preceding the current one.
                if (xml_reader.is_empty_element
                        and not is_markup_node(reader.cur_container)
                        and (xml_reader.possible_sdt_end is None
                             or (are_nodes_in_same_story(reader.cur_container, xml_reader.possible_sdt_end)
                                 and get_node_index(reader.cur_container) > get_node_index(xml_reader.possible_sdt_end)))):
                    xml_reader.possible_sdt_end = reader.cur_container
            elif name == "sdtPr":
                DocxSdtReader_partial_part_1.read_sdt_pr(reader, sdt)
            elif name == "sdtEndPr":
                DocxSdtReader_partial_part_1.read_sdt_end_pr(reader, sdt, xml_reader)
            else:
                # RESILIENCY WORDSNET-21161 Any block level element can be child of sdt, so read them to model.
                if self._DocxSdtReader__level == MarkupLevel.Block:
                    from aspose.words_foss.rw.docx.reader import docxreaderfactory
                    docxreaderfactory.story_reader().read_child(reader)
                # WORDSNET-14295 A 'pict' element is direct child of an inline-level 'sdt' element.
                elif self._DocxSdtReader__level == MarkupLevel.Inline:
                    self._DocxSdtReader__inline_reader.read_child(reader)

        reader.markup_end(sdt, xml_reader.possible_sdt_end)

    @staticmethod
    def read_color(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag) -> None:
        reader.compliance_info.is_docx_extensions = True
        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "val":
                sdt.base_color = xml_to_color(xml_reader.value)
            elif name == "themeColor":
                sdt.theme_color = xml_reader.value
            elif name == "themeShade":
                sdt.theme_shade = xml_reader.value
            elif name == "themeTint":
                sdt.theme_tint = xml_reader.value

    @staticmethod
    def read_repeating_section(reader: NrxDocumentReaderBase, tag: StructuredDocumentTag) -> None:
        from aspose.words_foss.model.markup.sdt.sdtrepeatingsection import SdtRepeatingSection

        reader.compliance_info.is_docx_extensions = True
        xml_reader = reader.xml_reader
        repeating_section = SdtRepeatingSection()
        while xml_reader.read_child("repeatingSection"):
            name = xml_reader.local_name
            if name == "sectionTitle":
                repeating_section.section_title = xml_reader.read_val()
            elif name == "doNotAllowInsertDeleteSection":
                repeating_section.do_not_allow_insert_delete_section = xml_reader.read_bool_val()
            else:
                xml_reader.ignore_element()

        tag.control_properties = repeating_section

    @staticmethod
    def read_sdt_end_pr(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag, xmlReader: NrxXmlReader) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        while xmlReader.read_child("sdtEndPr"):
            name = xmlReader.local_name
            if name == "rPr":
                docxreaderfactory.run_pr_reader().read(reader, sdt.end_character_run_pr)
            else:
                xmlReader.ignore_element()

    @staticmethod
    def read_sdt_pr(reader: NrxDocumentReaderBase, sdt: StructuredDocumentTag) -> None:
        from aspose.words_foss.rw.docx.reader.docxsdtreader import DocxSdtReader
        from aspose.words_foss.rw.docx.reader import docxreaderfactory

        xml_reader = reader.xml_reader
        compliance_info = reader.compliance_info
        while xml_reader.read_child("sdtPr"):
            # Read Office2010 sdt checkbox.
            if (xml_reader.namespace_uri == DocxNamespaces.get_namespace(
                    DocxNamespace.W14Markup, compliance_info.compliance == OoxmlComplianceCore.IsoStrict)
                    and xml_reader.local_name == "checkbox"):
                checkbox = SdtCheckBox()
                compliance_info.is_docx_extensions = True
                sdt.control_properties = checkbox
                DocxSdtReader.read_checkbox(reader, checkbox)

            name = xml_reader.local_name
            if name == "alias":
                # WORDSNET-27233 Ignore empty 'alias' tag.
                title = xml_reader.read_val()
                if title is not None:
                    sdt.title = xml_reader.read_val()
            elif name == "bibliography":
                sdt.control_properties = SdtBibliography()
            elif name == "citation":
                sdt.control_properties = SdtCitation()
            elif name == "comboBox":
                combo = SdtComboBox()
                sdt.control_properties = combo
                combo.list_items.set_parent_sdt(sdt)
                DocxSdtReader.read_list_base(reader, combo)
            elif name == "dataBinding":
                DocxSdtReader.read_data_binding(reader, sdt, xml_reader.namespace_uri)
            elif name == "date":
                DocxSdtReader.read_date(reader, sdt)
            elif name == "docPartList":
                doc_part = SdtBuildingBlockGallery()
                sdt.control_properties = doc_part
                DocxSdtReader.read_doc_part(reader, doc_part)
            elif name == "docPartObj":
                doc_part = SdtDocPartObj()
                sdt.control_properties = doc_part
                DocxSdtReader.read_doc_part(reader, doc_part)
            elif name == "dropDownList":
                drop_down = SdtDropDownList()
                sdt.control_properties = drop_down
                drop_down.list_items.set_parent_sdt(sdt)
                DocxSdtReader.read_list_base(reader, drop_down)
            elif name == "equation":
                sdt.control_properties = SdtEquation()
            elif name == "group":
                sdt.control_properties = SdtGroup()
            elif name == "id":
                sdt.set_id(xml_reader.read_int_val())
            elif name == "label":
                # we should check that this label really points to some sdt with ID = label, but we don't do this at the moment.
                sdt.label = xml_reader.read_int_val()
            elif name == "lock":
                DocxSdtReader_partial_part_1.set_lock_properties(xml_reader, sdt)
            elif name == "picture":
                sdt.control_properties = SdtPicture()
            elif name == "placeholder":
                DocxSdtReader.read_placeholder(reader, sdt)
            elif name == "richText":
                DocxSdtReader.read_text(reader, sdt, True)
            elif name == "rPr":
                docxreaderfactory.run_pr_reader().read(reader, sdt.contents_run_pr)
            elif name == "showingPlcHdr":
                sdt.is_showing_placeholder_text = xml_reader.read_bool_val()
            elif name == "tabIndex":
                sdt.tab_index = xml_reader.read_int_val()
            elif name == "tag":
                # Resilience WORDSNET-8694: empty tags are disallowed by spec but should be ignored, not thrown upon.
                tag_value = xml_reader.read_val()
                if stringutil.has_chars(tag_value):
                    sdt.tag = tag_value
            elif name == "temporary":
                sdt.is_temporary = xml_reader.read_bool_val()
            elif name == "text":
                DocxSdtReader.read_text(reader, sdt, False)
            # Only available in Office2013: w15:repeatingSection
            elif name == "repeatingSection":
                DocxSdtReader_partial_part_1.read_repeating_section(reader, sdt)
            # Only available in Office2013: w15:repeatingSectionItem
            elif name == "repeatingSectionItem":
                compliance_info.is_docx_extensions = True
                sdt.control_properties = SdtRepeatingSectionItem()
            # Only available in Office2013: w15:color
            elif name == "color":
                DocxSdtReader_partial_part_1.read_color(reader, sdt)
            # Only available in Office2013: w15:appearance
            elif name == "appearance":
                compliance_info.is_docx_extensions = True
                # WORDSNET-25278 Do not update SDT content while read appearance.
                sdt.set_appearance_internal(docx_to_sdt_appearance(xml_reader.read_val()))
            # Only available in Office2013: w15:webExtensionCreated
            elif name == "webExtensionCreated":
                compliance_info.is_docx_extensions = True
                if xml_reader.read_bool_val():
                    sdt.web_extension_relationship = SdtWebExtensionRelationship.CreatedByWebExtension
            # Only available in Office2013: w15:webExtensionLinked
            elif name == "webExtensionLinked":
                compliance_info.is_docx_extensions = True
                if xml_reader.read_bool_val():
                    sdt.web_extension_relationship = SdtWebExtensionRelationship.LinkedToWebExtension
            # Available in Office 2010 and higher: w14:entityPicker
            elif name == "entityPicker":
                compliance_info.is_docx_extensions = True
                sdt.control_properties = SdtEntityPicker()
            else:
                xml_reader.ignore_element()

        # Resiliency 6902: MS Word 2010 defaults RichText type, so it can be omitted.
        if sdt.sdt_type == SdtType.None_:
            sdt.control_properties = SdtText(True)

        # WORDSNET-19609 XPath of RepeatingSection should not contain indexer in last node selector.
        if sdt.is_repeating_section and not sdt.xml_mapping.is_empty:
            x_path = DocxSdtReader.remove_last_indexer(sdt.xml_mapping.x_path)
            if x_path is not None:
                sdt.xml_mapping.set_x_path(x_path)
                sdt.document.warn(WarningType.DataLoss, WarningSource.Docx,
                                  RepeatingSectionXPathLastIndexerRemoved)

        # WORDSNET-24520 Ignore checksum for all SDT types exclude rich textbox.
        mapping = sdt.xml_mapping
        if ((sdt.sdt_type != SdtType.RichText)
                and not mapping.is_empty
                and stringutil.has_chars(mapping.store_item_checksum)):
            mapping.store_item_checksum = None

    @staticmethod
    def set_lock_properties(xmlReader: NrxXmlReader, sdt: StructuredDocumentTag) -> None:
        lock_type = docx_to_sdt_lock_type(xmlReader.read_val())
        sdt.lock_content_control = ((lock_type == SdtLockType.SdtLocked)
                                    or (lock_type == SdtLockType.SdtAndContentLocked))
        sdt.lock_contents = ((lock_type == SdtLockType.ContentLocked)
                             or (lock_type == SdtLockType.SdtAndContentLocked))