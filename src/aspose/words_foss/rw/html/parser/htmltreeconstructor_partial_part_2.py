from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import w3cnamespaces
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
    from aspose.words_foss.rw.html.parser.htmltext import HtmlText
    from aspose.words_foss.rw.html.parser.tokens.htmltexttoken import HtmlTextToken
else:
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlText = _lazy_import(globals(), 'HtmlText', 'aspose.words_foss.rw.html.parser.htmltext', 'HtmlText')


class HtmlTreeConstructor_partial_part_2:
    def close_formatting_element(self, name: str) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        # The algorithm is described here:
        # http://www.w3.org/TR/html5/syntax.html#adoptionAgency

        active = self._HtmlTreeConstructor__active_formatting_elements
        opened = self._HtmlTreeConstructor__opened_elements

        # Steps 1 - 3.
        max_outer_loop_count = 8
        for outer_loop_counter in range(max_outer_loop_count):
            # Step 4.
            formatting_element = active.find_in_current_scope(name)
            if formatting_element is None:
                self.close_other_element(name)
                return

            index = opened.index_of(formatting_element)
            if index < 0:
                active.remove(formatting_element)
                return

            if not self.has_element_in_scope(formatting_element):
                return

            # Step 5.
            furthest_block = None
            furthest_block_index = -1
            for i in range(index + 1, opened.count):
                item = opened[i]
                if HtmlTreeConstructor.is_in_special_category(item):
                    furthest_block = item
                    furthest_block_index = i
                    break

            # Step 6.
            if furthest_block is None:
                opened.remove_range(index)
                active.remove(formatting_element)
                return

            # Step 7.
            # The first element is 'html'.
            common_ancestor = opened[index - 1]

            # Step 8.
            bookmark = active.index_of(formatting_element)

            # Step 9.
            node_index = furthest_block_index
            last_node = furthest_block

            # Steps 9.1 - 9.3.
            max_inner_loop_count = 3
            for inner_loop_counter in range(max_inner_loop_count):
                # Step 9.4.
                node_index -= 1
                node = opened[node_index]

                # Step 9.5.
                node_index_in_list_of_active_formatting_elements = active.index_of(node)
                if node_index_in_list_of_active_formatting_elements < 0:
                    opened.remove(node)
                    continue

                # Step 9.6.
                if node is formatting_element:
                    break

                # Step 9.7.
                new_node = self.create_element(node.name, node.namespace, node.attributes, False)
                active.replace(node_index_in_list_of_active_formatting_elements, new_node)
                opened[node_index] = new_node
                node = new_node

                # Step 9.8.
                if last_node is furthest_block:
                    bookmark = node_index_in_list_of_active_formatting_elements

                # 9.9.
                if last_node.parent is not None:
                    last_node.parent.children.remove(last_node)
                node.children.add(last_node)

                # 9.10.
                last_node = node

            # Step 10.
            if last_node.parent is not None:
                last_node.parent.children.remove(last_node)
            if HtmlTreeConstructor.is_table_section(common_ancestor):
                self.insert_into_foster_parent(last_node)
            else:
                common_ancestor.children.add(last_node)

            # Step 11.
            new_formatting_element = self.create_element(
                formatting_element.name, formatting_element.namespace, formatting_element.attributes, False)

            # Step 12.
            new_formatting_element.children.move_range(furthest_block.children)

            # Step 13.
            furthest_block.children.add(new_formatting_element)

            # Step 14.
            active.remove(formatting_element)
            active.insert(bookmark, new_formatting_element)

            # Step 15.
            opened.remove(formatting_element)
            furthest_block_index = opened.index_of(furthest_block)
            opened.insert(furthest_block_index + 1, new_formatting_element)

    def close_opened_elements(self, name: str) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if element.name == name:
                self.generate_implied_end_tags_except(name)
                self.pop_elements_until(name)
                return
            if HtmlTreeConstructor.is_in_special_category(element):
                return

    def close_other_element(self, name: str) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            item = opened[i]
            if item.name == name:
                self.generate_implied_end_tags_except(name)
                opened.remove_range(i)
                break
            elif HtmlTreeConstructor.is_in_special_category(item):
                break

    def generate_implied_end_tags(self) -> None:
        # An element's name cannot be empty, so an empty string here means "do not exclude any names".
        self.generate_implied_end_tags_except("")

    @overload
    def has_element_in_scope(self, name: str, ns: str, /) -> bool: ...
    @overload
    def has_element_in_scope(self, element: HtmlElementNode, /) -> bool: ...
    def has_element_in_scope(self, name: str | HtmlElementNode, ns: str = ..., /) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        if isinstance(name, HtmlElementNode):
            element_to_find = name
            for i in range(opened.count - 1, -1, -1):
                item = opened[i]
                if item is element_to_find:
                    return True
                if self.is_scope_element(item):
                    return False
        else:
            for i in range(opened.count - 1, -1, -1):
                element = opened[i]
                if element.name == name and element.namespace == ns:
                    return True
                if self.is_scope_element(element):
                    return False
        # Should never get here.
        return False

    def insert_pending_characters(self) -> None:
        pending = self._HtmlTreeConstructor__pending_table_characters
        if pending.contains_anything_but_whitespace():
            self.reconstruct_active_formatting_elements(True)
            if self.current_element_is_table_section():
                self.insert_into_foster_parent(pending)
            else:
                self.insert_into_current_node(pending)
            self._HtmlTreeConstructor__frameset_ok = False
        else:
            self.insert_into_current_node(pending)
        self._HtmlTreeConstructor__insertion_mode = self._HtmlTreeConstructor__original_insertion_mode

    def parse_raw_text(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        self._HtmlTreeConstructor__tokenizer.switch_to_rawtext_state()
        self._HtmlTreeConstructor__original_insertion_mode = self._HtmlTreeConstructor__insertion_mode
        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.Text

    def parse_rcdata(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        self._HtmlTreeConstructor__tokenizer.switch_to_rcdata_state()
        self._HtmlTreeConstructor__original_insertion_mode = self._HtmlTreeConstructor__insertion_mode
        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.Text

    def parse_script_data(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        self._HtmlTreeConstructor__tokenizer.switch_to_script_data_state()
        self._HtmlTreeConstructor__original_insertion_mode = self._HtmlTreeConstructor__insertion_mode
        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.Text

    def process_end_tag_in_body(self, tag: HtmlTagToken, fosterParent: bool) -> bool:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        InsertionMode = HtmlTreeConstructor.InsertionMode
        reprocess_token = False
        name = tag.name

        if name == "body":
            if self.has_element_in_scope("body", w3cnamespaces.Xhtml):
                self._HtmlTreeConstructor__insertion_mode = InsertionMode.AfterBody
        elif name == "html":
            if self.has_element_in_scope("body", w3cnamespaces.Xhtml):
                self._HtmlTreeConstructor__insertion_mode = InsertionMode.AfterBody
                reprocess_token = True
        elif name in (
            "address", "article", "aside", "blockquote", "button", "center", "details", "dialog",
            "dir", "div", "dl", "fieldset", "figcaption", "figure", "footer", "header", "hgroup",
            "listing", "menu", "nav", "ol", "pre", "section", "summary", "ul",
        ):
            if self.has_element_in_scope(name, w3cnamespaces.Xhtml):
                self.generate_implied_end_tags()
                self.pop_elements_until(name)
        elif name == "form":
            form_element = self._HtmlTreeConstructor__form_element
            self._HtmlTreeConstructor__form_element = None
            if form_element is not None and self.has_element_in_scope(form_element):
                self.generate_implied_end_tags()
                self._HtmlTreeConstructor__opened_elements.remove(form_element)
        elif name == "p":
            if self.has_element_in_button_scope(name, w3cnamespaces.Xhtml):
                self.close_element(name)
            else:
                self.insert_html_element("p", HtmlAttributeCollection(), True, fosterParent)
                reprocess_token = True
        elif name == "li":
            if self.has_element_in_list_item_scope(name, w3cnamespaces.Xhtml):
                self.close_element(name)
        elif name in ("dd", "dt"):
            if self.has_element_in_scope(name, w3cnamespaces.Xhtml):
                self.close_element(name)
        elif name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            if self.has_heading_element_in_scope():
                self.generate_implied_end_tags()
                self.pop_elements_until_heading()
        elif name in (
            "a", "b", "big", "code", "em", "font", "i", "nobr", "s", "small", "strike",
            "strong", "tt", "u",
        ):
            self.close_formatting_element(name)
        elif name in ("applet", "marquee", "object"):
            if self.has_element_in_scope(name, w3cnamespaces.Xhtml):
                self.generate_implied_end_tags()
                self.pop_elements_until(name)
                self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
        elif name == "br":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(name, HtmlAttributeCollection(), False, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
        else:
            self.close_opened_elements(name)

        return reprocess_token

    def process_text(self, text: HtmlTextToken) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        InsertionMode = HtmlTreeConstructor.InsertionMode

        processed_text = HtmlText(text.text)

        if self._HtmlTreeConstructor__remove_first_lf_from_text:
            processed_text.remove_leading_line_feed_char()
            self._HtmlTreeConstructor__remove_first_lf_from_text = False
            if processed_text.is_empty:
                return

        reprocess_token = True
        while reprocess_token:
            reprocess_token = False
            mode = self._HtmlTreeConstructor__insertion_mode

            if mode == InsertionMode.Initial:
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    # If the source of the HTML document is the 'srcdoc' attribute of an IFRAME element, the document should be
                    # switched to the Standards mode. But the IFRAME 'srcdoc' attribute is not supported now.
                    self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.BeforeHtml
                    reprocess_token = True

            elif mode == InsertionMode.BeforeHtml:
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__root_element = self.create_element(
                        "html", w3cnamespaces.Xhtml, HtmlAttributeCollection(), True)
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.BeforeHead
                    reprocess_token = True

            elif mode == InsertionMode.BeforeHead:
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__head_element = self.insert_html_element(
                        "head", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.InHead
                    reprocess_token = True

            elif mode == InsertionMode.InHead:
                leading_whitespace = processed_text.get_leading_whitespace()
                if leading_whitespace != '':
                    self.insert_into_current_node(leading_whitespace)
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.AfterHead
                    reprocess_token = True

            elif mode == InsertionMode.InHeadNoscript:
                leading_whitespace = processed_text.get_leading_whitespace()
                if leading_whitespace != '':
                    self.insert_into_current_node(leading_whitespace)
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.InHead
                    reprocess_token = True

            elif mode == InsertionMode.AfterHead:
                leading_whitespace = processed_text.get_leading_whitespace()
                if leading_whitespace != '':
                    self.insert_into_current_node(leading_whitespace)
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self.insert_html_element("body", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.InBody
                    reprocess_token = True

            elif mode in (InsertionMode.InBody, InsertionMode.InCaption, InsertionMode.InCell):
                processed_text.strip_null_characters()
                if not processed_text.is_empty:
                    self.reconstruct_active_formatting_elements(False)
                    self.insert_into_current_node(processed_text)
                    if processed_text.contains_anything_but_whitespace():
                        self._HtmlTreeConstructor__frameset_ok = False

            elif mode == InsertionMode.Text:
                if not processed_text.is_empty:
                    self.insert_into_current_node(processed_text)

            elif mode in (InsertionMode.InTable, InsertionMode.InTableBody, InsertionMode.InRow):
                if self.current_element_is_table_section():
                    self._HtmlTreeConstructor__pending_table_characters.clear()
                    self._HtmlTreeConstructor__original_insertion_mode = self._HtmlTreeConstructor__insertion_mode
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.InTableText
                    reprocess_token = True
                else:
                    processed_text.strip_null_characters()
                    if not processed_text.is_empty:
                        self.reconstruct_active_formatting_elements(False)
                        self.insert_into_current_node(processed_text)
                        if processed_text.contains_anything_but_whitespace():
                            self._HtmlTreeConstructor__frameset_ok = False

            elif mode == InsertionMode.InTableText:
                processed_text.strip_null_characters()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__pending_table_characters.append(processed_text)

            elif mode == InsertionMode.InColumnGroup:
                leading_whitespace = processed_text.get_leading_whitespace()
                if leading_whitespace != '':
                    self.insert_into_current_node(leading_whitespace)
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    if self._HtmlTreeConstructor__opened_elements.count > 1:
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = InsertionMode.InTable
                        reprocess_token = True

            elif mode in (InsertionMode.InSelect, InsertionMode.InSelectInTable):
                processed_text.strip_null_characters()
                if not processed_text.is_empty:
                    self.insert_into_current_node(processed_text)

            elif mode in (InsertionMode.AfterBody, InsertionMode.AfterAfterBody):
                leading_whitespace = processed_text.get_leading_whitespace()
                if leading_whitespace != '':
                    self.reconstruct_active_formatting_elements(False)
                    self.insert_into_current_node(leading_whitespace)
                    self._HtmlTreeConstructor__frameset_ok = True
                processed_text.trim_leading_whitespace()
                if not processed_text.is_empty:
                    self._HtmlTreeConstructor__insertion_mode = InsertionMode.InBody
                    reprocess_token = True

            elif mode in (InsertionMode.InFrameset, InsertionMode.AfterFrameset, InsertionMode.AfterAfterFrameset):
                whitespaces = processed_text.get_all_whitespaces()
                if whitespaces != '':
                    self.reconstruct_active_formatting_elements(False)
                    self.insert_into_current_node(whitespaces)
                processed_text.clear()

            else:
                raise InvalidOperationException("Unknown insertion mode.")

    def process_text_in_foreign_content(self, text: HtmlTextToken) -> None:
        processed_text = HtmlText(text.text)
        if processed_text.contains_anything_but_whitespace_or_null():
            self._HtmlTreeConstructor__frameset_ok = False
        processed_text.replace_null_characters()
        self.insert_into_current_node(processed_text)