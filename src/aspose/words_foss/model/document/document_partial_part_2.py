from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentmerger import DocumentMerger
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import NumberFormatInfo
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.model.fields.fieldoptions import FieldOptions
    from aspose.words_foss.model.fonts.fontsettings import FontSettings
    from aspose.words_foss.model.settings.justificationmode import JustificationMode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.webextensions.collections.taskpanecollection import TaskPaneCollection
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.xmlnamespacecollection import XmlNamespaceCollection
    from aspose.words_foss.model.document.xmlschemareferencecollection import XmlSchemaReferenceCollection
else:
    DocumentMerger = _lazy_import(globals(), 'DocumentMerger', 'aspose.words_foss.model.document.documentmerger', 'DocumentMerger')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization', 'NumberFormatInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    FieldOptions = _lazy_import(globals(), 'FieldOptions', 'aspose.words_foss.model.fields.fieldoptions', 'FieldOptions')
    FontSettings = _lazy_import(globals(), 'FontSettings', 'aspose.words_foss.model.fonts.fontsettings', 'FontSettings')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.revisions.revisioncollection import RevisionCollection
    from aspose.words_foss.model.drawing.watermark.watermark import Watermark


class Document_partial_part_2:
    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_all_revisions(self) -> None:
        self.revisions.accept_all()

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_document_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_document_start(self)

    @property
    def automatically_update_styles(self) -> bool:
        return self.doc_pr.LinkStyles

    @automatically_update_styles.setter
    def automatically_update_styles(self, value: bool) -> None:
        self.doc_pr.LinkStyles = value

    def clear_section_attrs(self) -> None:
        self.doc_pr.FootnotePr.clear_section_attrs()
        for section in self.sections:
            section.clear_section_attrs()

    @property
    def compatibility_options(self) -> CompatibilityOptions:
        return self.doc_pr.CompatibilityOptions

    @property
    def effective_font_settings(self) -> FontSettings:
        if self._Document__font_settings is not None:
            return self._Document__font_settings
        return FontSettings.default_instance()

    @property
    def field_options(self) -> FieldOptions:
        if self._Document__field_options_cache is None:
            self._Document__field_options_cache = FieldOptions(self)
        return self._Document__field_options_cache

    def get_node_by_id(self, id: str) -> Node:
        path = id.split('.')
        path.reverse()
        node = self
        for i in range(len(path) - 1):
            index = NumberParsing.parse_int32(path[i], NumberStyles.Integer, NumberFormatInfo.current_info)
            node = node.get_child_nodes(NodeType.Any, False)[index]
        index = NumberParsing.parse_int32(path[len(path) - 1], NumberStyles.Integer, NumberFormatInfo.current_info)
        return node.get_child_nodes(NodeType.Any, False)[index]

    def get_theme_internal(self) -> Theme:
        return self._Document__theme

    @property
    def has_allocated_commands(self) -> bool:
        return self._Document__allocated_commands is not None and len(self._Document__allocated_commands) > 0

    @property
    def has_attached_toolbars(self) -> bool:
        return self._Document__attached_toolbars is not None and len(self._Document__attached_toolbars) > 0

    @property
    def has_customizations(self) -> bool:
        return self.has_attached_toolbars or self.has_allocated_commands or self.has_key_maps

    @property
    def has_key_maps(self) -> bool:
        return self._Document__key_maps is not None and len(self._Document__key_maps) > 0

    @property
    def has_revisions(self) -> bool:
        return self.revisions.count != 0

    def initialize_theme_if_needed(self) -> None:
        if self.get_theme_internal() is None:
            self.set_theme_internal(Theme.built_in_theme().clone())

    def join_runs_with_same_formatting(self) -> int:
        # WORDSNET-27660 Suspend XML update during this run join.
        with SuspendMappedCustomXmlUpdateDocument(self):
            paragraphs = self.get_child_nodes(NodeType.Paragraph, True)
            sb = StringBuilder(1024)
            join_count = 0
            for para in paragraphs:
                join_count += para.join_runs_with_same_formatting(sb, None)
            return join_count

    @property
    def justification_mode(self) -> JustificationMode:
        return self.doc_pr.CharacterSpacingType

    @justification_mode.setter
    def justification_mode(self, value: JustificationMode) -> None:
        self.doc_pr.CharacterSpacingType = value

    def merge_documents(self, *srcDocs: 'Document') -> None:
        DocumentMerger.merge_documents(self, *srcDocs)

    @property
    def punctuation_kerning(self) -> bool:
        return self.doc_pr.PunctuationKerning

    @punctuation_kerning.setter
    def punctuation_kerning(self, value: bool) -> None:
        self.doc_pr.PunctuationKerning = value

    def remove_external_schema_references(self) -> None:
        self.xml_namespaces.clear()
        self.xml_schema_references.clear()

    @property
    def remove_personal_information(self) -> bool:
        return self.doc_pr.RemovePersonalInformation

    @remove_personal_information.setter
    def remove_personal_information(self, value: bool) -> None:
        self.doc_pr.RemovePersonalInformation = value

    @property
    def revisions(self) -> 'RevisionCollection':
        from aspose.words_foss.model.revisions.revisioncollection import RevisionCollection
        if self._Document__revisions_cache is None:
            self._Document__revisions_cache = RevisionCollection(self)
        return self._Document__revisions_cache

    @overload
    def set_section_attr(self, key: int, value: object, /) -> None: ...

    @overload
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...

    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
        if revisionsView is ...:
            self.doc_pr.FootnotePr.set_section_attr(key, value)
            for section in self.sections:
                section.set_section_attr(key, value)
        else:
            self.doc_pr.FootnotePr.set_attr(key, value, revisionsView)
            for section in self.sections:
                section.set_section_attr(key, value, revisionsView)

    def set_theme_internal(self, theme: Theme) -> None:
        self._Document__theme = theme
        # WORDSNET-15915 Attach document to update colors when theme is changed.
        if self._Document__theme is not None:
            self._Document__theme.attach(self)

    @property
    def shade_form_data(self) -> bool:
        return not self.doc_pr.DoNotShadeFormData

    @shade_form_data.setter
    def shade_form_data(self, value: bool) -> None:
        self.doc_pr.DoNotShadeFormData = not value

    @property
    def show_grammatical_errors(self) -> bool:
        return not self.doc_pr.HideGrammaticalErrors

    @show_grammatical_errors.setter
    def show_grammatical_errors(self, value: bool) -> None:
        self.doc_pr.HideGrammaticalErrors = not value

    @property
    def show_spelling_errors(self) -> bool:
        return not self.doc_pr.HideSpellingErrors

    @show_spelling_errors.setter
    def show_spelling_errors(self, value: bool) -> None:
        self.doc_pr.HideSpellingErrors = not value

    @property
    def theme(self) -> Theme:
        self.initialize_theme_if_needed()
        return self._Document__theme

    @property
    def watermark(self) -> 'Watermark':
        from aspose.words_foss.model.drawing.watermark.watermark import Watermark
        if self._Document__watermark is None:
            self._Document__watermark = Watermark(self, self)
        return self._Document__watermark

    @property
    def web_extension_task_panes(self) -> TaskPaneCollection:
        return self._Document__web_extension_task_panes

    @property
    def xml_namespaces(self) -> XmlNamespaceCollection:
        return self.doc_pr.XmlNamespaces

    @property
    def xml_schema_references(self) -> XmlSchemaReferenceCollection:
        return self.doc_pr.XmlSchemaReferences