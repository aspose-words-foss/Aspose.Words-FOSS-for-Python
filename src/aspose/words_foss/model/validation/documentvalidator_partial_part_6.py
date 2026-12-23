from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.validation import webextensionvalidator
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.words_foss.model.validation.annotationvalidator import AnnotationValidator
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.validation.documentvalidatoractions import DocumentValidatorActions
    from aspose.words_foss.model.validation.fieldvalidator import FieldValidator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.validation.mathvalidator import MathValidator
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.validation.runprvalidator import RunPrValidator
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
    from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander
    from aspose.words_foss.model.styles.tablestyle import TableStyle
    from aspose.words_foss.model.validation.tablevalidator import TableValidator
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    webextensionvalidator = _lazy_import(globals(), 'webextensionvalidator', 'aspose.words_foss.model.validation', 'webextensionvalidator')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')
    AnnotationValidator = _lazy_import(globals(), 'AnnotationValidator', 'aspose.words_foss.model.validation.annotationvalidator', 'AnnotationValidator')
    BookmarkValidator = _lazy_import(globals(), 'BookmarkValidator', 'aspose.words_foss.model.validation.bookmarkvalidator', 'BookmarkValidator')
    DocumentValidatorActions = _lazy_import(globals(), 'DocumentValidatorActions', 'aspose.words_foss.model.validation.documentvalidatoractions', 'DocumentValidatorActions')
    FieldValidator = _lazy_import(globals(), 'FieldValidator', 'aspose.words_foss.model.validation.fieldvalidator', 'FieldValidator')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    MathValidator = _lazy_import(globals(), 'MathValidator', 'aspose.words_foss.model.validation.mathvalidator', 'MathValidator')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    RunPrValidator = _lazy_import(globals(), 'RunPrValidator', 'aspose.words_foss.model.validation.runprvalidator', 'RunPrValidator')
    StoryTypeStack = _lazy_import(globals(), 'StoryTypeStack', 'aspose.words_foss.model.sections.storytypestack', 'StoryTypeStack')
    TableFormattingExpander = _lazy_import(globals(), 'TableFormattingExpander', 'aspose.words_foss.model.tables.tableformattingexpander', 'TableFormattingExpander')
    TableStyle = _lazy_import(globals(), 'TableStyle', 'aspose.words_foss.model.styles.tablestyle', 'TableStyle')
    TableValidator = _lazy_import(globals(), 'TableValidator', 'aspose.words_foss.model.validation.tablevalidator', 'TableValidator')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument


class DocumentValidator_partial_part_6:
    def document_end_core(self, doc: DocumentBase) -> None:
        # If the document has a theme we need to update theme colors.
        is_theme_colors_need_update = (doc.get_theme_internal() is not None)

        # If the font info collection must be updated, for example for ODT documents to work, let's do.
        if self.is_update_font_infos or is_theme_colors_need_update:
            run_pr_validator = RunPrValidator()
            run_pr_validator.execute(doc, self._DocumentValidator__used_font_names)

        if self.is_update_font_infos:
            doc.font_infos.update_to_used_fonts(self._DocumentValidator__used_font_names)

        mail_merge_settings = doc.doc_pr.MailMergeSettings
        if not mail_merge_settings.is_empty:
            mail_merge_settings.odso.field_map_datas.make_valid()

        self._DocumentValidator__field_validator.visit_document_end()
        self._DocumentValidator__annotation_validator.visit_document_end()
        self._DocumentValidator__bookmark_validator.visit_document_end()
        self._DocumentValidator__list_validator.visit_document_end()
        self._DocumentValidator__shape_validator.document_end(doc)

        # WORDSNET-21167 Word adds default footnote separators if it missing and
        # there any footnote in the document.
        if self._DocumentValidator__save_info.HasFootnotes:
            from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
            DocumentValidator.ensure_footnote_separator(doc, FootnoteSeparatorType.FootnoteSeparator)
            DocumentValidator.ensure_footnote_separator(doc, FootnoteSeparatorType.FootnoteContinuationSeparator)

        if self._DocumentValidator__save_info.HasEndnotes:
            from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
            DocumentValidator.ensure_footnote_separator(doc, FootnoteSeparatorType.EndnoteSeparator)
            DocumentValidator.ensure_footnote_separator(doc, FootnoteSeparatorType.EndnoteContinuationSeparator)

    def document_start_core(self, doc: DocumentBase) -> None:
        # We allow long bookmark names for several document formats.
        allow_long_bookmark_names = self.is_save_action(DocumentValidatorActions.LongBookmarkNames)

        self._DocumentValidator__bookmark_validator = BookmarkValidator(
            self.warning_callback, not allow_long_bookmark_names)
        self._DocumentValidator__annotation_validator = AnnotationValidator(
            doc, self._DocumentValidator__save_info, self.warning_callback)
        self._DocumentValidator__field_validator = FieldValidator(
            self.warning_callback, self._DocumentValidator__save_info.save_format)
        self._DocumentValidator__math_validator = MathValidator(doc)
        self._DocumentValidator__table_validator = TableValidator(
            self._DocumentValidator__save_actions, self._DocumentValidator__save_info)
        self._DocumentValidator__shape_validator.document_start(
            doc, self._DocumentValidator__bookmark_validator)
        self._DocumentValidator__used_font_names = (
            CaseInsensitiveHashSet() if self.is_update_font_infos else None)
        self._DocumentValidator__story_type_stack = StoryTypeStack()

        # It only makes sense to expand table styles if the load format supports them.
        # Expanding them for a load format that does not support them gives incomplete results.
        if self.load_format_supports_table_styles(
                self._DocumentValidator__save_info.Document._Document__original_load_format):
            # Ideally we only expand table style formatting when the save format requires it,
            # but document defaults expanded without table styles can override table style formatting.
            if self.is_save_action(DocumentValidatorActions.ExpandTableStyles):
                if self.has_table_style_formatting(doc):
                    self._DocumentValidator__table_formatting_expanders[doc] = TableFormattingExpander()

        if (doc.people.count > 0) and self._DocumentValidator__save_info.is_pre_iso_transitional_word_format():
            self.warn_of_unsupported_by_format(WarningType.DataLoss, warningstrings.NotSupportedPeoplePart)

        webextensionvalidator.visit_document_start(
            doc, self._DocumentValidator__save_info, self.warning_callback)

        self.warn_of_unsupported_settings(doc)

        self._DocumentValidator__list_validator.visit_document_start()

    @staticmethod
    def has_table_style_formatting(doc: DocumentBase) -> bool:
        for style in doc.styles:
            if isinstance(style, TableStyle) and style.has_formatting():
                return True
        return False

    @property
    def is_update_font_infos(self) -> bool:
        # WORDSNET-14322 In addition, let's update font infos when embed fonts into DOCX formats.
        # It looks like MS Word behaves similarly.
        return self.is_save_action(DocumentValidatorActions.UpdateFontInfo) or (
            self._DocumentValidator__save_info.is_docx_format
            and self._DocumentValidator__save_info.Document.doc_pr.EmbedTrueTypeFonts)

    @staticmethod
    def load_format_supports_table_styles(loadFormat: LoadFormat) -> bool:
        if loadFormat in (
                LoadFormat.Doc,
                LoadFormat.Dot,
                LoadFormat.Docx,
                LoadFormat.Docm,
                LoadFormat.Dotx,
                LoadFormat.Dotm,
                LoadFormat.FlatOpc,
                LoadFormat.WordML,
                LoadFormat.Rtf):
            return True
        return False

    @staticmethod
    def reset_options_if_optimized_for_version(doc: Document) -> None:
        if not doc.compatibility_options.is_optimized:
            return

        version = doc.compatibility_options.msw_version
        doc_pr = doc.doc_pr

        if version < MsWordVersionCore.Word2010:
            doc_pr.DiscardImageEditingData = False
            doc_pr.DefaultImageDpi = 0
            doc_pr.DocId = None

        if version < MsWordVersionCore.Word2013:
            doc_pr.ChartTrackingRefBased = False
            doc_pr.DocumentSetId = None

    def visit_document_end(self, doc: Document) -> VisitorAction:
        self.document_end_core(doc)

        # Remove non-closed SDT ranges.
        while len(self._DocumentValidator__sdt_range_stack) > 0:
            self._DocumentValidator__sdt_range_stack.pop().remove()

        if (doc.compatibility_options.is_optimized
                and self._DocumentValidator__save_info.is_docx_format
                and self.ooxml_compliance == OoxmlComplianceCore.Ecma376
                and doc.compatibility_options.msw_version >= MsWordVersionCore.Word2010):
            self.warn(WarningType.Hint, WarningSource.Validator,
                      warningstrings.HintToRemoveCompatibilityMode)

        # This call need to be sure that validation stage finished with the 100% value.
        if self._DocumentValidator__progress_processor is not None:
            self._DocumentValidator__progress_processor.complete()

        return VisitorAction.Continue

    def visit_document_start(self, doc: Document) -> VisitorAction:
        # AM. I tried to avoid accept lot of golds by do not writing rsid table.
        # Unfortunately RTF golds already contains rsid table collected during writing.
        # So I clear original rsid table and it will be rebuilt in test mode.
        if not self._DocumentValidator__save_info.SaveOptions.write_rsid_table:
            self._DocumentValidator__save_info.Document.doc_pr.Rsids.clear()

        if doc.doc_pr.LinkStyles:
            # AM. There is some issue related to RTF format.
            # RTF format supports update style option but Word does not update style from custom template.
            # So RTF can update styles only from default template specified in RTF as empty string.
            doc.update_styles(self._DocumentValidator__save_info.SaveOptions)

        self.reset_options_if_optimized_for_version(doc)

        self.document_start_core(doc)
        self._DocumentValidator__iso_29500_compliance_enforcer.update_compatibility_options(
            doc.compatibility_options)

        self._DocumentValidator__custom_xml_validator.visit_document_start(doc)

        if doc.digital_signatures.count > 0:
            self.warn(WarningType.DataLoss, WarningSource.Validator,
                      warningstrings.DocumentIsDigitallySigned)

        self.update_document_security_property()
        doc.built_in_document_properties.trim_spaces()
        doc.ensure_minimum()

        doc.styles.validate()

        if not doc.sdt_placeholder_manager.is_glossary_empty:
            doc.sdt_placeholder_manager.start_reference_counter()

        self._DocumentValidator__unit_converter.visit_document_start(doc)

        return VisitorAction.Continue

    def visit_glossary_document_end(self, glossary: GlossaryDocument) -> VisitorAction:
        self.document_end_core(glossary)
        return VisitorAction.Continue

    def visit_glossary_document_start(self, glossary: GlossaryDocument) -> VisitorAction:
        glossary.sdt_placeholder_manager.start_reference_counter()

        self.document_start_core(glossary)
        return VisitorAction.Continue