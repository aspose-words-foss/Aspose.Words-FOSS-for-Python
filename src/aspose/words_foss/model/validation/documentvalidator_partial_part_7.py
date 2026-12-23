from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.crypto import crc32xfer
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.validation.eqfieldconverter import EQFieldConverter
    from aspose.words_foss.model.validation.footnotevalidator import FootnoteValidator
    from aspose.words_foss.model.formatting.intern.internmanager import InternManager
    from aspose.words_foss.model.validation.iso29500complianceenforcer import Iso29500ComplianceEnforcer
    from aspose.words_foss.model.lists.listlabelupdater import ListLabelUpdater
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.validation.rubyconverter import RubyConverter
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.progress.savingprogressprocessor import SavingProgressProcessor
    from aspose.words_foss.model.progress.savingstagetype import SavingStageType
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
    from aspose.words_foss.model.validation.unitconverter import UnitConverter
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    crc32xfer = _lazy_import(globals(), 'crc32xfer', 'aspose.foundation.crypto', 'crc32xfer')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')
    EQFieldConverter = _lazy_import(globals(), 'EQFieldConverter', 'aspose.words_foss.model.validation.eqfieldconverter', 'EQFieldConverter')
    FootnoteValidator = _lazy_import(globals(), 'FootnoteValidator', 'aspose.words_foss.model.validation.footnotevalidator', 'FootnoteValidator')
    InternManager = _lazy_import(globals(), 'InternManager', 'aspose.words_foss.model.formatting.intern.internmanager', 'InternManager')
    Iso29500ComplianceEnforcer = _lazy_import(globals(), 'Iso29500ComplianceEnforcer', 'aspose.words_foss.model.validation.iso29500complianceenforcer', 'Iso29500ComplianceEnforcer')
    ListLabelUpdater = _lazy_import(globals(), 'ListLabelUpdater', 'aspose.words_foss.model.lists.listlabelupdater', 'ListLabelUpdater')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    RubyConverter = _lazy_import(globals(), 'RubyConverter', 'aspose.words_foss.model.validation.rubyconverter', 'RubyConverter')
    SavingProgressProcessor = _lazy_import(globals(), 'SavingProgressProcessor', 'aspose.words_foss.model.progress.savingprogressprocessor', 'SavingProgressProcessor')
    SavingStageType = _lazy_import(globals(), 'SavingStageType', 'aspose.words_foss.model.progress.savingstagetype', 'SavingStageType')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    StructuredDocumentTagRangeStart = _lazy_import(globals(), 'StructuredDocumentTagRangeStart', 'aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart', 'StructuredDocumentTagRangeStart')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')
    UnitConverter = _lazy_import(globals(), 'UnitConverter', 'aspose.words_foss.model.validation.unitconverter', 'UnitConverter')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    XmlMappingContext = _lazy_import(globals(), 'XmlMappingContext', 'aspose.words_foss.model.markup.sdt.xmlmappingcontext', 'XmlMappingContext')


class DocumentValidator_partial_part_7:
    def execute(self, saveInfo: SaveInfo) -> None:
        from aspose.words_foss.model.validation.customxmlvalidator import CustomXmlValidator
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
        from aspose.words_foss.model.validation.listvalidator import ListValidator
        from aspose.words_foss.model.validation.shapevalidator import ShapeValidator
        from aspose.words_foss.rw.factories import writerfactory


        doc = saveInfo.Document

        # DocumentValidator can do node manipulations, for example updating SDT,
        # converting MathObject to Shapes and so on.
        # These operations should not be tracked so suspend tracking.
        with SuspendTrackRevisionsDocument(doc):
            with SuspendMappedCustomXmlUpdateDocument(doc):
                self._DocumentValidator__save_info = saveInfo
                self._DocumentValidator__iso_29500_compliance_enforcer = Iso29500ComplianceEnforcer(
                    self._DocumentValidator__save_info.SaveOptions, self.warning_callback, doc.compliance_info)
                self._DocumentValidator__save_actions = DocumentValidator.fetch_save_actions(
                    self._DocumentValidator__save_info.save_format)
                # FOSS
                self._DocumentValidator__shape_validator = ShapeValidator(
                    saveInfo, self._DocumentValidator__save_actions, self)
                self._DocumentValidator__list_validator = ListValidator(
                    doc.lists, self._DocumentValidator__save_info, self.warning_callback)
                self._DocumentValidator__footnote_validator = FootnoteValidator()
                self._DocumentValidator__custom_xml_validator = CustomXmlValidator(
                    self._DocumentValidator__save_info)
                self._DocumentValidator__unit_converter = UnitConverter()
                self._DocumentValidator__office_math_to_shape_converter = (
                    writerfactory.create_office_math_to_shape_converter(
                        self._DocumentValidator__save_info.Document,
                        self._DocumentValidator__save_info.SaveOptions))
                self._DocumentValidator__table_formatting_expanders = {}

                self._DocumentValidator__ruby_converter = RubyConverter(self, saveInfo)

                self._DocumentValidator__eq_field_converter = EQFieldConverter(self, saveInfo)

                self._DocumentValidator__rsid_table = doc.doc_pr.Rsids

                self._DocumentValidator__xml_mapping_context = XmlMappingContext()
                self._DocumentValidator__xml_mapping_context.CustomTimeZone = (
                    self._DocumentValidator__save_info.SaveOptions.custom_time_zone_info)
                self._DocumentValidator__progress_processor = SavingProgressProcessor(
                    doc, self._DocumentValidator__save_info.SaveOptions, SavingStageType.Processing)

                # WORDSNET-23153 Sets the required Compliance if compatibilityMode is "15".
                compat_mode = doc.compatibility_options.custom_compatibility_settings["compatibilityMode"]
                if (compat_mode is not None and compat_mode.value == "15"
                        and saveInfo.ooxml_compliance == OoxmlComplianceCore.Ecma376):
                    if doc.compliance_info is None:
                        doc.compliance_info = OoxmlComplianceInfo()
                    # Starting from 2013 version MS Word sets the default value of Iso29500_2008_Transitional to a new document.
                    doc.compliance_info.mark_as_iso_transitional()

                # AM. Don't really know should we update before or after actual validator processing.
                if self._DocumentValidator__save_info.SaveOptions.update_xml_mapping:
                    self.update_mapped_custom_xml(doc)

                doc.accept(self)

                # Reset reference to avoid progress call invocation for the glossary document.
                self._DocumentValidator__progress_processor = None

                if doc.glossary_document is not None:
                    doc.glossary_document.accept(self)

                self.remove_unused_sdt_placeholders(doc)

                # This performs a visiting over the entire document. Can it be reworked to work "inline" as all other validators here?
                if self.is_save_action(DocumentValidatorActions.UpdateListLabels):
                    ListLabelUpdater.update_list_labels(doc)
                    self._DocumentValidator__list_labels_updated = True

                self._DocumentValidator__shape_validator.finish()

                # This map is needed for HTML export
                saveInfo.BookmarkNamesSet = self._DocumentValidator__bookmark_validator.get_bookmark_names()

                self.validate_customization(doc)

                self.check_can_save_macros()

                # WORDSNET-26606 Rebuild MacroNames structure to start AutoOpen macros properly.
                if doc.vba_project is not None and doc.vba_project.macro_names is None:
                    doc.vba_project.rebuild_macro_names()

                # Synchronize public font embedding options stored in FontInfos
                # and internal font embedding options stored in DocPr.
                doc.doc_pr.update_embed_font_options(doc.font_infos)

                if self._DocumentValidator__save_info.SaveOptions.memory_optimization:
                    InternManager.add(doc)

    def revert(self) -> None:
        with SuspendTrackRevisionsDocument(self._DocumentValidator__save_info.Document):
            if self._DocumentValidator__save_info.SaveOptions.memory_optimization:
                InternManager.remove(self._DocumentValidator__save_info.Document)

            # Revert changes made by table expanders in document and glossary document.
            for expander in self._DocumentValidator__table_formatting_expanders.values():
                expander.restore_direct_attrs()

            # WORDSNET-27614 Do not leave the DML shape replaced with its fallback.
            self._DocumentValidator__shape_validator.revert()

            self._DocumentValidator__office_math_to_shape_converter.revert()
            self._DocumentValidator__ruby_converter.revert()
            self._DocumentValidator__eq_field_converter.revert()
            self._DocumentValidator__table_validator.revert()

    def update_mapped_custom_xml(self, doc: Document) -> None:
        sdt_node_types = [NodeType.StructuredDocumentTag, NodeType.StructuredDocumentTagRangeStart]

        sdt_list = doc.get_child_nodes(sdt_node_types, True).to_list()

        # AM. Use following simple algorithm:
        # First we collect all document markup into the list.
        # Before actual update of the SDT remove all its nested markups from the list as might be replaced during update.
        # After the SDT has been updated restore the list by adding all actual nesting markup back to the list.

        # Do not use enumerator here, list will be modified inside loop.
        index = 0
        while index < len(sdt_list):
            sdt_node = sdt_list[index]
            index += 1

            if isinstance(sdt_node, StructuredDocumentTagRangeStart):
                sdt = sdt_node.internal_sdt
            else:
                sdt = sdt_node

            # WORDSNET-16209 Do not update deleted SDTs.
            if sdt.delete_revision is not None:
                continue

            # Update data bound SDT.
            if sdt.xml_mapping.checksum_not_equal(self._DocumentValidator__xml_mapping_context):
                # We are going to update content.
                # Remove all nested markups from list as it might be replaced.
                for node in sdt.get_child_nodes(sdt_node_types, True).to_list():
                    if node in sdt_list:
                        sdt_list.remove(node)

                if sdt.xml_mapping.update_content(self._DocumentValidator__xml_mapping_context):
                    # Update Word2019 custom XML CRC checksum.
                    # Note, we do not update original checksum during post-loading to track mapped XML possible changes.
                    # WORDSNET-22617 Write checksum for the mapped content by default as the latest Word does.
                    if (sdt.xml_mapping is not None
                            and sdt.xml_mapping.custom_xml_part is not None
                            # In the case of the Ecma376 compliance the AW ignores data binding while writing the  document.
                            and self._DocumentValidator__save_info.ooxml_compliance != OoxmlComplianceCore.Ecma376
                            # Valid only for rich textbox.
                            and sdt.sdt_type == SdtType.RichText):
                        sdt.xml_mapping.store_item_checksum = crc32xfer.get_base_64_string(
                            sdt.xml_mapping.custom_xml_part.data)
                else:
                    self.warn(
                        WarningType.DataLoss,
                        WarningSource.Validator,
                        warningstrings.DocumentValidatorSdtXmlMapping)

                # Collect all, probably newly created, nested markup.
                sdt_list.extend(sdt.get_child_nodes(sdt_node_types, True).to_list())