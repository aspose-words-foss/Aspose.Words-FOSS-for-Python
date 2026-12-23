from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    IBookmarkNode = _lazy_import(globals(), 'IBookmarkNode', 'aspose.words_foss.model.bookmarks.ibookmarknode', 'IBookmarkNode')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


def _first_utf16_unit(text: str) -> str:
    # C# text[0] is the first UTF-16 code unit; a character outside the BMP is a surrogate pair.
    ch = text[0]
    code = ord(ch)
    if code > 0xFFFF:
        return chr(0xD800 + ((code - 0x10000) >> 10))
    return ch


def _last_utf16_unit(text: str) -> str:
    # C# text[text.Length - 1] is the last UTF-16 code unit.
    ch = text[-1]
    code = ord(ch)
    if code > 0xFFFF:
        return chr(0xDC00 + ((code - 0x10000) & 0x3FF))
    return ch


def _is_white_space(ch: str) -> bool:
    # char.IsWhiteSpace: Python's isspace also takes U+001C to U+001F, which C# does not.
    return ch.isspace() and not ("\x1c" <= ch <= "\x1f")


class DocumentInserter_partial_part_2:
    @staticmethod
    def add_space_run(paragraph: Paragraph, isAtBeginning: bool) -> None:
        if paragraph is None:
            return

        ref_run = paragraph.first_run if isAtBeginning else paragraph.get_last_run(True)

        if ref_run is None or len(ref_run.text) == 0:
            return

        if isAtBeginning:
            edge_char = _first_utf16_unit(ref_run.text)
            # Word inserts at the beginning only if first character in the paragraph is a letter.
            if not stringutil.is_letter(ord(edge_char)):
                return
        else:
            edge_char = _last_utf16_unit(ref_run.text)

        # Don't add space character, if it already exists.
        if _is_white_space(edge_char):
            return

        new_run = Run(ref_run.document, " ", attrcollectionextension.clone(ref_run.run_pr))

        if isAtBeginning:
            paragraph.prepend_child(new_run)
        else:
            paragraph.append_child(new_run)

    @property
    def current_node(self) -> Node:
        return self.document_builder.current_node

    def insert_into_inline_level_sdt(self) -> Node:
        node_before = self.current_node.previous_sibling

        for section in self.src_doc.sections:
            # Word inserts extra run before very first section if AdjustSpacing option is enabled
            # and always inserts it before all subsequent sections.
            if not section.is_first_section or self.options.adjust_sentence_and_word_spacing:
                self.insert_space_before_node(self.current_node)

            # Word inserts nodes only from the body. Nodes from the headers and footers should not be taken into account.
            self.insert_nodes_with_formatting(section.body, self.current_node.parent_node, self.current_node)

        if self.options.adjust_sentence_and_word_spacing:
            # Word inserts extra space after inserted content if source document ends with SDT.
            if self.src_doc.last_section.body.last_non_annotation_child.node_type == NodeType.StructuredDocumentTag:
                self.insert_space_before_node(self.current_node)

        if node_before is None:
            return self.current_node.parent_node.first_child
        return node_before.next_sibling

    def insert_nodes_with_formatting(self, srcContainer: CompositeNode, dstContainer: CompositeNode, dstRefNode: Node) -> None:
        for node in srcContainer:
            node_type = node.node_type

            if node_type == NodeType.Run:
                self.process_run(node, dstContainer, dstRefNode)
            elif node_type == NodeType.Cell:
                # Add 'Tab' into inline SDT before cell if this cell is not first in row
                # and previous cell is not inside SDT.
                cur_cell = node
                if not cur_cell.is_first_cell and not nodeutil.has_ancestor(cur_cell.previous_cell, NodeType.StructuredDocumentTag):
                    # Word applies formatting from the first found run inside source document,
                    # if it does not start from SDT.
                    info = self._DocumentInserter__info_collector
                    if not info.is_first_node_sdt and info.first_run is not None:
                        run_pr = attrcollectionextension.clone(info.first_run.run_pr)
                    else:
                        run_pr = RunPr()
                    new_run = Run(self.dst_doc, controlchar.Tab, run_pr)
                    dstContainer.insert_before(new_run, dstRefNode)
            elif node_type == NodeType.StructuredDocumentTag:
                sdt = self._DocumentInserter__node_importer.import_node(node, False)
                sdt.set_level(MarkupLevel.Inline)

                dstContainer.insert_before(sdt, dstRefNode)

                self.insert_nodes_with_formatting(node, sdt, None)
                continue
            # WORDSNET-18731 Word allows shapes inside inline level SDTs, so added the case to process them.
            # WORDSNET-20413 The comments are also allowed inside inline level SDTs.
            elif node_type in (
                NodeType.Shape,
                NodeType.GroupShape,
                NodeType.CommentRangeStart,
                NodeType.CommentRangeEnd,
                NodeType.Comment,
                NodeType.FieldStart,
                NodeType.FieldSeparator,
                NodeType.FieldEnd,
                NodeType.BookmarkStart,
                NodeType.BookmarkEnd,
            ):
                imported_node = self._DocumentInserter__node_importer.import_node(node, True)
                dstContainer.insert_before(imported_node, dstRefNode)
                continue
            # Any other node type is skipped.

            if node.is_composite:
                self.insert_nodes_with_formatting(node, dstContainer, dstRefNode)

    @staticmethod
    def insert_space_before_node(node: Node) -> None:
        if node is not None and node.parent_node is not None:
            node.parent_node.insert_before(Run(node.document, " "), node)

    @property
    def last_dst_paragraph(self) -> Paragraph:
        last_section = self.dst_doc.last_section
        if last_section is not None and last_section.body is not None:
            return last_section.body.last_paragraph
        return None

    @property
    def last_non_annotation_dst_child(self) -> Node:
        last_section = self.dst_doc.last_section
        if last_section is not None and last_section.body is not None:
            return last_section.body.last_non_annotation_child
        return None

    def post_insert_formatting(self) -> None:
        para_before = self._DocumentInserter__para_before
        if para_before is None:
            return

        para_after = self._DocumentInserter__para_after

        first_imported_node = para_before.next_non_annotation_sibling
        # WORDSNET-22103 If we append document, then there is no ParaAfter.
        # In this case the last imported node is just last node of the destination document.
        last_imported_node = (para_after.previous_non_annotation_sibling
                              if para_after is not None
                              else self.last_non_annotation_dst_child)
        if last_imported_node is not None and nodeutil.is_cross_structure_annotation(last_imported_node):
            last_imported_node = last_imported_node.previous_non_annotation_sibling

        if first_imported_node is None or last_imported_node is None:
            return

        # WORDSNET-24960 Actually, the behavior in Word slightly more complex.
        # It analyses the character before and after inserted content and behaves appropriately.
        # But for a moment (till real customers requests) let's leave it as is.
        if self.options.adjust_sentence_and_word_spacing:
            # Word inserts run with space character before inserted content if it does not start with a table.
            if first_imported_node.node_type != NodeType.Table:
                self.add_space_run(para_before, False)

            # Word inserts run with space character after inserted content if it ends with SDT.
            if last_imported_node.node_type == NodeType.StructuredDocumentTag:
                self.add_space_run(para_after, True)

        first_imported_para = (first_imported_node
                               if first_imported_node.node_type == NodeType.Paragraph
                               else first_imported_node.next_pre_order_of_type(first_imported_node.document, NodeType.Paragraph))

        # Move annotations between the merged paragraphs.
        if first_imported_para is not None:
            # Block-level.
            # WORDSNET-26905 Move bookmark nodes only.
            if isinstance(para_before.next_sibling, IBookmarkNode) and para_before.parent_node is first_imported_node.parent_node:
                # WORDSNET-23299 Interrupt the insertion when SDT range node occur among annotations.
                first_imported_para.insert_before(para_before.next_sibling, first_imported_node, first_imported_para.first_child, True)
            # Inline-level.
            while para_before.last_child is not None and nodeutil.is_cross_structure_annotation(para_before.last_child):
                first_imported_para.prepend_child(para_before.last_child)

        # Word concatenates first nodes of srcDoc and dstDoc if they are both paragraphs.
        if first_imported_node.node_type == NodeType.Paragraph:
            if para_before.has_child_nodes:
                self.concatenate_paragraphs(para_before, first_imported_para)
        elif first_imported_para is not None and first_imported_node.node_type != NodeType.Table:
            # Word applies formatting to the left part of split paragraph from the first found paragraph in srcDoc
            # if first node of srcDoc is not a paragraph or a table.
            para_before.para_pr = attrcollectionextension.clone(first_imported_para.para_pr)

        # Delete left part of split paragraph if it is empty.
        if not para_before.has_child_nodes:
            para_before.remove()

        # WORDSNET-25505 Implemented a new option to insert document as inline for new method InsertDocumentInline().
        if self.options.inline_mode and para_after is not None:
            dst_last_para = para_after.previous_sibling
            if isinstance(dst_last_para, Paragraph):
                self.concatenate_paragraphs(dst_last_para, para_after)
                if not dst_last_para.has_child_nodes:
                    dst_last_para.remove()

    def process_run(self, run: Run, dstContainer: CompositeNode, dstRefNode: Node) -> None:
        if self._DocumentInserter__node_importer.context.import_format_mode == ImportFormatMode.KeepSourceFormatting:
            # Word expands character style into direct attributes and removes style.
            run_pr = run.run_pr
            src_style = self.src_doc.styles.fetch_by_istd(run_pr.istd, styleindex.DefaultParagraphFont)
            if src_style.istd != styleindex.DefaultParagraphFont:
                formatting = attrcollectionextension.clone(src_style.run_pr)
            else:
                formatting = RunPr()

            run_pr.expand_to(formatting)

            formatting.remove(fontattr.Istd)
        else:
            formatting = self._DocumentInserter__node_importer.import_node(run, False).run_pr

        new_run = Run(self.dst_doc, run.text, formatting)
        dstContainer.insert_before(new_run, dstRefNode)

        # Word inserts paragraph break if this run is last node in last cell of row inside SDT.
        cell = run.get_ancestor(NodeType.Cell)
        if cell is not None:
            last_run = cell.get_child(NodeType.Run, -1, True)
            if run is last_run and cell.is_last_cell and nodeutil.has_ancestor(cell, NodeType.StructuredDocumentTag):
                new_run = Run(self.dst_doc, controlchar.ParagraphBreak, formatting)
                dstContainer.insert_before(new_run, dstRefNode)

    def split_current_paragraph(self) -> Paragraph:
        # Word moves bookmarks to the left part of the split paragraph.
        while self.current_node is not None and self.current_node.next_sibling is not None:
            node_type = self.current_node.node_type
            if node_type != NodeType.BookmarkStart and node_type != NodeType.BookmarkEnd:
                break

            self.document_builder.move_to(self.current_node.next_sibling)

        # WORDSNET-19667 Insert paragraph in Word manner.
        return self.document_builder.insert_paragraph_as_word()