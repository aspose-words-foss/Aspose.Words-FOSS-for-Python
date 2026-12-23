from __future__ import annotations
from typing import overload

from aspose.words_foss.model.markup.smarttag import SmartTag
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.markup.customxmlpropertycollection import CustomXmlPropertyCollection
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship import SdtWebExtensionRelationship
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CustomXmlPropertyCollection = _lazy_import(globals(), 'CustomXmlPropertyCollection', 'aspose.words_foss.model.markup.customxmlpropertycollection', 'CustomXmlPropertyCollection')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SdtWebExtensionRelationship = _lazy_import(globals(), 'SdtWebExtensionRelationship', 'aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship', 'SdtWebExtensionRelationship')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocumentValidator_partial_part_2:
    def add_smart_tag_type(self, smartTag: SmartTag) -> None:
        key = (smartTag.uri or "") + (smartTag.element or "")
        self._DocumentValidator__save_info.SmartTagTypes[key] = smartTag

    @overload
    def add_xml_namespace(self, uri: str, isAttachedSchema: bool, isSmartTag: bool, /) -> None: ...
    @overload
    def add_xml_namespace(self, properties: CustomXmlPropertyCollection, isAttachedSchema: bool, isSmartTag: bool, /) -> None: ...
    def add_xml_namespace(self, uri: str | CustomXmlPropertyCollection, isAttachedSchema: bool, isSmartTag: bool, /) -> None:
        if isinstance(uri, CustomXmlPropertyCollection):
            for prop in uri:
                self.add_xml_namespace(prop.uri, isAttachedSchema, isSmartTag)
            return

        if not stringutil.has_chars(uri):
            return

        save_info = self._DocumentValidator__save_info
        if uri not in save_info.XmlNamespaces:
            # It is enough to just use the count as an id for the entry.
            # But the ID=0 is reserved by MS Word, it seems to indicate "the parent element's" namespace.
            namespace_id = len(save_info.XmlNamespaces) + 1
            save_info.XmlNamespaces[uri] = namespace_id
            save_info.IsSmartTagOriginated[namespace_id] = isSmartTag

        if isAttachedSchema:
            save_info.AttachedSchemas[uri] = uri

    def force_showing_placeholder_if_needed(self) -> None:
        sdt_stack = self._DocumentValidator__sdt_stack
        if len(sdt_stack) > 0:
            self._DocumentValidator__save_info.ForceShowingPlaceholder.add(sdt_stack[-1])

    def is_open_sdt_range(self, rangeId: int) -> bool:
        for start in self._DocumentValidator__sdt_range_stack:
            if start.id == rangeId:
                return True
        return False

    @property
    def is_user_defined_compliance(self) -> bool:
        ooxml_save_options = self._DocumentValidator__save_info.SaveOptions
        return isinstance(ooxml_save_options, OoxmlSaveOptions) and ooxml_save_options.user_set_compliance

    def validate_structured_document_tag_range_end(self, sdtRangeEnd: StructuredDocumentTagRangeEnd) -> None:
        if not self.is_open_sdt_range(sdtRangeEnd.id):
            # Wrong SDT range nesting: remove the range end.
            sdtRangeEnd.remove()
            return

        range_stack = self._DocumentValidator__sdt_range_stack
        while True:
            start = range_stack.pop()
            if start.id == sdtRangeEnd.id:
                if self._DocumentValidator__sdt_ids.contains(sdtRangeEnd.id):
                    start.set_id(UniqueIdManager.generate_integer())
                    sdtRangeEnd.set_id_internal(start.id)

                self._DocumentValidator__sdt_ids.add(start.id)
                break

            # Wrong SDT range nesting: remove the range start.
            start.remove()
            if len(range_stack) <= 0:
                break

    def validate_structured_document_tag_start(self, sdt: StructuredDocumentTag) -> None:
        # Custom XML validator should be called before any other code in this method.
        self._DocumentValidator__custom_xml_validator.visit_structured_document_tag_start(
            sdt, self._DocumentValidator__xml_mapping_context)

        self.force_showing_placeholder_if_needed()
        self._DocumentValidator__sdt_stack.append(sdt)

        save_info = self._DocumentValidator__save_info

        # When saving to OOXML format we need compliance data in writers and DocxBuilder to properly construct document.
        if save_info.is_ooxml_format and sdt.is_docx_extension:
            if not self.is_user_defined_compliance:
                OoxmlComplianceInfo.mark_as_has_docx_extensions(save_info.Document)

            # MS Word asks to remove mapping of a rich-text SDT on saving if compatibility mode is less than 15.
            # It does not happen with other [MS-DOCX] extensions.
            compatibility = save_info.Document.compatibility_options
            if (sdt.sdt_type == SdtType.RichText and not sdt.xml_mapping.is_empty
                    and not compatibility.is_optimized
                    and compatibility.msw_version < MsWordVersionCore.Word2013):
                compatibility.optimize_for(MsWordVersion.Word2013)

            if not sdt.xml_mapping.is_empty and stringutil.has_chars(sdt.xml_mapping.store_item_checksum):
                OoxmlComplianceInfo.mark_as_has_docx_extensions_of(save_info.Document, MsWordVersionCore.Word2019)

        # In contrast with checkbox SDT, we do not allow entity picker creation. So do not change compliance,
        # just generate a warning. The same is with Web Extensions and Appearance.
        if save_info.is_pre_iso_transitional_word_format():
            if sdt.sdt_type == SdtType.EntityPicker:
                self.warn_of_unsupported_by_format(WarningType.DataLoss, warningstrings.NotSupportedEntityPicker)

            if sdt.web_extension_relationship != SdtWebExtensionRelationship.None_:
                self.warn_of_unsupported_by_format(WarningType.DataLoss, warningstrings.NotSupportedWebExtensions)

            if sdt.appearance != SdtAppearance.Default:
                self.warn_of_unsupported_by_format(WarningType.MinorFormattingLoss, warningstrings.NotSupportedSdtAppearance)

        # WORDSNET-25482 Update placeholder reference regardless of edit revisions.
        sdt.update_placeholder_reference(False)

        # WORDSNET-16209 Do not update deleted SDTs.
        if sdt.delete_revision is None:
            # WORDSNET-23287, WORDSNET-23487 Add required namespaces when checksum should be written.
            if not sdt.xml_mapping.is_empty and stringutil.has_chars(sdt.xml_mapping.store_item_checksum):
                OoxmlComplianceInfo.mark_as_has_docx_extensions_of(save_info.Document, MsWordVersionCore.Word2019)

            if save_info.is_ooxml_format:
                self.validate_sdt_content(sdt)

    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
        # WORDSNET-25159 Bookmark part might be removed during table validation.
        if self.is_inside_empty_table(bookmarkEnd):
            return VisitorAction.Continue

        self._DocumentValidator__bookmark_validator.visit_bookmark_end(
            bookmarkEnd, self._DocumentValidator__story_type_stack.current)
        return VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
        # WORDSNET-25159 Bookmark part might be removed during table validation.
        if self.is_inside_empty_table(bookmarkStart):
            return VisitorAction.Continue

        self.force_showing_placeholder_if_needed()

        self._DocumentValidator__bookmark_validator.visit_bookmark_start(
            bookmarkStart, self._DocumentValidator__story_type_stack.current)
        return VisitorAction.Continue

    def visit_editable_range_end(self, editableRangeEnd: EditableRangeEnd) -> VisitorAction:
        return self._DocumentValidator__annotation_validator.visit_editable_range_end(editableRangeEnd)

    def visit_editable_range_start(self, editableRangeStart: EditableRangeStart) -> VisitorAction:
        return self._DocumentValidator__annotation_validator.visit_editable_range_start(editableRangeStart)

    def visit_smart_tag_start(self, smartTag: SmartTag) -> VisitorAction:
        # WORDSNET-7105 An RTF document has smart tags without namespaces, opening it in Word is okay.
        # But when we convert to DOC or DOCX, then the it cannot be opened in MS Word.
        # It seems uri is required, so let's provide default one.
        if not stringutil.has_chars(smartTag.uri):
            smartTag.uri = "urn:schemas-microsoft-com:office:smarttags"

        self.add_smart_tag_type(smartTag)

        # Smart tag namespaces do not seem to be added to attached schemas by MS Word, we do the same.
        self.add_xml_namespace(smartTag.uri, False, True)
        self.add_xml_namespace(smartTag.properties, False, True)
        return VisitorAction.Continue

    def visit_structured_document_tag_end(self, sdt: StructuredDocumentTag) -> VisitorAction:
        self._DocumentValidator__sdt_stack.pop()

        return VisitorAction.Continue

    def visit_structured_document_tag_range_end(self, sdtRangeEnd: StructuredDocumentTagRangeEnd) -> VisitorAction:
        self.validate_structured_document_tag_range_end(sdtRangeEnd)
        return VisitorAction.Continue

    def visit_structured_document_tag_range_start(self, sdtRangeStart: StructuredDocumentTagRangeStart) -> VisitorAction:
        self.validate_structured_document_tag_start(sdtRangeStart.internal_sdt)
        self.visit_structured_document_tag_end(sdtRangeStart.internal_sdt)

        self._DocumentValidator__sdt_range_stack.append(sdtRangeStart)

        return VisitorAction.Continue

    def visit_structured_document_tag_start(self, sdt: StructuredDocumentTag) -> VisitorAction:
        self.validate_structured_document_tag_start(sdt)

        self._DocumentValidator__sdt_ids.add(sdt.id)

        return VisitorAction.Continue