from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.rw.html.reader.htmlbiditextarranger import HtmlBidiTextArranger
    from aspose.words_foss.rw.html.reader.htmlblockreader import HtmlBlockReader
    from aspose.words_foss.rw.html.reader.commonborder.htmlcommonborderresolver import HtmlCommonBorderResolver
    from aspose.words_foss.rw.html.reader.htmllistreadermanager import HtmlListReaderManager
    from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader
    from aspose.words_foss.rw.htmlcommon.htmlutil import is_paragraph_has_only_empty_runs
    from aspose.words_foss.rw.htmlcommon.htmlutil import is_paragraph_has_only_floating_shapes
    from aspose.words_foss.rw.htmlcommon.htmlutil import is_paragraph_has_only_page_or_column_breaks
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    is_paragraph_has_only_empty_runs = _lazy_import(globals(), 'is_paragraph_has_only_empty_runs', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'is_paragraph_has_only_empty_runs')
    is_paragraph_has_only_floating_shapes = _lazy_import(globals(), 'is_paragraph_has_only_floating_shapes', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'is_paragraph_has_only_floating_shapes')
    is_paragraph_has_only_page_or_column_breaks = _lazy_import(globals(), 'is_paragraph_has_only_page_or_column_breaks', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'is_paragraph_has_only_page_or_column_breaks')


class HtmlParagraphArranger:
    def __init__(
        self,
        htmlReader: HtmlReader,
        bidiTextArranger: HtmlBidiTextArranger,
        builder: DocumentBuilder,
        documentFormatter: DocumentFormatter,
        commonBorderResolver: HtmlCommonBorderResolver,
        baseParaPr: ParaPr,
        listReaderManager: HtmlListReaderManager,
        htmlBlockReader: HtmlBlockReader,
        canReuseListItem: bool,
    ) -> None:
        self.__html_reader: HtmlReader = htmlReader
        self.__bidi_text_arranger: HtmlBidiTextArranger = bidiTextArranger
        self.__builder: DocumentBuilder = builder
        self.__document_formatter: DocumentFormatter = documentFormatter
        self.__common_border_resolver: HtmlCommonBorderResolver = commonBorderResolver
        self.__base_para_pr: ParaPr = baseParaPr
        self.__list_reader_manager: HtmlListReaderManager = listReaderManager

        self.__is_para_start_needed: bool = False
        self.__can_reuse_list_item: bool = canReuseListItem

        self.__is_last_paragraph_created_implicitly: bool = True

        self.__current_paragraphs: list[Paragraph] = []

        self.__empty_in_html_paragraphs: HashSetGeneric[Paragraph] = HashSetGeneric()
        self.__html_block_reader: HtmlBlockReader = htmlBlockReader

    @property
    def is_para_start_needed(self) -> bool:
        return self.__is_para_start_needed

    @is_para_start_needed.setter
    def is_para_start_needed(self, value: bool) -> None:
        self.__is_para_start_needed = value

    def can_reuse_current_paragraph(self) -> bool:
        # Empty paragraphs exported by Aspose.Words must remain empty and cannot be re-used.
        if self.is_paragraph_empty_in_html(self.__builder.current_paragraph):
            return False

        # WORDSNET-18009, WORDSNET-18968 If HTML document is inserted into empty list item, this list item is allowed
        # to be re-used by another list item, so this check is allowed only once for the first paragraph.
        # Other list items can never be re-used by list items.
        can_reuse_list_item = self.__can_reuse_list_item
        self.__can_reuse_list_item = False

        # WORDSNET-11569 Empty list item in multilevel list should contain at least one paragraph.
        if (
            self.__builder.current_paragraph.is_list_item
            and self.__document_formatter.element_display_type == CssDisplayType.ListItem
            and not can_reuse_list_item
        ):
            return False

        # Since empty blocks collapse in HTML, empty paragraphs can be re-used.
        if self.__builder.is_at_start_of_paragraph:
            return True

        # WORDSNET-17841 We incorrectly handle cases where a block is nested inside an inline-level anchor
        # element. The code below detects the case where the current paragraph contains nothing but a hyperlink
        # start and allows to re-use the paragraph for block-level elements by marking it empty.
        if self.__builder.current_paragraph.get_child_nodes(NodeType.Any, False).count == 3:
            # An opened hyperlink field consists of 3 nodes: field start, field code run, and field separator.
            field_start = self.__builder.current_paragraph.first_child
            field_separator = self.__builder.current_paragraph.last_child
            if (
                isinstance(field_start, FieldStart)
                and isinstance(field_separator, FieldSeparator)
                and field_start.field_type == FieldType.FieldHyperlink
                and field_separator.field_type == FieldType.FieldHyperlink
            ):
                return True

        # Paragraphs containing nothing but floating shapes are considered empty and can be re-used.
        if is_paragraph_has_only_floating_shapes(self.__builder.current_paragraph):
            return True

        # Paragraphs containing nothing but page or column breaks are considered empty and can be re-used.
        # WORDSNET-17475 Re-use paragraph with only page or column breaks only if this paragraph was created
        # implicitly.
        if (
            is_paragraph_has_only_page_or_column_breaks(self.__builder.current_paragraph)
            and self.__is_last_paragraph_created_implicitly
        ):
            return True

        if is_paragraph_has_only_empty_runs(self.__builder.current_paragraph):
            return True

        # Otherwise, the current paragraph is not empty and thus cannot be re-used.
        return False

    def close_current_paragraph_if_empty_in_html(self) -> None:
        if self.is_paragraph_empty_in_html(self.__builder.current_paragraph):
            self.__builder.insert_paragraph()

    def debug_assert_has_no_remembered_paragraphs(self) -> None:
        pass

    def end_para(self) -> None:
        # We explicitly wrote pending text at the end of the block element.

        # WORDSNET-22574 List items must always be closed at end tags, because the corresponding paragraphs must
        # not be reused. If we don't do this, empty list items will not be imported from HTML in sertain scenarios.
        if self.__document_formatter.current_element_has_children or self.is_at_start_of_list_item():
            self.is_para_start_needed = True

    def flush_last_paragraph_if_needed(self, paraPr: ParaPr, paragraphBreakRunPr: RunPr) -> None:
        if self.is_para_start_needed:
            # WORDSNET-22574 List items must always be closed at end tags, because the corresponding paragraphs must
            # not be reused. If we don't do this, empty list items will not be imported from HTML in sertain scenarios.
            if (not self.__builder.is_at_start_of_paragraph) or self.__builder.current_paragraph.is_list_item:
                need_to_move_last_paragraph = (
                    self.__builder.current_paragraph.next_sibling is not None
                    and self.__builder.current_paragraph.next_sibling.node_type == NodeType.BookmarkEnd
                )

                self.__builder.ensure_at_structured_document_tag_end()

                last_paragraph = self.__builder.insert_paragraph()
                # We should move the last paragraph at the end of all nodes if
                # the previous paragraph has the end of bookmarks after itself.
                if need_to_move_last_paragraph:
                    last_node = self.__builder.current_paragraph.next_sibling
                    while last_node.next_sibling is not None:
                        last_node = last_node.next_sibling
                    last_node.insert_next(last_paragraph)

            self.__builder.current_paragraph.para_pr = paraPr
            self.__builder.current_paragraph.paragraph_break_run_pr = paragraphBreakRunPr

    def insert_empty_paragraph_to_list_item_if_needed(self) -> None:
        if self.is_at_start_of_list_item() and not self.is_list_item_none_list_style():
            self.__builder.insert_paragraph()

    def insert_paragraph_immediately(self) -> None:
        self.__builder.insert_paragraph()

    def is_at_start_of_list_item(self) -> bool:
        return (
            self.__list_reader_manager is not None
            and self.__list_reader_manager.current_list_reader is not None
            and self.__list_reader_manager.current_list_reader.is_at_start_of_list_item
        )

    def is_list_item_none_list_style(self) -> bool:
        return (
            self.__list_reader_manager is not None
            and self.__list_reader_manager.current_list_reader is not None
            and self.__list_reader_manager.current_list_reader.is_list_item_none_list_style
        )

    def is_paragraph_empty_in_html(self, paragraph: Paragraph) -> bool:
        return self.__empty_in_html_paragraphs.contains(paragraph)

    def mark_current_paragraph_as_empty_in_html(self) -> None:
        self.__empty_in_html_paragraphs.add(self.__builder.current_paragraph)

    def remember_current_paragraph_and_move_to(self, node: Node) -> None:

        self.__current_paragraphs.append(self.__builder.current_paragraph)
        self.__builder.move_to(node)

    def restore_current_paragraph_if_needed(self) -> None:

        if len(self.__current_paragraphs) > 0:
            current_paragraph = self.__current_paragraphs.pop()
            self.__builder.move_to(current_paragraph)

    def set_is_para_start_needed_if_node_is_block_level(self) -> None:
        if not self.is_para_start_needed and self.__document_formatter.is_displayed_as_block():
            self.is_para_start_needed = True

    def start_para(self) -> bool:
        # We explicitly wrote text at the end of the previous paragraph.

        is_new_para_started = False

        reuse_current_paragraph = self.can_reuse_current_paragraph()
        if not reuse_current_paragraph:
            self.__bidi_text_arranger.rearrange_and_write_text()

            self.__builder.ensure_at_structured_document_tag_end()

            self.__builder.insert_paragraph()
            is_new_para_started = True

        self.is_para_start_needed = False
        self.__is_last_paragraph_created_implicitly = False

        # Let's preserve list id since paragraphs inside lists should be list items or should be indented.
        old_list_id = self.__builder.paragraph_format.list_id
        old_list_level = None
        if (
            old_list_id != 0
            and self.__list_reader_manager is not None
            and self.__list_reader_manager.current_list_reader is not None
        ):
            old_list_level = self.__list_reader_manager.current_list_reader.current_list_level

        # Preserve the HTML block for the current paragraph.
        # It allows to prevent breaking the HTML block
        # during inserting the HTML document into paragraph enclosed by the HTML block.
        html_block_id = self.__builder.current_paragraph.para_pr.html_block_id

        # This is the beginning of building up new paragraph formatting upon the base formatting.
        self.__builder.current_paragraph.para_pr = clone(self.__base_para_pr)

        if html_block_id != 0:
            self.__builder.current_paragraph.para_pr.html_block_id = html_block_id

        # RK We are preserving list formatting. I am not sure why, I am just adding a comment.
        if (
            self.__list_reader_manager is not None
            and self.__list_reader_manager.current_list_reader is not None
            and self.__list_reader_manager.current_list_reader.current_level_number != -1
            and old_list_id != 0
            and reuse_current_paragraph
        ):
            # Do that if some text wasn't already read.
            self.__builder.paragraph_format.list_id = old_list_id
            # WORDSNET-7191 <p> inside <li> which is nested in a <ol> is imported incorrectly.
            # Restore paragraph list level to avoid this issue.
            if old_list_level is not None:
                self.__builder.paragraph_format.list_level = old_list_level.level_number

        # Font formatting of the HTML block element being processed is translated into font formatting of the
        # corresponding paragraph break character. Paragraph break character formatting affects list label
        # formatting, so it is important to keep it correct.
        self.__html_reader.apply_font_formatting(True)
        self.__builder.current_paragraph.paragraph_break_run_pr = self.__builder.get_run_pr_copy()

        return is_new_para_started

    def start_para_if_needed(self) -> None:
        if self.is_para_start_needed:
            new_paragraph_started = self.start_para()
            if new_paragraph_started:
                self.__common_border_resolver.collect_paragraph_without_border(self.__builder.current_paragraph)
                self.__is_last_paragraph_created_implicitly = True

            self.__html_reader.apply_paragraph_formatting()

            if new_paragraph_started:
                self.__html_block_reader.update_current_paragraph(False)