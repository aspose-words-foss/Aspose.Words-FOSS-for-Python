from __future__ import annotations

from typing import TYPE_CHECKING, overload


from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlReader_partial_part_5:
    def handle_cell(self, isStart: bool) -> None:

        # Ignore cell tags outside table.
        if self._HtmlReader__table_nesting_level == 0:
            return

        if isStart:
            # In reality, whole StartPara and EndPara are not needed here, only need to raise
            # the flag that paragraph start is required.
            self._HtmlReader__paragraph_arranger.start_para()
            self.apply_paragraph_formatting()
        else:
            self._HtmlReader__paragraph_arranger.end_para()

    def handle_direction_mark_span(self, node: HtmlElementNode) -> None:
        # WORDSNET-12119 Empty spans with the 'dir' attribute are treated as LRE/RLE+LRM/RLM+PDF
        # to reproduce the behavior of modern browsers.
        # Note that this applies not only to spans but to any inline elements too.
        if (self._HtmlReader__style_resolver.element_declarations.get_identifier("unicode-bidi") == "embed") and (not node.contains_text()):
            self.write_direction_mark()

    def handle_horizontal_rule(self, node: HtmlElementNode) -> None:
        if self.handle_footnote_endnote_horizontal_rule(node):
            return

        style_resolver = self._HtmlReader__style_resolver
        paragraph_arranger = self._HtmlReader__paragraph_arranger
        builder = self._HtmlReader__builder

        # WORDSNET-18289 Temporarily removes an HR element from CssStyleTracker to prevent element style applying
        # to an inserted paragraph.
        style_resolver.pop_element()

        # HR always starts a new paragraph and requires another new paragraph to be started after it.
        paragraph_arranger.start_para_if_needed()

        # WORDSNET-18289 Adds an HR element to CssStyleTracker after new paragraph adding.
        # We re-process the element and have already updated CSS counters on it earlier.
        style_resolver.push_element(node, False)

        shape = Shape.create_horizontal_rule(builder.document)
        builder.insert_node(shape)
        style_resolver.to_horizontal_rule(shape)
        paragraph_arranger.is_para_start_needed = True

    def handle_structured_document_tag_node(self, node: HtmlElementNode, isStart: bool) -> bool:
        style_resolver = self._HtmlReader__style_resolver
        paragraph_arranger = self._HtmlReader__paragraph_arranger
        bidi_text_arranger = self._HtmlReader__bidi_text_arranger
        builder = self._HtmlReader__builder

        tag_declaration = style_resolver.element_declarations[htmlconstants.SdtTag]
        if tag_declaration is None:
            return False

        bidi_text_arranger.rearrange_and_write_text()

        if isStart:
            if node.name == "span":
                sdt = StructuredDocumentTag(builder.document, SdtType.PlainText, MarkupLevel.Inline)
            else:
                sdt = StructuredDocumentTag(builder.document, SdtType.RichText, MarkupLevel.Block)
            sdt.tag = style_resolver.element_declarations.get_string(htmlconstants.SdtTag)
            sdt.title = style_resolver.element_declarations.get_string(htmlconstants.SdtTitle)
            sdt_content = style_resolver.element_declarations.get_identifier(htmlconstants.SdtContent)
            sdt.is_showing_placeholder_text = sdt_content == htmlconstants.SdtContentPlaceholder
            sdt.get_child_nodes(NodeType.Any, False).clear()

            # WORDSNET-20553 Move all bookmarks before inline SDT to parent paragraph.
            # If current paragraph contains nodes with another types then bookmarks are not moved.
            if builder.current_paragraph.has_child_nodes:
                possible_to_move = True
                for child_node in builder.current_paragraph.get_child_nodes(NodeType.Any, False):
                    if (child_node.node_type != NodeType.BookmarkStart) and \
                            (child_node.node_type != NodeType.BookmarkEnd):
                        possible_to_move = False
                        break
                if possible_to_move:
                    while builder.current_paragraph.has_child_nodes:
                        first_child = builder.current_paragraph.first_child
                        first_child.remove()
                        builder.current_paragraph.insert_previous(first_child)

            if sdt.level == MarkupLevel.Inline:
                first_node = sdt.append_child(Run(builder.document))
                builder.insert_node(sdt)
                paragraph_arranger.remember_current_paragraph_and_move_to(first_node)
            else:
                paragraph_arranger.start_para_if_needed()
                sdt.append_child(Paragraph(builder.document))
                if not builder.is_at_start_of_paragraph:
                    paragraph_arranger.insert_paragraph_immediately()
                builder.current_paragraph.insert_previous(sdt)
                paragraph_arranger.remember_current_paragraph_and_move_to(sdt)
        else:
            # WORDSNET-20553 Move all bookmarks inside inline SDT to parent paragraph.
            sdt = builder.current_paragraph.first_child
            if not isinstance(sdt, StructuredDocumentTag):
                sdt = None
            if sdt is not None:
                while sdt.has_child_nodes:
                    first_child = sdt.first_child
                    if (first_child.node_type != NodeType.BookmarkStart) and \
                            (first_child.node_type != NodeType.BookmarkEnd):
                        break
                    first_child.remove()
                    builder.current_paragraph.insert_previous(first_child)

            # WORDSNET-20553 Move all bookmarks from the first SDT's paragraph to SDT's parent node.
            sdt = builder.current_paragraph.parent_node
            if not isinstance(sdt, StructuredDocumentTag):
                sdt = None
            if (sdt is not None) and \
                    (sdt.first_child is not None) and \
                    (sdt.first_child.node_type == NodeType.Paragraph):
                first_paragraph = sdt.first_child
                while first_paragraph.has_child_nodes:
                    first_child = first_paragraph.first_child
                    if (first_child.node_type != NodeType.BookmarkStart) and \
                            (first_child.node_type != NodeType.BookmarkEnd):
                        break
                    first_child.remove()
                    sdt.insert_previous(first_child)

            # WORDSNET-20108 Set the language of a whole structured document tag to 'HebrewIsrael' if its first run
            # is in 'HebrewIsrael'.
            self.update_sdt_node_bidi_locale()

            paragraph_arranger.restore_current_paragraph_if_needed()

        return True

    def is_full_left_trim(self) -> bool:
        ruby_reader = self._HtmlReader__ruby_reader
        bidi_text_arranger = self._HtmlReader__bidi_text_arranger
        builder = self._HtmlReader__builder

        # We need to check preceding inline text. The text can still be in any of inline buffers or it can be written
        # to the document already.

        # Examine the ruby reader buffer if it contains any text.
        if (ruby_reader is not None) and (not ruby_reader.is_empty):
            return ruby_reader.collapse_whitespace_after_text()

        # Examine the bidi buffer if it is not empty.
        if not bidi_text_arranger.is_empty:
            return bidi_text_arranger.collapse_whitespace_after_text()

        # If all buffers are empty, preceding inline text (if any) has already been written to the document,
        # and we need to examine the document nodes.
        if bidi_text_arranger.is_empty and ((ruby_reader is None) or ruby_reader.is_empty):
            # We only remove leading whitespace completely if:
            return bool(
                self._HtmlReader__paragraph_arranger.is_para_start_needed  # this text is not in a block and will start a new paragraph
                or builder.is_at_start_of_paragraph  # the previous character is paragraph break
                or htmlutil.is_paragraph_has_only_floating_shapes(builder.current_paragraph)
                or self.is_last_character_space_or_br())  # the previous character is space or line break

        # No inline text has been written yet so there is no preceding space and full left trim is not required
        # for the text being processed.
        return False

    def remove_empty_paragraphs(self, firstSection: Section) -> None:

        builder = self._HtmlReader__builder
        paragraph_arranger = self._HtmlReader__paragraph_arranger

        builder_paragraph = builder.current_paragraph
        builder_paragraph_removed = False
        last_section_body = None
        section = firstSection
        while section is not None:
            last_section_body = section.body

            while True:
                last_paragraph = last_section_body.last_child
                if (not isinstance(last_paragraph, Paragraph)) or last_paragraph.is_first_child:
                    break

                previous_node = last_paragraph.previous_non_annotation_sibling
                is_right_after_table = (previous_node is not None) and (previous_node.node_type == NodeType.Table)

                if (last_paragraph.has_child_nodes
                        or paragraph_arranger.is_paragraph_empty_in_html(last_paragraph)
                        or is_right_after_table
                        or last_paragraph.is_section_break_paragraph
                        or last_paragraph.is_list_item):
                    break

                if last_paragraph is builder_paragraph:
                    builder_paragraph_removed = True
                last_paragraph.remove()

            next_section = section.next_sibling
            section = next_section if isinstance(next_section, Section) else None

        # WORDSNET-22736 Removing the last paragraph resets the cursor position of the document builder, so we must move
        # the cursor to the end of the document. This is to make sure that for multi-part documents (MHTML) the next part
        # is imported after the end of the current part.
        if builder_paragraph_removed:
            # Append a temporary paragraph to the last section and use it as a starting point to find the actual last
            # paragraph of the section.
            dummy_paragraph = last_section_body.append_paragraph("")
            last_paragraph_of_last_section_body = dummy_paragraph.previous_pre_order_of_type(
                last_section_body,
                NodeType.Paragraph)
            dummy_paragraph.remove()

            # WORDSNET-27419 SPEED Use a quick technique to find the last paragraph of the document and move the
            # builder's cursor there instead of always calling MoveToDocumentEnd().
            if last_paragraph_of_last_section_body is not None:
                builder.move_to(last_paragraph_of_last_section_body)
            else:
                # If something strange happens and we cannot find a paragraph to move the cursor to, we resort to
                # invoking DocumentBuilder.MoveToDocumentEnd().
                builder.move_to_document_end()

    @overload
    def update_sdt_node_bidi_locale(self) -> None: ...
    @overload
    def update_sdt_node_bidi_locale(sdt: StructuredDocumentTag, /) -> None: ...
    def update_sdt_node_bidi_locale(self, sdt: StructuredDocumentTag = ..., /) -> None:
        from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader

        if isinstance(self, HtmlReader) and sdt is ...:
            # Instance overload.
            builder = self._HtmlReader__builder

            # Check if there is a block-level SDT.
            found = builder.current_paragraph.parent_node
            if not isinstance(found, StructuredDocumentTag):
                found = None
            if found is None:
                # Check if there is an inline-level SDT.
                found = builder.current_paragraph.first_child
                if not isinstance(found, StructuredDocumentTag):
                    found = None
            if found is None:
                # No SDT node found. Nothing to process.
                return

            HtmlReader.update_sdt_node_bidi_locale(found)
            return

        # Static overload: the SDT is the first argument.
        target = self if sdt is ... else sdt

        if target.contents_run_pr.get_direct_attr(fontattr.LocaleIdBi) is not None:
            return

        first_child_of_sdt = target.first_child
        if first_child_of_sdt is None:
            return

        if first_child_of_sdt.node_type == NodeType.StructuredDocumentTag:
            # Process a nested structured document tag.
            nested_sdt = first_child_of_sdt
            HtmlReader.update_sdt_node_bidi_locale(nested_sdt)
            HtmlReader.update_sdt_run_pr_bidi_locale(target.contents_run_pr, nested_sdt.contents_run_pr)
        elif first_child_of_sdt.node_type == NodeType.Paragraph:
            # Process a block-level structured document tag.
            # The first run may be in the paragraph or in the nested structured document tag.
            first_run = first_child_of_sdt.first_run
            if first_run is not None:
                HtmlReader.update_sdt_run_pr_bidi_locale(target.contents_run_pr, first_run.run_pr)
        elif first_child_of_sdt.node_type == NodeType.Run:
            # Process an inline-level structured document tag.
            HtmlReader.update_sdt_run_pr_bidi_locale(target.contents_run_pr, first_child_of_sdt.run_pr)

    def write_direction_mark(self) -> None:
        # The text is not written immediately. Instead, it is appended to the bidirectional arranger.
        # Text from adjacent inline elements is processed as a whole at the end of the paragraph.
        self._HtmlReader__bidi_text_arranger.append_direction_mark(
            self._HtmlReader__style_resolver.get_active_bidi_levels())