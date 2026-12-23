from __future__ import annotations
import typing
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.document.document import Document
from dotnet.exceptions import XmlException
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.html.reader import htmlencodingdetector
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import Encoding
    from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    htmlencodingdetector = _lazy_import(globals(), 'htmlencodingdetector', 'aspose.words_foss.rw.html.reader', 'htmlencodingdetector')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    HtmlDocument = _lazy_import(globals(), 'HtmlDocument', 'aspose.words_foss.rw.html.parser.htmldocument', 'HtmlDocument')
    HtmlInsertOptions = _lazy_import(globals(), 'HtmlInsertOptions', 'aspose.words_foss.model.document.htmlinsertoptions', 'HtmlInsertOptions')


class HtmlReader_partial_part_14:
    def build_html_tree(self, stream: typing.IO[bytes], encoding: Encoding) -> HtmlDocument:
        html_document = None
        settings = self._HtmlReader__settings
        if settings.ParseAsXhtml:
            try:
                html_document = HtmlDocument.load_xhtml(stream)
            except XmlException:
                # The input document is not XML. Try to parse it as HTML.
                settings.ParseAsXhtml = False
                stream.seek(0)

        if html_document is None:
            html_document = HtmlDocument.load(
                stream,
                encoding,
                self._HtmlReader__supported_features,
                settings.IgnoreNoscriptElements,
                settings.SupportSelfClosingNonHtmlTags)

        return html_document

    @staticmethod
    def is_at_the_end_of_paragraph_with_optional_empty_runs(builder: DocumentBuilder) -> bool:
        current_node = builder.current_node
        # Skip empty runs that have no text.
        while isinstance(current_node, Run) and not stringutil.has_chars(current_node.text):
            current_node = current_node.next_sibling
        return current_node is None

    def process_cell(self, cellNode: HtmlElementNode) -> None:
        self.process_html_tree(cellNode, False)

        paragraph_arranger = self._HtmlReader__paragraph_arranger
        builder = self._HtmlReader__builder

        # WORDSNET-16399, WORDSNET-27490, WORDSNET-27752: clear the HideMark flag
        # for cells that end with visible content.
        cell = builder.current_paragraph.parent_cell
        last_paragraph = cell.last_paragraph
        if paragraph_arranger.is_paragraph_empty_in_html(last_paragraph):
            cell.cell_pr.hide_mark = False
        else:
            last_run = last_paragraph.get_last_run(True)
            if last_run is not None and last_run.text.endswith(controlchar.LineBreak):
                cell.cell_pr.hide_mark = False

        # WORDSNET-9028 Extra paragraph is added to table's cell so cell becomes higher.
        if (
            last_paragraph.get_child_nodes(NodeType.Any, False).count == 0
            and isinstance(last_paragraph.previous_non_annotation_sibling, Paragraph)
            and not paragraph_arranger.is_paragraph_empty_in_html(last_paragraph)
        ):
            builder.move_to(last_paragraph.previous_non_annotation_sibling)
            last_paragraph.remove()

    @overload
    def read(self, stream: typing.IO[bytes], encoding: Encoding, doc: Document, reuseExistingBookmarks: bool, /) -> None: ...
    @overload
    def read(self, stream: typing.IO[bytes], encoding: Encoding, builder: DocumentBuilder, reuseExistingBookmarks: bool, /) -> None: ...
    @overload
    def read(self, html: str, builder: DocumentBuilder, options: HtmlInsertOptions, reuseExistingBookmarks: bool, /) -> None: ...
    def read(self, stream: typing.IO[bytes] | str, encoding: Encoding | DocumentBuilder, doc: Document | DocumentBuilder | HtmlInsertOptions, reuseExistingBookmarks: bool, /) -> None:
        settings = self._HtmlReader__settings

        if isinstance(stream, str):
            # Read(html, builder, options, reuseExistingBookmarks)
            html = stream
            builder = encoding
            options = doc

            # Remember if we are inserting HTML at the end of a paragraph.
            html_is_inserted_at_end_of_paragraph = self.is_at_the_end_of_paragraph_with_optional_empty_runs(builder)

            # Paragraph formatting should be preserved after insertion of an HTML fragment.
            para_pr_before_insert_html = builder.get_para_pr_copy()
            paragraph_break_run_pr_before_insert_html = attrcollectionextension.clone(
                builder.current_paragraph.paragraph_break_run_pr)

            # WORDSNET-1653 Font formatting should be preserved after insertion of an HTML fragment.
            builder.push_run_pr()

            use_document_builder_formatting = (options & HtmlInsertOptions.UseBuilderFormatting) != 0
            self.init(builder, False, use_document_builder_formatting, False)
            src_doc = HtmlDocument.load(
                html,
                self._HtmlReader__supported_features,
                settings.IgnoreNoscriptElements,
                settings.SupportSelfClosingNonHtmlTags)

            self.process_css_rules(src_doc)

            self._HtmlReader__html_hyperlink_resolver.init(
                builder, self._HtmlReader__bidi_text_arranger, reuseExistingBookmarks)

            # WORDSNET-23654 Take into account the current paragraph and created HTML blocks.
            self._HtmlReader__html_block_reader.init(builder)

            self.process_html_tree(src_doc.root, True)

            self._HtmlReader__html_hyperlink_resolver.process_bookmarks_and_hyperlinks(
                settings.KeepUnreferencedIdBookmarks)

            # End of the document ends the last sequence of inline elements.
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

            # WORDSNET-682 Flush the last paragraph if needed.
            if (not html_is_inserted_at_end_of_paragraph
                    or (options & HtmlInsertOptions.RemoveLastEmptyParagraph) == 0):
                self._HtmlReader__paragraph_arranger.flush_last_paragraph_if_needed(
                    para_pr_before_insert_html, paragraph_break_run_pr_before_insert_html)

            # Restore the previously saved font formatting.
            builder.pop_run_pr()

            self._HtmlReader__paragraph_arranger.debug_assert_has_no_remembered_paragraphs()

            self.warn_if_document_is_fixed_page_html()
            return

        # Read(stream, encoding, doc | builder, reuseExistingBookmarks)
        if isinstance(doc, DocumentBuilder):
            builder = doc
        else:
            builder = DocumentBuilder(doc)

        # Remember the current section.
        start_section = builder.current_section

        # WORDSNET-20364 Set MS Word version for document if it is not altChunk.
        if not settings.ApplyFormattingAsMsWord:
            builder.document.compatibility_options.optimize_for(settings.MswVersion)

        # WORDSNET-13221 SPEED. Preload fonts in background.
        builder.document.effective_font_settings.preload_fonts_in_background()

        # Preserve font formatting after insertion of HTML part.
        builder.push_run_pr()

        # Detect and correct the encoding of the HTML document.
        encoding = htmlencodingdetector.detect(encoding, stream)

        # If the document encoding is ISO-8859-8, the text is in visual order.
        text_is_visually_ordered = stringutil.equals_ignore_case(encoding.web_name, "iso-8859-8")

        self.init(
            builder,
            True,
            settings.ApplyFormattingAsMsWord,
            text_is_visually_ordered)

        src_doc = self.build_html_tree(stream, encoding)

        self.process_css_rules(src_doc)

        self._HtmlReader__html_hyperlink_resolver.init(
            builder, self._HtmlReader__bidi_text_arranger, reuseExistingBookmarks)

        self._HtmlReader__html_block_reader.init(builder)

        self.process_html_tree(src_doc.root, True)

        self._HtmlReader__html_hyperlink_resolver.process_bookmarks_and_hyperlinks(
            settings.KeepUnreferencedIdBookmarks)

        # WORDSNET-19233 Remove empty paragraphs at the end of sections.
        self.remove_empty_paragraphs(start_section)

        # End of the document ends the last sequence of inline elements.
        self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

        # Restore saved font formatting.
        builder.pop_run_pr()

        self._HtmlReader__paragraph_arranger.debug_assert_has_no_remembered_paragraphs()

        self._HtmlReader__style_resolver.post_update_document_wide_formatting()

        self.warn_if_document_is_fixed_page_html()