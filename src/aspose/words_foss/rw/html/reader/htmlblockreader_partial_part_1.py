from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.formatting.paraattr import BorderBottom, BorderLeft, BorderRight, BorderTop, HtmlBlockId, LeftIndent, RightIndent, SpaceAfter, SpaceBefore
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.table import Table
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.collections.auto.intstack import IntStack
    from aspose.foundation.common import randomutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    IntStack = _lazy_import(globals(), 'IntStack', 'aspose.foundation.collections.auto.intstack', 'IntStack')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    CssBackgroundColor = _lazy_import(globals(), 'CssBackgroundColor', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor', 'CssBackgroundColor')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    HtmlBlock = _lazy_import(globals(), 'HtmlBlock', 'aspose.words_foss.model.formatting.htmlblock', 'HtmlBlock')
    HtmlBlockType = _lazy_import(globals(), 'HtmlBlockType', 'aspose.words_foss.model.formatting.htmlblocktype', 'HtmlBlockType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger


class HtmlBlockReader_partial_part_1:
    def add_html_block(self, htmlBlock: HtmlBlock) -> None:
        self._HtmlBlockReader__builder.document.html_block_collection.add(htmlBlock)

    def add_parent_html_block(self, htmlBlock: HtmlBlock) -> None:
        current_html_block = htmlBlock
        # Check all preceding HTML blocks.
        if current_html_block.parent_id != 0:
            # A C# Stack enumerates from its top, which is the end of the list.
            for html_block_id in reversed(self._HtmlBlockReader__opened_html_blocks_stack):
                if self.get_html_block_by_id(html_block_id.id) is None:
                    self.add_html_block(html_block_id)
                if html_block_id.parent_id == 0:
                    break

    def create_html_block(self) -> HtmlBlock:
        html_block = HtmlBlock(self.generate_next_id())
        return html_block

    def creates_html_block(self, elementName: str, elementDeclarations: CssDeclarationCollection) -> bool:
        if self._HtmlBlockReader__disabled:
            return False
        return cssutil.creates_html_block(
            elementName, elementDeclarations, self._HtmlBlockReader__apply_formatting_as_ms_word)

    def end_html_block(self, elementName: str, elementDeclarations: CssDeclarationCollection, bidiTextArranger: HtmlBidiTextArranger) -> None:
        if not self.creates_html_block(elementName, elementDeclarations):
            return

        html_block = self.forget_opened_html_block()
        paragraph = self._HtmlBlockReader__builder.current_paragraph
        html_block_is_used = False

        # Check all adjacent paragraphs sharing the same HTML block ID.
        while paragraph.para_pr.html_block_id == html_block.id:
            # Remove the HTML block from an empty paragraph if it is not before a table
            # and doesn't have any text in the bidi text arranger.
            # The bidi text arranger may contain a text if the HTML block
            # was started from inline `div` or `blockquote` elements.
            if (paragraph.is_empty_or_contains_only_cross_annotation
                    and (bidiTextArranger is None or bidiTextArranger.is_empty)
                    and (paragraph.previous_sibling is None or paragraph.previous_sibling.node_type != NodeType.Table)
                    # WORDSNET-22805 Empty paragraphs created from HTML breaks shouldn't split the HTML block.
                    and not self._HtmlBlockReader__empty_in_html_paragraphs.contains(paragraph)):
                paragraph.para_pr.remove(HtmlBlockId)
            else:
                html_block_is_used = True

            if paragraph.previous_sibling is None or paragraph.previous_sibling.node_type != NodeType.Paragraph:
                break

            paragraph = paragraph.previous_sibling

        if html_block_is_used:
            self.add_html_block(html_block)
            if html_block.parent_id != 0:
                self.add_parent_html_block(html_block)

    def enumerate_containing_html_blocks(self, table: Table) -> IntStack:
        block_ids = IntStack()
        first_row = table.first_row
        block_id = first_row.table_pr.html_block_id if first_row is not None else 0
        html_block = self.find_html_block(block_id)
        while html_block is not None:
            block_ids.push(block_id)
            block_id = html_block.parent_id
            html_block = self.find_html_block(block_id)
        return block_ids

    def find_html_block(self, blockId: int) -> HtmlBlock:
        if blockId == 0:
            return None

        known_block = self.get_html_block_by_id(blockId)
        if known_block is not None:
            return known_block

        # A C# Stack enumerates from its top, which is the end of the list.
        for open_block in reversed(self._HtmlBlockReader__opened_html_blocks_stack):
            if open_block.id == blockId:
                return open_block

        return None

    def forget_opened_html_block(self) -> HtmlBlock:
        html_block = self._HtmlBlockReader__opened_html_blocks_stack.pop()
        self._HtmlBlockReader__opened_html_block_background_colors.pop()
        return html_block

    def generate_next_id(self) -> int:
        # MS Word uses positive random integers for HTML block ID values.
        # HTML block collection may contain already created HTML blocks.
        while True:
            resulting_id = abs(randomutil.guid_hash_code(randomutil.new_guid())) & 0x7FFFFFFF
            if resulting_id != 0 and not self._HtmlBlockReader__generated_ids.contains_key(resulting_id):
                break
        self._HtmlBlockReader__generated_ids.add(resulting_id, None)
        return resulting_id

    def get_html_block_by_id(self, id: int) -> HtmlBlock:
        return self._HtmlBlockReader__builder.document.html_block_collection.get_html_block_by_id(id)

    @staticmethod
    def get_html_block_type(elementName: str) -> HtmlBlockType:
        if elementName == "body":
            return HtmlBlockType.Body
        if elementName == "blockquote":
            return HtmlBlockType.BlockQuote
        return HtmlBlockType.Div

    def has_parent_body_html_block(self) -> bool:
        target = self._HtmlBlockReader__insert_html_target_paragraph
        if target is None or target.para_pr.html_block_id == 0:
            return False

        current_html_block = self.get_html_block_by_id(target.para_pr.html_block_id)
        while current_html_block is not None:
            if current_html_block.html_block_type == HtmlBlockType.Body:
                return True

            current_html_block = self.get_html_block_by_id(current_html_block.parent_id)
        return False

    def init(self, builder: DocumentBuilder) -> None:

        self._HtmlBlockReader__builder = builder

        current_paragraph = self._HtmlBlockReader__builder.current_paragraph

        is_section_empty = self.is_current_section_empty

        # Do nothing if the first section of the document is empty
        # and the current paragraph is inside the body.
        if (is_section_empty
                and current_paragraph.parent_section is self._HtmlBlockReader__builder.document.first_section
                and not self._HtmlBlockReader__apply_formatting_as_ms_word):
            return

        self._HtmlBlockReader__insert_html_target_paragraph = current_paragraph

        if self._HtmlBlockReader__disabled:
            return

        target = self._HtmlBlockReader__insert_html_target_paragraph

        # Take into account Id's of already created HTML blocks.
        for i in range(target.document.html_block_collection.count):
            block = self._HtmlBlockReader__builder.document.html_block_collection.get_html_block_by_index(i)
            self._HtmlBlockReader__generated_ids.add(block.id, None)

        if not self._HtmlBlockReader__apply_formatting_as_ms_word:
            # Create an empty intermediate HTML block (mimic MS Word behavior).
            self._HtmlBlockReader__empty_initial_html_block = self.create_html_block()
            empty_initial_html_block = self._HtmlBlockReader__empty_initial_html_block

            is_header_footer_empty = (target.count == 0
                                      and target.parent_story is not None
                                      and target.parent_story.node_type == NodeType.HeaderFooter
                                      and target.parent_story.count == 1)

            # If a new HTML block is being inserted into a table or an empty section or an empty header or footer
            # then MS Word marks an empty intermediate HTML block as 'body'
            # and doesn't connect a new HTML block with the parent HTML block.
            if target.is_in_cell or is_section_empty or is_header_footer_empty:
                empty_initial_html_block.html_block_type = HtmlBlockType.Body
            else:
                empty_initial_html_block.parent_id = target.para_pr.html_block_id

            # If the HTML document is being inserted into the current paragraph then this
            # paragraph should be enclosed by the empty intermediate HTML block.
            if self._HtmlBlockReader__builder.is_at_start_of_paragraph:
                target.para_pr.html_block_id = empty_initial_html_block.id

        if self._HtmlBlockReader__apply_formatting_as_ms_word:
            self._HtmlBlockReader__insert_html_target_paragraph = None
        else:
            # The initial HTML block doesn't have any background colors.
            self.remember_opened_html_block(
                self._HtmlBlockReader__empty_initial_html_block, CssBackgroundColor(None))

    def insert_separator_paragraph_before_table(self, table: Table) -> None:
        if table is None:
            return

        prev_table = table.previous_non_annotation_sibling
        if not isinstance(prev_table, Table):
            return

        # WORDSNET-24029 In certain cases HTML blocks prevent tables from concatenating and MS Word doesn't
        # write a separator paragraph.
        if not self.ms_word_separates_tables(prev_table, table):
            return

        # Insert a hidden empty separator paragraph.
        para = Paragraph(self._HtmlBlockReader__builder.document)
        para.paragraph_break_run_pr.hidden = AttrBoolEx.True_
        prev_table.insert_next(para)

        # If the second table is inside a HTML block, place the separator paragraph in that block too.
        # This is what MS Word does.
        first_row = table.first_row
        table_html_block_id = first_row.table_pr.html_block_id if first_row is not None else 0
        if table_html_block_id != 0:
            para.para_pr.html_block_id = table_html_block_id

    @property
    def is_current_section_empty(self) -> bool:
        # WORDSNET-22838 MS Word considers a paragraph with the cross annotations only as an empty.
        # At this case it doesn't add an empty intermediate HTML block. Mimic this behavior.
        current_paragraph = self._HtmlBlockReader__builder.current_paragraph
        return (current_paragraph.is_empty_or_contains_only_cross_annotation
                and current_paragraph.parent_story is not None
                and current_paragraph.parent_story.node_type == NodeType.Body
                and current_paragraph.parent_story.count == 1)

    @property
    def is_inside_html_block(self) -> bool:
        return len(self._HtmlBlockReader__opened_html_blocks_stack) > 0

    def mark_paragraph_as_empty_in_html(self, paragraph: Paragraph) -> None:
        if self._HtmlBlockReader__disabled:
            return

        self._HtmlBlockReader__empty_in_html_paragraphs.add(paragraph)

    def ms_word_separates_tables(self, table1: Table, table2: Table) -> bool:
        table1_ids = self.enumerate_containing_html_blocks(table1)
        table2_ids = self.enumerate_containing_html_blocks(table2)

        if table1_ids.count == 0 and table2_ids.count == 0:
            # Adjacent tables that are not enclosed by HTML blocks are always separated by an empty span.
            return True

        # MS Word demonstrates counter-intuitive behavior when it comes to separating tables in HTML blocks. Tables are
        # separated if the second one is more deeply nested in HTML blocks, or if both tables are nested equally deep
        # but share a common HTML block. If the first table is more deeply nested than the second one, MS Word doesn't
        # separate them.
        have_common_blocks = (table1_ids.count > 0
                              and table2_ids.count > 0
                              and table1_ids.peek() == table2_ids.peek())

        return (table2_ids.count > table1_ids.count
                or (table2_ids.count == table1_ids.count and have_common_blocks))

    def remember_opened_html_block(self, htmlBlock: HtmlBlock, backgroundColor: CssBackgroundColor) -> None:
        self._HtmlBlockReader__opened_html_blocks_stack.append(htmlBlock)
        self._HtmlBlockReader__opened_html_block_background_colors.append(backgroundColor)

    def start_html_block(self, elementName: str, elementDeclarations: CssDeclarationCollection, elementDisplayType: CssDisplayType) -> bool:
        if not self.creates_html_block(elementName, elementDeclarations):
            return False

        html_block = self.create_html_block()
        html_block.html_block_type = self.get_html_block_type(elementName)

        if self.is_inside_html_block:
            parent_html_block = self._HtmlBlockReader__opened_html_blocks_stack[-1]
            html_block.parent_id = parent_html_block.id

            # If the inserted HTML block is 'body' then an empty intermediate HTML block should be removed.
            if html_block.html_block_type == HtmlBlockType.Body:
                html_block.parent_id = parent_html_block.parent_id
                self.forget_opened_html_block()
                self._HtmlBlockReader__empty_initial_html_block = None

                # If the HTML document with 'body' tag was inserted into already created 'body' HTML block
                # then the child HTML block should be created as 'div' HTML block.
                if self.has_parent_body_html_block():
                    html_block.html_block_type = HtmlBlockType.Div

        self.remember_opened_html_block(html_block, CssBackgroundColor(elementDeclarations))

        from aspose.words_foss.rw.html.reader.htmlblockreader import HtmlBlockReader

        HtmlBlockReader.set_border(elementDeclarations, html_block.para_pr)

        HtmlBlockReader.set_margin(elementDeclarations, html_block.para_pr)

        # WORDSNET-21063 We set the HTML block only for a block-level element.
        # In the case inserting the HTML document into non-empty paragraph
        # an element with non-block display type may create the HTML block or for this paragraph
        # or for the next paragraph. It depends on the inner elements. The HTML block will be set
        # during updating the corresponding paragraph.
        if elementDisplayType == CssDisplayType.Block:
            current_paragraph = self._HtmlBlockReader__builder.current_paragraph
            current_paragraph.para_pr.html_block_id = html_block.id
            # If we set the HTML block for the paragraph into which the HTML document will be inserted
            # then we should allow to change any HTML block properties during updating this paragraph.
            if self._HtmlBlockReader__insert_html_target_paragraph is current_paragraph:
                self._HtmlBlockReader__insert_html_target_paragraph = None

        return True

    def update_background_color(self, paragraph: Paragraph) -> None:
        self._HtmlBlockReader__opened_html_block_background_colors[-1].to_shading(
            paragraph.paragraph_format.shading)

    def update_current_paragraph(self, removePropertiesAppliedToHtmlBlock: bool) -> None:
        # The empty initial HTML block should be added only during inserting HTML document.
        # In case of reading altChunk the initial HTML block will be added only together with a new HTML block.
        if self._HtmlBlockReader__empty_initial_html_block is not None and not self._HtmlBlockReader__apply_formatting_as_ms_word:
            self.add_html_block(self._HtmlBlockReader__empty_initial_html_block)
            self._HtmlBlockReader__empty_initial_html_block = None

        paragraph = self._HtmlBlockReader__builder.current_paragraph

        # Don't set the HTML block properties for a paragraph inside a table.
        if paragraph.is_in_cell:
            return

        # Don't set the HTML block properties for a paragraph after or into which the HTML document is being inserted.
        if paragraph is self._HtmlBlockReader__insert_html_target_paragraph:
            return

        # If a paragraph is being inserted into an existing HTML block then this paragraph should be part of this block
        # regardless of the HTML block reader's disabled status.
        if (self._HtmlBlockReader__disabled
                and self._HtmlBlockReader__insert_html_target_paragraph is not None
                and self._HtmlBlockReader__insert_html_target_paragraph.para_pr.html_block_id != 0):
            paragraph.para_pr.html_block_id = self._HtmlBlockReader__insert_html_target_paragraph.para_pr.html_block_id

        if self._HtmlBlockReader__disabled:
            return

        if self.is_inside_html_block:
            html_block = self._HtmlBlockReader__opened_html_blocks_stack[-1]
            self.update_paragraph(paragraph, html_block, removePropertiesAppliedToHtmlBlock)
            self.update_background_color(paragraph)
        else:
            # The paragraph arranger copies the HTML block Id to a new inserted paragraph.
            # At this case we should remove the HTML block manually
            # if the current paragraph is outside of any HTML blocks.
            paragraph.para_pr.remove(HtmlBlockId)

    @staticmethod
    def update_paragraph(paragraph: Paragraph, htmlBlock: HtmlBlock, removePropertiesAppliedToHtmlBlock: bool) -> None:
        paragraph.para_pr.set_attr(HtmlBlockId, htmlBlock.id)

        # If a new HTML block was started then the current paragraph and HTML block
        # share the same properties. Remove duplicates.
        if removePropertiesAppliedToHtmlBlock:
            paragraph.para_pr.remove(BorderLeft)
            paragraph.para_pr.remove(BorderRight)
            paragraph.para_pr.remove(BorderTop)
            paragraph.para_pr.remove(BorderBottom)
            paragraph.para_pr.remove(LeftIndent)
            paragraph.para_pr.remove(RightIndent)
            # MS Word sets direct spacing for a paragraph if it is not a list item. Mimic this behavior.
            if not paragraph.is_list_item:
                paragraph.para_pr.remove(SpaceBefore)
                paragraph.para_pr.remove(SpaceAfter)

    def update_table(self, table: Table) -> None:
        if self._HtmlBlockReader__disabled:
            return

        if self.is_inside_html_block and table.first_row is not None:
            html_block = self._HtmlBlockReader__opened_html_blocks_stack[-1]

            # Set the HTML block for all table rows.
            for row in table.rows:
                row.table_pr.html_block_id = html_block.id

            paragraph_after_table = table.next_sibling
            if isinstance(paragraph_after_table, Paragraph):
                self.update_paragraph(paragraph_after_table, html_block, False)