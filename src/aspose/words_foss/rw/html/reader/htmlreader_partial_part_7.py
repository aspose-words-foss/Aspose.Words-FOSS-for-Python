from __future__ import annotations

from aspose.foundation.base import debug
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.footnotes import footnoteutil
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    footnoteutil = _lazy_import(globals(), 'footnoteutil', 'aspose.words_foss.model.footnotes', 'footnoteutil')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')


class HtmlReader_partial_part_7:
    def all_children_are_inline(self, node: HtmlElementNode) -> bool:
        children = node.children
        for i in range(children.count):
            child = children[i]
            child_as_element = child if isinstance(child, HtmlElementNode) else None
            if child_as_element is None:
                continue

            if not self.is_inline_element(child_as_element) or not self.all_children_are_inline(child_as_element):
                return False
        return True

    def handle_breaks_at_block_end(self, currentBreakNode: HtmlElementNode) -> bool:
        if self._HtmlReader__style_resolver.parent_element_display_type() == CssDisplayType.Inline:
            return False

        # The following code recognizes both <br><br> pairs and single <br> elements. In the latter case leading and
        # trailing nodes will reference the same HTML node.
        if self.is_break(currentBreakNode.previous_sibling):
            leading_break = currentBreakNode.previous_sibling
        else:
            leading_break = currentBreakNode

        if self.is_break(leading_break.next_sibling):
            trailing_break = leading_break.next_sibling
        else:
            trailing_break = currentBreakNode

        # This method doesn't support the case where a block contains nothing but breaks.
        if leading_break.previous_sibling is None:
            return False

        # Breaks must occur at the end of the block.
        return trailing_break.next_sibling is None

    def handle_tab_emulation_span(self, element: HtmlElementNode) -> bool:
        if element.children.count == 1 and isinstance(element.children[0], HtmlTextNode):
            first_child_text = element.children[0].text
        else:
            first_child_text = ""

        # WORDSNET-17074 Previously, we used a fixed whitespace string to represent tabstops.
        if first_child_text == htmlconstants.TabStopReplacement:
            self.write_text("\t")
            return True

        style_resolver = self._HtmlReader__style_resolver
        display_declaration = style_resolver.element_declarations["display"]
        if display_declaration is None or not display_declaration.value.equals(CssValue.inline_block()):
            return False

        width = style_resolver.element_declarations.get_length("width")
        if width < 0:
            return False

        # WORDSNET-22645 If the fill text of a tab stop emulation span contains anything but tab stop fill
        # characters used by our HTML writer, the text must have been edited manually and the span should be
        # processed as normal text. Leading and trailing new line characters are also ignored.
        tab_stop_fill_characters_used_by_html_writer = " \u00a0.-_\u00b7\n"
        trimmed_first_child_text = first_child_text.strip(tab_stop_fill_characters_used_by_html_writer)
        if stringutil.has_chars(trimmed_first_child_text):
            return False

        tab_stop_align_value = style_resolver.element_declarations.get_identifier(htmlconstants.TabStopAlignment)
        tab_stop_position = style_resolver.element_declarations.get_length(htmlconstants.TabStopPosition)
        if tab_stop_align_value != "" and tab_stop_position > 0:
            # This span is a tab stop emulation produced by AW HTML Export and it contains a tab stop roundtrip info.
            alignment_ok, tab_stop_alignment = htmlutil.parse_tap_stop_alignment(tab_stop_align_value)
            if alignment_ok:
                tab_stop_leader = TabLeader.None_
                tab_stop_leader_value = style_resolver.element_declarations.get_identifier(
                    htmlconstants.TabStopLeader)
                if tab_stop_leader_value == "":
                    leader_ok = True
                else:
                    leader_ok, tab_stop_leader = htmlutil.parse_tap_stop_leader(tab_stop_leader_value)
                if leader_ok:
                    para_pr = self._HtmlReader__builder.current_paragraph.para_pr
                    if para_pr.tab_stops is None:
                        para_pr.tab_stops = TabStopCollection()
                    para_pr.tab_stops.add(tab_stop_position, tab_stop_alignment, tab_stop_leader)
        elif first_child_text != controlchar.NonBreakingSpace and element.children.count != 0:
            # This span isn't an AW HTML Export tab stop emulation and should be processed as a normal span.
            # Before WORDSNET-14080 we emulated tabs with empty spans. We also support this emulation for backward
            # compatibility.
            return False

        # WORDSNET-10025 Support HTML round-trip of underline tab characters.
        builder = self._HtmlReader__builder
        style_resolver.to_font(builder.font, builder.current_paragraph.paragraph_style)
        self.write_text("\t")
        return True

    def is_anything_inline(self, node: HtmlNode) -> bool:
        if isinstance(node, HtmlTextNode):
            return self.contains_meaningful_text(node)
        elif isinstance(node, HtmlElementNode):
            # WORDSNET-22838 All children of the inline element should be inline too.
            return self.is_inline_element(node) and self.all_children_are_inline(node)
        else:
            return False

    @staticmethod
    def is_break(node: HtmlNode) -> bool:
        if node is None:
            return False
        node_as_element = node if isinstance(node, HtmlElementNode) else None
        return node_as_element is not None and node_as_element.name == "br"

    def is_div_empty(self, node: HtmlElementNode) -> bool:
        if node.children.count == 0:
            return True

        if node.children.count == 1 and isinstance(node.children[0], HtmlTextNode):
            text = node.children[0].text
            text = htmlutil.remove_control_chars_and_whitespaces(text, self.is_full_left_trim())
            return text is None or len(text) == 0
        return False

    def is_image_span(self) -> bool:
        declarations = self._HtmlReader__style_resolver.element_declarations
        return declarations.get_identifier("position") == "absolute" and \
            mathutil.is_zero(declarations.get_length("height"))

    def is_line_break_appropriate(self, node: HtmlElementNode) -> bool:
        # Are there any more sibling elements under the same parent?
        next_node = node
        while True:
            next_node = next_node.next_sibling
            if next_node is None:
                break

            if isinstance(next_node, HtmlElementNode):
                next_element_node = next_node
                # <style> and <title> are not visible by default ("display:none") and have no effect on line breaks.
                name = next_element_node.name
                if name == "style" or name == "title":
                    continue

                # Any inline element at the same level should be separated.
                # WORDSNET-22838 All children of the inline element should be inline too.
                if self.is_inline_element(next_element_node) and self.all_children_are_inline(next_element_node):
                    return True

                # Non-inline element occurred first. Should see in the parent.
                break

            # Any non-empty text should be also separated.
            if isinstance(next_node, HtmlTextNode) and self.contains_meaningful_text(next_node):
                return True

        # The last break at the the end of a block (including "inline-block") is ignored in browsers.
        parent_node = node.parent
        if parent_node is None or \
                not self.is_inline_element(parent_node) or \
                self._HtmlReader__style_resolver.parent_element_display_type() == CssDisplayType.InlineBlock:
            return False

        # For inline elements recurse to the parent.
        return self.is_line_break_appropriate(parent_node)

    @staticmethod
    def is_matched_with_space_replacement_pattern(text: str) -> bool:
        if len(text) == 1 and text == controlchar.NonBreakingSpace:
            return True

        if text[len(text) - 1] != ' ':
            return False

        for i in range(len(text) - 1):
            if text[i] != controlchar.NonBreakingSpaceChar:
                return False

        return True

    def is_null_or_insignificant_whitespace(self, node: HtmlNode) -> bool:
        return node is None or \
            (isinstance(node, HtmlTextNode) and not self.contains_meaningful_text(node))

    def is_only_block_neighbours(self, node: HtmlNode) -> bool:
        # Are there any non-block nodes under the same parent near the current one?
        next_node = node
        while True:
            next_node = next_node.next_sibling
            if next_node is None:
                break
            if self.is_anything_inline(next_node):
                return False
            if isinstance(next_node, HtmlElementNode):
                break

        prev_node = node
        while True:
            prev_node = prev_node.previous_sibling
            if prev_node is None:
                break
            if self.is_anything_inline(prev_node):
                return False
            if isinstance(prev_node, HtmlElementNode):
                break

        # <br> elements are processed as breaks only if there is some content to "break". In other words, there must
        # be anything before and/or after the <br>.
        return next_node is not None or prev_node is not None

    def set_footnote_info(self, referenceText: str) -> None:
        builder = self._HtmlReader__builder
        current_footnote = self._HtmlReader__current_footnote

        self._HtmlReader__style_resolver.to_font(builder.font, builder.current_paragraph.paragraph_style)
        current_footnote.set_run_pr_internal(builder.get_run_pr_copy())

        # Here we simply ignore hyperlink formatting for now.
        current_footnote.font.underline = Underline.None_
        current_footnote.font.color = DrColor.Black

        if current_footnote.is_auto:
            footnote_number = SpecialChar(
                builder.document,
                controlchar.FootnoteRefChar,
                attrcollectionextension.clone(current_footnote.run_pr))
            footnote_number.font.style_identifier = footnoteutil.get_footnote_reference_style_identifier(
                current_footnote)
            current_footnote.first_paragraph.prepend_child(footnote_number)
        else:
            referenceText = htmlutil.remove_whitespaces(referenceText, self.is_full_left_trim())
            if len(referenceText) < 2:
                raise ArgumentOutOfRangeException()
            current_footnote.reference_mark = referenceText[1:len(referenceText) - 1]

            run = Run(
                builder.document,
                current_footnote.reference_mark,
                attrcollectionextension.clone(current_footnote.run_pr))
            run.font.style_identifier = footnoteutil.get_footnote_reference_style_identifier(current_footnote)
            current_footnote.first_paragraph.prepend_child(run)

    def write_text(self, text: str) -> None:

        style_resolver = self._HtmlReader__style_resolver
        builder = self._HtmlReader__builder

        dont_collapse_last_space = False
        import_behavior_declaration = style_resolver.element_declarations[htmlconstants.Import]
        if import_behavior_declaration is not None:
            # Spans with "space-replacement" role are used to preserve a sequence of spaces in HTML so they are
            # converted back on import. These spans contain non-break spaces that should be replaced on regular
            # space chars.
            if import_behavior_declaration.value.equals(CssValue.spaces()) and \
                    self.is_matched_with_space_replacement_pattern(text):
                text = ' ' * len(text)
                dont_collapse_last_space = True

        base_run_pr = builder.get_run_pr_copy()

        # WORDSNET-13782 Characters 'NON-BREAKING HYPHEN' (U+2011) and 'SOFT HYPHEN' (U+00AD) have special
        # internal representations in Word. If we don't replace these characters on import, they will be rendered
        # incorrectly (with wrong glyphs and/or fonts) because of font fallback.
        text = text.replace(controlchar.UnicodeNonBreakingHyphenChar, controlchar.NonBreakingHyphenChar)
        text = text.replace(controlchar.UnicodeOptionalHyphenChar, controlchar.OptionalHyphenChar)

        # WORDSNET-10430 MS Word 2010 and older fail to use a fallback font when the run font contains no glyphs
        # for some characters. In this case, we have to choose fallback fonts ourselves and use it instead of the
        # run font.
        font_fallback_ranges = self._HtmlReader__html_font_fallback_util.get_font_fallback_ranges(text, builder.font)
        for font_fallback_range in font_fallback_ranges:
            run_pr = base_run_pr

            # Replace the run font with a fallback font if needed.
            if font_fallback_range.needs_font_fallback:
                run_pr = attrcollectionextension.clone(run_pr)
                font = Font.make_font(run_pr, builder.document)
                font.name = font_fallback_range.fallback_font_name

            ruby_reader = self._HtmlReader__ruby_reader
            if ruby_reader is not None:
                ruby_reader.write_text(
                    font_fallback_range.text,
                    run_pr,
                    style_resolver.get_active_bidi_levels(),
                    dont_collapse_last_space)
            else:
                # WORDSNET-16568 If an inline HTML element (except for <a> elements) has an 'id' attribute,
                # we should create a bookmark before the text of that element.
                bookmark = None
                if style_resolver.element_display_type == CssDisplayType.Inline and \
                        style_resolver.current_element.element_name != "a":
                    # Since, the inline HTML elements will be written later we just pass a new bookmark to the bidi
                    # text arranger. The newly created bookmark is inserted into the current paragraph but it will
                    # be moved before the corresponding run when bookmarks and hyperlinks are processed.
                    hyperlink_resolver = self._HtmlReader__html_hyperlink_resolver
                    bookmark_start = hyperlink_resolver.start_inline_bookmark_if_needed(
                        style_resolver.current_element)
                    bookmark_end = hyperlink_resolver.end_inline_bookmark_if_needed(
                        style_resolver.current_element)
                    if bookmark_start is not None and bookmark_end is not None:
                        bookmark = Bookmark(bookmark_start, bookmark_end)

                # The text is not written immediately. Instead, it is appended to the bidirectional text arranger.
                # Text from adjacent inline elements is processed as a whole at the end of the paragraph.
                self._HtmlReader__bidi_text_arranger.append(
                    font_fallback_range.text,
                    run_pr,
                    style_resolver.get_active_bidi_levels(),
                    dont_collapse_last_space,
                    bookmark)