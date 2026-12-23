from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.sectionstart import SectionStart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class FieldIncludeTextUpdater_partial_part_1:
    def copy_last_section_properties(self, sourceRange: NodeRange) -> None:
        # WORDSNET-10770 MS Word additionally copies properties of the last section, if there is no content except field.
        field_end_section = self._FieldIncludeTextUpdater__field.end.get_ancestor(NodeType.Section)
        source_end_section = sourceRange.end.node.get_ancestor(NodeType.Section)
        field_end_section.sect_pr = attrcollectionextension.clone(source_end_section.sect_pr)

    def create_not_valid_file_name_error_message(self, sourceFileName: str) -> FieldUpdateAction:
        return FieldUpdateActionInsertErrorMessage(
            self._FieldIncludeTextUpdater__field,
            self.get_not_valid_file_name_error_message(sourceFileName))

    def get_not_valid_file_name_error_message(self, sourceFileName: str) -> str:
        if self.has_x_path_expression:
            return "Error! Word encountered an error while loading the XML file {0}.".format(
                '' if sourceFileName is None else sourceFileName)
        return "Error! Not a valid filename."

    @property
    def has_x_path_expression(self) -> bool:
        return bool(self._FieldIncludeTextUpdater__field_code.x_path)

    @staticmethod
    def is_first_child(node: Node, ancestorType: NodeType) -> bool:
        if node.node_type == ancestorType:
            return True

        if (not node.is_first_child
                and not (node.is_composite and node.previous_non_annotation_sibling is None)):
            return False

        return FieldIncludeTextUpdater_partial_part_1.is_first_child(node.parent_node, ancestorType)

    @staticmethod
    def is_last_child(node: Node, ancestorType: NodeType) -> bool:
        if node.node_type == ancestorType:
            return True

        if (not node.is_last_child
                and not (node.is_composite and node.next_non_annotation_sibling is None)):
            return False

        return FieldIncludeTextUpdater_partial_part_1.is_last_child(node.parent_node, ancestorType)

    def lock_child_fields_in_result(self) -> None:
        for node in self._FieldIncludeTextUpdater__field.get_field_result_range():
            if node.node_type == NodeType.FieldStart:
                # ((FieldStart)node).IsLocked = true
                node.is_locked = True

    def merge_first_paragraph(self) -> None:
        separator_paragraph = self._FieldIncludeTextUpdater__field.separator.parent_paragraph
        first_content_paragraph = separator_paragraph.next_non_annotation_sibling

        if isinstance(first_content_paragraph, Paragraph):
            reference_node = first_content_paragraph.first_child
            node = separator_paragraph.first_child
            while node is not None:
                next_node = node.next_sibling
                first_content_paragraph.insert_before(node, reference_node)
                node = next_node

            # Move block-level annotations.
            first_content_paragraph.insert_before(
                separator_paragraph.next_sibling, first_content_paragraph, reference_node)

            separator_paragraph.remove()

    def set_last_section_break_type(self, endSectionStart: SectionStart) -> None:
        # WORDSNET-10786, WORDSNET-12104 MS Word retains last section type, if there is any content in source section except INCLUDETEXT field.
        field_end_section = self._FieldIncludeTextUpdater__field.end.get_ancestor(NodeType.Section)
        field_end_section.page_setup.section_start = endSectionStart

    def update_from_document(self, document: Document, sourceFileName: str) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludetextupdater import FieldIncludeTextUpdater
        from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionformatresult import FieldUpdateActionFormatResult
        from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier

        if document is None:
            return FieldUpdateActionInsertErrorMessage(
                self._FieldIncludeTextUpdater__field,
                "Cannot include document of this type at the moment.")

        end_section_start = self._FieldIncludeTextUpdater__field.end.get_ancestor(
            NodeType.Section).page_setup.section_start
        need_merge_first_paragraph = False

        # Remove the old result.
        with self._FieldIncludeTextUpdater__field.update_context.remove_old_result_safe():
            listener = None

            if not stringutil.has_chars(self._FieldIncludeTextUpdater__field_code.bookmark_name):
                # The source range is the whole document.
                end_node = document.last_section.body.last_child
                start_node = document.first_section.body.first_child
                need_merge_first_paragraph = (
                    document.first_section.body.first_non_annotation_child.node_type == NodeType.Paragraph)
                source_range = NodeRange(start_node, end_node)
            else:
                # The source range is a bookmark.
                # SPEED No need to get a bookmark from a source document cache as the cache is not to be used anywhere else.
                source_bookmark = document.range.bookmarks[self._FieldIncludeTextUpdater__field_code.bookmark_name]
                if source_bookmark is None:
                    return FieldUpdateActionInsertErrorMessage(
                        self._FieldIncludeTextUpdater__field, Bookmark.ErrorBookmarkNotDefined)

                # WORDSNET-11285 MS Work copies text with all related bookmarks
                source_range = source_bookmark.get_most_wide_node_range()
                listener = FieldIncludeTextUpdater.UnpairedBookmarkNodeRemover()

            # Updating field result may change formating source node. Preserve it by creating update action beforehand.
            result = FieldUpdateActionFormatResult(self._FieldIncludeTextUpdater__field)

            imported_styles_istds_collector = self._FieldIncludeTextUpdater__field.updater.imported_styles_istds_collector
            imported_istds = imported_styles_istds_collector.get_imported_styles_istds(sourceFileName)

            modifier = ExternalDocumentModifier(
                document, self._FieldIncludeTextUpdater__field.fetch_document(), imported_istds)
            NodeCopier.copy(
                source_range, self._FieldIncludeTextUpdater__field.end, modifier, listener,
                NodeCopierOptions.UseSourceStartAncestorPr | NodeCopierOptions.CloneNode |
                NodeCopierOptions.ProcessBoundBlockAnnotationAsInline)

            # WORDSNET-11285 If copied range contains unpaired bookmark nodes - remove them.
            if listener is not None:
                listener.remove_unpaired_bookmark_nodes()

        if need_merge_first_paragraph:
            self.merge_first_paragraph()

        self.update_last_section_properties(source_range, end_section_start)

        if self._FieldIncludeTextUpdater__field_code.lock_fields:
            self.lock_child_fields_in_result()

        return result

    def update_last_section_properties(self, sourceRange: NodeRange, endSectionStart: SectionStart) -> None:
        start_is_first_child = self.is_first_child(self._FieldIncludeTextUpdater__field.start, NodeType.Section)
        end_is_last_child = self.is_last_child(self._FieldIncludeTextUpdater__field.end, NodeType.Section)
        if start_is_first_child and end_is_last_child:
            self.copy_last_section_properties(sourceRange)
        else:
            self.set_last_section_break_type(endSectionStart)