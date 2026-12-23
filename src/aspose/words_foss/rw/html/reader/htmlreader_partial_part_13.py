from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.words_foss.rw.html.reader.handlenodeaction import HandleNodeAction
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.rw.html.parser.htmltreeenumerator import HtmlTreeEnumerator
else:
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    HandleNodeAction = _lazy_import(globals(), 'HandleNodeAction', 'aspose.words_foss.rw.html.reader.handlenodeaction', 'HandleNodeAction')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')
    HtmlTreeEnumerator = _lazy_import(globals(), 'HtmlTreeEnumerator', 'aspose.words_foss.rw.html.parser.htmltreeenumerator', 'HtmlTreeEnumerator')


class HtmlReader_partial_part_13:
    def handle_display_block_element(self, node: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        if (not self.is_block_element()) or self.is_image_span():
            return HandleNodeAction.NotHandled

        name = node.name
        if name == "div":
            # Header (footer) divs are skipped when they are linked or duplicated.
            if self.is_ignored_header_footer_div(node, isStart):
                return HandleNodeAction.HandledSkipChildren
            self.handle_div(node, isStart)
            if isStart:
                self._HtmlReader__html_hyperlink_resolver.add_pending_start_bookmark_if_needed(node)
            else:
                self._HtmlReader__html_hyperlink_resolver.add_pending_end_bookmark_if_needed(node)
            return HandleNodeAction.HandledTraverseChildren

        if name == "hr":
            if isStart and (self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
                self.handle_horizontal_rule(node)
                # Add a bookmark around the horizontal rule.
                self._HtmlReader__html_hyperlink_resolver.add_pending_start_bookmark_if_needed(node)
                self._HtmlReader__html_hyperlink_resolver.add_pending_end_bookmark_if_needed(node)
            return HandleNodeAction.HandledTraverseChildren

        # These elements are handled for any display state, because their nested elements can be visible
        # and hidden text runs are imported to the model.
        self.handle_paragraph(isStart)
        if isStart:
            self._HtmlReader__html_hyperlink_resolver.add_pending_start_bookmark_if_needed(node)
        else:
            self._HtmlReader__html_hyperlink_resolver.add_pending_end_bookmark_if_needed(node)

        return HandleNodeAction.HandledTraverseChildren

    def handle_display_inline_element(self, node: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        return self.handle_span(node, isStart) if self.is_inline_element() else HandleNodeAction.NotHandled

    def handle_display_list_item_element(self, node: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        if not self.is_list_item_element():
            return HandleNodeAction.NotHandled

        # List items are always imported, hidden ones as hidden.
        self.handle_list_item(node, isStart)
        return HandleNodeAction.HandledTraverseChildren

    def handle_element(self, element: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        # Detect a fixed-page HTML document and warn about formatting loss.
        if self._HtmlReader__builder.document.warning_callback is not None:
            self._HtmlReader__fixed_page_format_detector.process_html_element_node(
                element.name,
                element.namespace,
                self._HtmlReader__style_resolver.element_declarations)

        # Ruby elements cannot contain block-level content; close the current ruby element.
        if (self._HtmlReader__ruby_reader is not None) and self._HtmlReader__style_resolver.is_block_level_element():
            self._HtmlReader__ruby_reader.flush()
            self._HtmlReader__ruby_reader = None

        # Inline contexts are bounded by blocks, breaks and inline separators.
        if self._HtmlReader__style_resolver.is_block_level_element() or self.is_bidi_context_separator(element):
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

        if isStart:
            self.insert_postponed_page_break_after_if_needed()

        if (element.namespace == nrxnamespaces.Vml) and (
                self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
            if element.name.endswith("textbox"):
                # A textbox outside other VML elements is accepted only when it is the sole content.
                if (element.parent.name == "body") and (element.parent.children.count == 1):
                    return HandleNodeAction.HandledTraverseChildren
                return HandleNodeAction.HandledSkipChildren
            self._HtmlReader__html_hyperlink_resolver.start_inline_bookmark_if_needed(element)
            vml_handle_node_result = self._HtmlReader__vml_shape_reader.handle_vml(element)
            self._HtmlReader__html_hyperlink_resolver.end_inline_bookmark_if_needed(element)
            return vml_handle_node_result

        result = self.handle_display_invariant_element(
            element, isStart, self._HtmlReader__style_resolver.element_display_type)
        if result != HandleNodeAction.NotHandled:
            return result

        result = self.handle_display_list_item_element(element, isStart)
        if result != HandleNodeAction.NotHandled:
            return result

        result = self.handle_display_table_element(element, isStart)
        if result != HandleNodeAction.NotHandled:
            return result

        result = self.handle_display_block_element(element, isStart)
        if result != HandleNodeAction.NotHandled:
            return result

        result = self.handle_display_inline_element(element, isStart)
        if result != HandleNodeAction.NotHandled:
            return result

        # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
        if self.is_table_column_or_column_group_element():
            return HandleNodeAction.HandledSkipChildren

        # Unknown elements are processed.
        return HandleNodeAction.HandledTraverseChildren

    @staticmethod
    def is_bidi_context_separator(element: HtmlElementNode) -> bool:
        from aspose.words_foss.rw.html.reader.htmlreader import HtmlReader
        return (element.namespace == nrxnamespaces.Vml) or (
            element.name in HtmlReader._HtmlReader__bidi_context_separator_elements)

    def process_html_tree(self, root: HtmlElementNode, resolveRootStyle: bool) -> None:
        enumerator = HtmlTreeEnumerator(root)
        while enumerator.move_next():
            current = enumerator.current
            if isinstance(current, HtmlElementNode):
                element_node = current
                resolve_style = (current is not root) or resolveRootStyle

                if enumerator.is_start:
                    if resolve_style:
                        self._HtmlReader__style_resolver.push_element(element_node, True)

                    if self.handle_element(element_node, True) != HandleNodeAction.HandledTraverseChildren:
                        enumerator.dont_enumerate_current_sub_tree()
                        # The current element won't be visited for the second time.
                        if resolve_style:
                            self._HtmlReader__style_resolver.pop_element()
                    else:
                        # A ::before pseudo-element becomes the first child of the current element.
                        self.process_pseudo_element(HtmlElementPart.Before)
                else:
                    # An ::after pseudo-element becomes the last child of the current element.
                    self.process_pseudo_element(HtmlElementPart.After)

                    self.handle_element(element_node, False)

                    if resolve_style:
                        self._HtmlReader__style_resolver.pop_element()

            elif isinstance(current, HtmlTextNode):
                text_node = current

                # Ignore last text node containing only whitespaces.
                if ((text_node.next_sibling is None) and
                        self._HtmlReader__style_resolver.is_block_level_element() and
                        not self.contains_meaningful_text(text_node)):
                    continue

                self.handle_text(text_node.text)

    def process_pseudo_element(self, part: HtmlElementPart) -> None:

        # ::before pseudo-elements on list items are handled by the list reader.
        is_list_item_marker = (
            (self._HtmlReader__style_resolver.current_element.element_name == "li") and
            (part == HtmlElementPart.Before))
        if is_list_item_marker:
            return

        # The part is switched even when its content is not processed, because switching updates CSS counters.
        if self._HtmlReader__style_resolver.switch_to_part(part, True):
            self.handle_text(self._HtmlReader__style_resolver.get_generated_content())
            self._HtmlReader__style_resolver.switch_to_part(HtmlElementPart.Element, False)