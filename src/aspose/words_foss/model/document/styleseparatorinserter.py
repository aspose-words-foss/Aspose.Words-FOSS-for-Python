from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.document.styleseparatorcontext import StyleSeparatorContext
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.warnings import warningutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    StyleSeparatorContext = _lazy_import(globals(), 'StyleSeparatorContext', 'aspose.words_foss.model.document.styleseparatorcontext', 'StyleSeparatorContext')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.nodes.node import Node


class StyleSeparatorInserter:
    __space_str: str = " "

    def __init__(self) -> None:
        self.__builder: DocumentBuilder = None

    @staticmethod
    def apply_style_separator_properties(para: Paragraph) -> None:

        para.paragraph_break_run_pr[fontattr.SpecialHidden] = AttrBoolEx.True_
        para.paragraph_break_run_pr[fontattr.Hidden] = AttrBoolEx.True_

    @staticmethod
    def can_insert_style_separator(builder: DocumentBuilder) -> bool:
        para = builder.current_paragraph
        parent_shape = para.get_ancestor(NodeType.Shape)

        if para.is_in_main_text_story and (parent_shape is None):
            return True

        warningutil.warn_unexpected(
            builder.document.warning_callback,
            "Insertion of style separator allowed in the main text story.")

        return False

    @property
    def current_paragraph(self) -> Paragraph:
        return self.__builder.current_paragraph

    @property
    def doc(self) -> Document:
        return self.__builder.document

    def insert(self) -> bool:
        # 1. Determine paragraph to which style separator properties has to be applied and
        # paragraph with line break.
        context = self.resolve_style_separator_context()
        style_separator_para = context.style_separator_paragraph
        line_break_para = context.line_break_paragraph

        if (style_separator_para is None) or (line_break_para is None):
            return False

        # 2. Apply style separator properties.
        StyleSeparatorInserter.apply_style_separator_properties(style_separator_para)

        # 3. Insert paragraph with line break to the appropriate position in document tree
        # (new paragraph was created).
        if line_break_para.parent_node is None:
            if context.line_break_next_sibling is not None:
                context.line_break_parent_node.insert_before(
                    line_break_para, context.line_break_next_sibling)
            elif context.line_break_prev_sibling is not None:
                context.line_break_parent_node.insert_after(
                    line_break_para, context.line_break_prev_sibling)

        # 4. Update content of the paragraph with line break and move document builder if it is needed.
        self.style_separator_post_process(context)

        return context.is_repeated_insert_expected

    @staticmethod
    def insert_style_separator(builder: DocumentBuilder) -> None:

        if not StyleSeparatorInserter.can_insert_style_separator(builder):
            return

        inserter = StyleSeparatorInserter()
        inserter.__builder = builder

        need_insert_again = inserter.insert()
        if need_insert_again:
            inserter.insert()

    @property
    def is_at_end_of_paragraph(self) -> bool:
        cursor = self.__builder.current_node
        if cursor is None:
            return True

        # WORDSNET-19622 CrossStructureAnnotations must be ignored.
        # Walk all nodes from the end of the paragraph backwards.
        # If we have something other than CrossStructureAnnotation, it means we are not at the end of the paragraph.
        node = self.current_paragraph.last_child
        while (node is not None) and (node is not cursor):
            if nodeutil.is_cross_structure_annotation(node):
                node = node.previous_sibling
            else:
                return False
        return nodeutil.is_cross_structure_annotation(node)

    @staticmethod
    def is_block_level_sdt(node: Node) -> bool:

        return (node.node_type == NodeType.StructuredDocumentTag) and nodeutil.is_block_level_node(node)

    def is_need_move_positon(self, styleSeparatorPara: Paragraph) -> bool:
        if (self.current_paragraph is not styleSeparatorPara) or (not self.is_at_end_of_paragraph):
            return False

        # Step here when current paragraph of the document builder is style separator paragraph
        # and document builder is positioned in the end of paragraph.

        # Builder has to move to new position when current paragraph not in SDT.
        cur_parent = styleSeparatorPara.parent_node
        if cur_parent.node_type != NodeType.StructuredDocumentTag:
            return True

        # Builder has not to change position when current paragraph is last paragraph in SDT.
        if cur_parent.last_non_markup_composite_descendant is styleSeparatorPara:
            return False

        return True

    def move_to(self, node: Node) -> None:
        self.__builder.move_to(node)

    def resolve_line_break_paragraph(self, context: StyleSeparatorContext, currentNode: Node) -> None:

        while currentNode is not None:
            if currentNode.node_type == NodeType.Table:
                context.is_repeated_insert_expected = False

            if StyleSeparatorInserter.is_block_level_sdt(currentNode):
                # MSW appends additional paragraph before SDT with the space. However, if reopen document
                # and insert style separator then MSW append one more additional paragraph. So, it looks like
                # AW has to store some context for this case in the document. Currently simplified logic was
                # implemented: fact that additional paragraph was inserted determined by it content.
                context.is_repeated_insert_expected = not context.style_separator_paragraph.has_non_whitespace_children

                if not context.is_repeated_insert_expected:
                    # Append additional paragraph.
                    context.line_break_next_sibling = currentNode
                    context.line_break_paragraph = Paragraph(self.doc)
                    context.line_break_parent_node = currentNode.parent_node
                    break

                # Additional paragraph already exist and position of the document builder has to be changed
                # after insertion of the style separator. At this case MSW does nothing.
                if self.is_need_move_positon(context.style_separator_paragraph):
                    break

            is_cur_node_style_separator = (context.style_separator_paragraph is currentNode)

            # Next paragraph after style separator is what are looking for.
            if currentNode.node_type == NodeType.Paragraph and (
                    (not is_cur_node_style_separator) or context.style_separator_paragraph.is_end_of_section):
                if is_cur_node_style_separator:
                    context.line_break_paragraph = Paragraph(self.doc)
                    context.line_break_prev_sibling = currentNode
                else:
                    context.line_break_paragraph = currentNode

                context.line_break_parent_node = currentNode.parent_node
                break

            currentNode = currentNode.next_pre_order(self.doc)

    def resolve_style_separator_context(self) -> StyleSeparatorContext:
        context = StyleSeparatorContext()
        # Detect style separator paragraph for context.
        self.resolve_style_separator_paragraph(context, self.current_paragraph)

        # Style separator paragraph can not be determined.
        if context.style_separator_paragraph is None:
            return context

        # Determine paragraph with line break.
        self.resolve_line_break_paragraph(context, context.style_separator_paragraph)

        return context

    def resolve_style_separator_paragraph(self, context: StyleSeparatorContext, currentNode: Node) -> None:

        while currentNode is not None:
            if currentNode.node_type == NodeType.Paragraph:
                # Current style separator paragraph is the last paragraph in the section and this paragraph is
                # last paragraph in the cell.
                # MSW just skip any processing at this case.
                para = currentNode

                # MSW do nothing when positioned in the last paragraph of the cell or in the end
                # of the not last section or in the last paragraph of the last section which positioned inside SDT.
                if para.is_end_of_cell or (
                        para.is_end_of_section
                        and StyleSeparatorInserter.is_block_level_sdt(para.parent_node)
                        and para.is_empty_or_contains_only_cross_annotation):
                    context.style_separator_paragraph = None
                    break

                # Paragraph without style separator attributes is what are looking for.
                para_run_pr = para.paragraph_break_run_pr
                if (not para_run_pr.contains_key(fontattr.SpecialHidden)) or (
                        not para_run_pr.contains_key(fontattr.Hidden)):
                    context.style_separator_paragraph = para
                    break

            currentNode = currentNode.next_pre_order(self.doc)

    def style_separator_post_process(self, context: StyleSeparatorContext) -> None:

        line_break_para = context.line_break_paragraph

        # 1. Update line break paragraph content.
        run = line_break_para.first_run
        has_text = (run is not None) and stringutil.has_chars(run.text)
        start_with_space = has_text and run.text.startswith(self.__space_str)

        # MSW does not append the space for first paragraph into SDT and for last empty
        # paragraph in cell.
        if (not context.is_repeated_insert_expected) and (
                (not line_break_para.is_end_of_cell) or (not line_break_para.is_empty_or_contains_only_cross_annotation)):
            if not has_text:
                line_break_para.append_child(Run(self.doc, self.__space_str))

            if not line_break_para.first_run.text.startswith(self.__space_str):
                line_break_para.prepend_child(Run(self.doc, self.__space_str))

        # 2. Move position of the builder.
        if self.is_need_move_positon(context.style_separator_paragraph):
            if not has_text:
                self.move_to(line_break_para)
            elif start_with_space and (not context.is_repeated_insert_expected):
                self.move_to(line_break_para.first_run)
            else:
                self.move_to(line_break_para.runs[1])