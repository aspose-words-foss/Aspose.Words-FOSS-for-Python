from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.model.document.breaktype import BreakType
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.reader.handlenodeaction import HandleNodeAction
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    BreakType = _lazy_import(globals(), 'BreakType', 'aspose.words_foss.model.document.breaktype', 'BreakType')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    HandleNodeAction = _lazy_import(globals(), 'HandleNodeAction', 'aspose.words_foss.rw.html.reader.handlenodeaction', 'HandleNodeAction')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlReader_partial_part_9:
    def handle_description_list(self, isStart: bool) -> None:
        if isStart:
            self._HtmlReader__common_border_resolver.start_container(
                self._HtmlReader__style_resolver.element_declarations)
            self._HtmlReader__paragraph_arranger.start_para()
            # WORDSNET-7919 Some DIV elements are used instead of paragraph (P) elements and contain plain text.
            # Apply CSS formatting to paragraphs created for such DIVs.
            self.apply_paragraph_formatting()
            self._HtmlReader__common_border_resolver.collect_paragraph_without_border(
                self._HtmlReader__builder.current_paragraph)
        else:
            self._HtmlReader__common_border_resolver.end_container()
            self._HtmlReader__paragraph_arranger.end_para()

    def handle_div(self, node: HtmlElementNode, isStart: bool) -> None:
        from aspose.words_foss.model.sections.body import Body

        # I don't remove spaces before after DIV because some tests,
        # for example TestNoCss.html do not look good.
        # It is a bit tricky to deal with DIV and spaces, will research later.

        if self.is_element_ignored_on_roundtrip():
            return

        if self.handle_comment_div(node, isStart):
            return

        if self.handle_footnote_div(self._HtmlReader__footnotes, htmlconstants.FootnoteIdPrefix, node, isStart):
            return

        if self.handle_footnote_div(self._HtmlReader__endnotes, htmlconstants.EndnoteIdPrefix, node, isStart):
            return

        if self.handle_header_footer_div(node, isStart):
            return

        if self.handle_structured_document_tag_node(node, isStart):
            return

        if isStart:
            # CurrentStory can be null, for example, when we read contents of a text box imported from VML.
            # WORDSNET-21618 CurrentSection can be null when the HTML document has more than one footer or header
            # of the same type. In that case, the HTML reader discards all duplicate headers and footers.
            # WORDSNET-25722 We shouldn't apply formatting to the current section if we're inserting HTML into a header
            # or footer node. We're applying it only if we're inserting into the body (main text) story.
            story = self._HtmlReader__builder.current_story
            body = story if isinstance(story, Body) else None
            if (body is not None) and (body.parent_section is not None):
                self._HtmlReader__style_resolver.to_section(body.parent_section)

            self._HtmlReader__common_border_resolver.start_container(
                self._HtmlReader__style_resolver.element_declarations)
            self._HtmlReader__paragraph_arranger.start_para()
            self._HtmlReader__html_block_reader.start_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__style_resolver.element_display_type)

            # WORDSNET-7919 Some DIV elements are used instead of paragraph (P) elements and contain plain text.
            # Apply CSS formatting to paragraphs created for such DIVs.
            self.apply_paragraph_formatting()

            self._HtmlReader__html_block_reader.update_current_paragraph(True)

            self._HtmlReader__common_border_resolver.collect_paragraph_without_border(
                self._HtmlReader__builder.current_paragraph)
            self.insert_page_break_before()
        else:
            self._HtmlReader__common_border_resolver.end_container()

            # WORDSNET-13137 Div is not imported into Aspose.Words DOM.
            # The empty div with non-zero height can be imported as
            # an empty paragraph. MSW omits empty divs in this case.
            if self.is_div_empty(node):
                height = self._HtmlReader__style_resolver.element_declarations.get_length("height")
                min_height = self._HtmlReader__style_resolver.element_declarations.get_length("min-height")
                max_height = max(height, min_height)
                if max_height > 0:
                    self._HtmlReader__builder.font.size = max_height
                    self._HtmlReader__paragraph_arranger.insert_paragraph_immediately()

            self._HtmlReader__paragraph_arranger.end_para()
            self.insert_page_break_after()

            self._HtmlReader__html_block_reader.end_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__bidi_text_arranger)

    def handle_list_item(self, node: HtmlElementNode, isStart: bool) -> None:
        if isStart:
            # Usually, ::before pseudo-elements are processed (and corresponding CSS counters are updated) after
            # the main HTML element. However, ::before pseudo-elements on <li> elements are treated as list item
            # markers and in order to import them correctly we need to know values of CSS counters earlier,
            # when processing the main <li> element. We switch to ::before and immediately back to the main element
            # so that the counters will be updated.
            self._HtmlReader__style_resolver.switch_to_part(HtmlElementPart.Before, True)
            self._HtmlReader__style_resolver.switch_to_part(HtmlElementPart.Element, False)

            self.create_list_reader_if_needed()

            self._HtmlReader__paragraph_arranger.start_para()

            # Start of bookmark for the list. The end of bookmark will be added during handling the end of the list.
            if not self.current_list_reader.current_list_has_list_items:
                self._HtmlReader__html_hyperlink_resolver.add_pending_start_bookmark_if_needed(node.parent)

            self._HtmlReader__html_block_reader.start_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__style_resolver.element_display_type)

            self.current_list_reader.begin_item(node)

            self.apply_paragraph_formatting()
            self._HtmlReader__common_border_resolver.collect_paragraph_with_border(
                self._HtmlReader__builder.current_paragraph,
                self._HtmlReader__style_resolver.element_declarations)

            # The list item may be a HTML block if 'div' or 'blockquote' element has `display:list-item` CSS property
            # or the list item may be inside already created the HTML block.
            self._HtmlReader__html_block_reader.update_current_paragraph(True)

            self._HtmlReader__html_hyperlink_resolver.start_inline_bookmark_if_needed(node)
        else:
            self._HtmlReader__html_hyperlink_resolver.end_inline_bookmark_if_needed(node)

            self._HtmlReader__paragraph_arranger.end_para()

            self.current_list_reader.end_item()

            self._HtmlReader__html_block_reader.end_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__bidi_text_arranger)

    def handle_paragraph(self, isStart: bool) -> None:
        if isStart:
            self._HtmlReader__paragraph_arranger.start_para()

            html_block_started = self._HtmlReader__html_block_reader.start_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__style_resolver.element_display_type)

            self.apply_paragraph_formatting()

            self._HtmlReader__common_border_resolver.collect_paragraph_with_border(
                self._HtmlReader__builder.current_paragraph,
                self._HtmlReader__style_resolver.element_declarations)

            self._HtmlReader__html_block_reader.update_current_paragraph(html_block_started)
        else:
            self._HtmlReader__paragraph_arranger.end_para()
            self._HtmlReader__html_block_reader.end_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__bidi_text_arranger)

    def handle_span(self, node: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        # '-aw-import: ignore' spans shouldn't be imported back.
        import_behavior_declaration = self._HtmlReader__style_resolver.element_declarations[htmlconstants.Import]

        if (import_behavior_declaration is not None) and import_behavior_declaration.value.equals(CssValue.ignore()):
            # We also use '-aw-import: ignore' spans containing just "&nbsp;" to prevent empty paragraphs
            # from collapsing in HTML browsers.
            if node.get_inner_text() == controlchar.NonBreakingSpace:
                self._HtmlReader__paragraph_arranger.mark_current_paragraph_as_empty_in_html()

                # WORDSNET-21377 MS Word applies element's font style to an empty paragraph. Mimic this behavior.
                # The font style should be applied if the span contains any other CSS besides "-aw-import:ignore".
                if self._HtmlReader__style_resolver.element_declarations.count > 1:
                    self._HtmlReader__style_resolver.handle_span_start()
                    self._HtmlReader__style_resolver.to_font(
                        self._HtmlReader__builder.font,
                        self._HtmlReader__builder.current_paragraph.paragraph_style)
                    self._HtmlReader__style_resolver.handle_span_end()

            # All other such spans are simply ignored.
            return HandleNodeAction.HandledSkipChildren

        if self.handle_structured_document_tag_node(node, isStart):
            return HandleNodeAction.HandledTraverseChildren

        if isStart:
            # Sometimes a 'div' element has other display type.
            html_block_started = self._HtmlReader__html_block_reader.start_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__style_resolver.element_display_type)

            # WORDSNET-21063 Update only an empty paragraph to prevent setting the HTML block
            # for a preceding paragraph.
            if html_block_started and (self._HtmlReader__builder.current_paragraph.count == 0):
                self._HtmlReader__html_block_reader.update_current_paragraph(True)

            # Insert a bookmark if the span doesn't contain meaningful text (empty).
            if not node.contains_text():
                self._HtmlReader__html_hyperlink_resolver.start_inline_bookmark_if_needed(node)
                self._HtmlReader__html_hyperlink_resolver.end_inline_bookmark_if_needed(node)

            if self.handle_bookmark_span(node):
                return HandleNodeAction.HandledSkipChildren
            if self.handle_comment_span():
                return HandleNodeAction.HandledSkipChildren
            if self.handle_tab_emulation_span(node):
                return HandleNodeAction.HandledSkipChildren
            if self.handle_field_span():
                return HandleNodeAction.HandledSkipChildren

            self._HtmlReader__style_resolver.handle_span_start()

            self._HtmlReader__fixed_width_span_reader.handle_span_start(node)
        else:
            # If needed, pad the current fixed-width span with space characters up to its desired width.
            self.apply_font_formatting(True)
            padding = self._HtmlReader__fixed_width_span_reader.handle_span_end(node, self._HtmlReader__builder.font)
            if stringutil.has_chars(padding):
                self.write_text(padding)
                # There may be enclosing fixed-width spans that are still opened, so we take padding width into account.
                self._HtmlReader__fixed_width_span_reader.process_text(padding, self._HtmlReader__builder.font)

            self.handle_direction_mark_span(node)
            self._HtmlReader__style_resolver.handle_span_end()

            self._HtmlReader__html_block_reader.end_html_block(
                self._HtmlReader__style_resolver.current_element.element_name,
                self._HtmlReader__style_resolver.element_declarations,
                self._HtmlReader__bidi_text_arranger)
        return HandleNodeAction.HandledTraverseChildren

    def handle_text(self, text: str) -> None:
        if self._HtmlReader__is_ignore_hyperlink_content:
            return

        if self._HtmlReader__is_footnote_reference_text:
            self.set_footnote_info(text)
            return

        self.insert_postponed_page_break_after_if_needed()

        if (self._HtmlReader__style_resolver.is_preformatted()
                or self._HtmlReader__style_resolver.is_preformatted_with_line()
                or self._HtmlReader__style_resolver.is_preformatted_with_wrap()):

            self._HtmlReader__paragraph_arranger.start_para_if_needed()
            self.apply_font_formatting(True)

            # Preformatted text can be multi-line, and we process it line-by-line.
            # The HTML parser guarantees that only '\n' characters will split lines of text.
            lines = text.split('\n')
            for i in range(len(lines)):
                # Insert additional paragraphs for the second and all the next lines of text.
                if i > 0:
                    # Each additional paragraph starts a new inline context.
                    self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

                    self._HtmlReader__paragraph_arranger.insert_paragraph_immediately()
                    self._HtmlReader__builder.paragraph_format.clear_formatting()
                    self.apply_paragraph_formatting()
                    # WORDSNET-24755 Set the HTML block for a new paragraph created by multi-lined text.
                    self._HtmlReader__html_block_reader.update_current_paragraph(True)
                    self._HtmlReader__common_border_resolver.collect_paragraph_with_border(
                        self._HtmlReader__builder.current_paragraph,
                        self._HtmlReader__style_resolver.element_declarations)

                # WORDSNET-9333 Lines of preformatted text have zero space between them.
                # We have to manually zero space between the paragraphs containing the lines,
                # but left space before the first paragraph and after the last paragraph unchanged.
                is_first_line = i == 0
                if not is_first_line:
                    self._HtmlReader__builder.paragraph_format.space_before = 0.0
                is_last_line = i == (len(lines) - 1)
                if not is_last_line:
                    self._HtmlReader__builder.paragraph_format.space_after = 0.0

                # Remove control characters, because they are invisible in browsers but may have special meaning
                # in the document model.
                # If the text has the 'white-space:pre-line' style, we should also collapse sequences of whitespace.
                line_text = lines[i]
                if self._HtmlReader__style_resolver.is_preformatted_with_line():
                    line_text = htmlutil.remove_control_chars_and_whitespaces(line_text, self.is_full_left_trim())
                else:
                    line_text = htmlutil.remove_control_characters(line_text)

                if stringutil.has_chars(line_text):
                    self.write_text(line_text)
        else:
            original_text = text
            text = htmlutil.remove_control_chars_and_whitespaces(text, self.is_full_left_trim())
            if stringutil.has_chars(text):
                self._HtmlReader__paragraph_arranger.start_para_if_needed()
                self.apply_font_formatting(True)
                self.write_text(text)

                # If we're processing a span that has width specified, we take into account width of text we've just
                # written.
                self._HtmlReader__fixed_width_span_reader.process_text(text, self._HtmlReader__builder.font)
            elif htmlutil.contains_anything_but_whitespaces(original_text, True):
                # WORDSNET-27752 We get here if the text contains whitespace and control characters only. After filtering
                # the text becomes empty, but the paragraph must not be removed, because control characters make it
                # non-empty and visible in HTML.
                self._HtmlReader__paragraph_arranger.mark_current_paragraph_as_empty_in_html()

    def insert_page_break_before(self) -> None:
        from aspose.words_foss.model.text.paragraph import Paragraph

        page_break_before = self._HtmlReader__style_resolver.element_declarations["page-break-before"]
        if page_break_before is None:
            return

        # "page-break-before: always" is already handled in CssPageBreakBeforePropertyDef.ToParagraphFormat.
        if page_break_before.value.equals(CssValue.auto()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakContinuous, False)
        elif page_break_before.value.equals(CssValue.left()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakEvenPage, False)
        elif page_break_before.value.equals(CssValue.right()):
            self._HtmlReader__builder.insert_break_core(BreakType.SectionBreakOddPage, False)
        elif page_break_before.value.equals(CssValue.avoid()):
            prev_node = self._HtmlReader__builder.current_paragraph.previous_non_annotation_sibling
            if isinstance(prev_node, Paragraph):
                prev_node.paragraph_format.keep_with_next = True