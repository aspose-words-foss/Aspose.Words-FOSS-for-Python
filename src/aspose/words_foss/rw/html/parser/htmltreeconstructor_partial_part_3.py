from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import w3cnamespaces
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
else:
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')


class HtmlTreeConstructor_partial_part_3:
    def clear_stack_back_to_row_context(self) -> None:
        while not self.current_element_is_row_context():
            self._HtmlTreeConstructor__opened_elements.remove_last()

    def clear_stack_back_to_table_body_context(self) -> None:
        while not self.current_element_is_table_body_context():
            self._HtmlTreeConstructor__opened_elements.remove_last()

    def current_element_is_frameset(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            current_element.name == "frameset"
        )

    def current_element_is_optgroup(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            current_element.name == "optgroup"
        )

    def current_element_is_option(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            current_element.name == "option"
        )

    def has_element_in_select_scope(self, name: str, ns: str) -> bool:
        opened_elements = self._HtmlTreeConstructor__opened_elements
        for i in range(opened_elements.count - 1, -1, -1):
            element = opened_elements[i]
            if element.name == name and element.namespace == ns:
                return True
            # The following conditions are exclusive.
            # The scope consists of ALL elements EXCEPT 'option' and 'optgroup'.
            if (
                (element.name != "option" and element.name != "optgroup")
                or element.namespace != w3cnamespaces.Xhtml
            ):
                return False
        # Should never get here.
        return False

    def has_element_in_table_scope(self, name: str, ns: str) -> bool:
        opened_elements = self._HtmlTreeConstructor__opened_elements
        for i in range(opened_elements.count - 1, -1, -1):
            element = opened_elements[i]
            if element.name == name and element.namespace == ns:
                return True
            if element.name in ("html", "table") and element.namespace == w3cnamespaces.Xhtml:
                return False
        # Should never get here.
        return False

    def has_table_body_element_in_table_scope(self) -> bool:
        opened_elements = self._HtmlTreeConstructor__opened_elements
        for i in range(opened_elements.count - 1, -1, -1):
            element = opened_elements[i]
            if element.name in ("tbody", "tfoot", "thead") and element.namespace == w3cnamespaces.Xhtml:
                return True
            if element.name in ("html", "table") and element.namespace == w3cnamespaces.Xhtml:
                return False
        # Should never get here.
        return False

    def process_end_of_file(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        reprocess_token = True
        while reprocess_token:
            reprocess_token = False
            mode = self._HtmlTreeConstructor__insertion_mode
            if mode == HtmlTreeConstructor.InsertionMode.Initial:
                # If the source of the HTML document is the 'srcdoc' attribute of an IFRAME element, the document should be
                # switched to the Standards mode. But the IFRAME 'srcdoc' attribute is not supported now.
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHtml
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.BeforeHtml:
                self._HtmlTreeConstructor__root_element = self.create_element(
                    "html", w3cnamespaces.Xhtml, HtmlAttributeCollection(), True
                )
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHead
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.BeforeHead:
                self._HtmlTreeConstructor__head_element = self.insert_html_element(
                    "head", HtmlAttributeCollection(), True, False
                )
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InHead:
                self._HtmlTreeConstructor__opened_elements.remove_last()
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterHead
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InHeadNoscript:
                self._HtmlTreeConstructor__opened_elements.remove_last()
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.AfterHead:
                self.insert_html_element("body", HtmlAttributeCollection(), True, False)
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.Text:
                self._HtmlTreeConstructor__opened_elements.remove_last()
                self._HtmlTreeConstructor__insertion_mode = self._HtmlTreeConstructor__original_insertion_mode
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InTableText:
                self.insert_pending_characters()
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InColumnGroup:
                opened_elements = self._HtmlTreeConstructor__opened_elements
                if opened_elements.count == 1:
                    opened_elements.clear()
                else:
                    opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                    reprocess_token = True
            elif mode in (
                HtmlTreeConstructor.InsertionMode.InBody,
                HtmlTreeConstructor.InsertionMode.InTable,
                HtmlTreeConstructor.InsertionMode.InCaption,
                HtmlTreeConstructor.InsertionMode.InTableBody,
                HtmlTreeConstructor.InsertionMode.InRow,
                HtmlTreeConstructor.InsertionMode.InCell,
                HtmlTreeConstructor.InsertionMode.InSelect,
                HtmlTreeConstructor.InsertionMode.InSelectInTable,
                HtmlTreeConstructor.InsertionMode.AfterBody,
                HtmlTreeConstructor.InsertionMode.InFrameset,
                HtmlTreeConstructor.InsertionMode.AfterFrameset,
                HtmlTreeConstructor.InsertionMode.AfterAfterBody,
                HtmlTreeConstructor.InsertionMode.AfterAfterFrameset,
            ):
                self._HtmlTreeConstructor__opened_elements.clear()
            else:
                raise InvalidOperationException("Unknown insertion mode.")

    def process_end_tag(self, tag: HtmlTagToken) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        reprocess_token = True
        while reprocess_token:
            reprocess_token = False
            mode = self._HtmlTreeConstructor__insertion_mode
            if mode == HtmlTreeConstructor.InsertionMode.Initial:
                # If the source of the HTML document is the 'srcdoc' attribute of an IFRAME element, the document should be
                # switched to the Standards mode. But the IFRAME 'srcdoc' attribute is not supported now.
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHtml
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.BeforeHtml:
                if tag.name in ("head", "body", "html", "br"):
                    self._HtmlTreeConstructor__root_element = self.create_element(
                        "html", w3cnamespaces.Xhtml, HtmlAttributeCollection(), True
                    )
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHead
                    reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.BeforeHead:
                if tag.name in ("head", "body", "html", "br"):
                    self._HtmlTreeConstructor__head_element = self.insert_html_element(
                        "head", HtmlAttributeCollection(), True, False
                    )
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                    reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InHead:
                if tag.name == "head":
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterHead
                elif tag.name in ("body", "html", "br"):
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterHead
                    reprocess_token = True
                else:
                    # Other end tags are ignored inside <head> elements.
                    pass
            elif mode == HtmlTreeConstructor.InsertionMode.InHeadNoscript:
                if tag.name == "noscript":
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                elif tag.name == "br":
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                    reprocess_token = True
                else:
                    # Other end tags are ignored inside <noscript> elements.
                    pass
            elif mode == HtmlTreeConstructor.InsertionMode.AfterHead:
                if tag.name in ("body", "html", "br"):
                    self.insert_html_element("body", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                    reprocess_token = True
                else:
                    # Other end tags are ignored between <head> and <body> elements.
                    pass
            elif mode == HtmlTreeConstructor.InsertionMode.InBody:
                reprocess_token = self.process_end_tag_in_body(tag, False)
            elif mode == HtmlTreeConstructor.InsertionMode.Text:
                self._HtmlTreeConstructor__opened_elements.remove_last()
                self._HtmlTreeConstructor__insertion_mode = self._HtmlTreeConstructor__original_insertion_mode
            elif mode == HtmlTreeConstructor.InsertionMode.InTable:
                reprocess_token = self.process_end_tag_in_table(tag)
            elif mode == HtmlTreeConstructor.InsertionMode.InTableText:
                self.insert_pending_characters()
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InCaption:
                if tag.name == "caption":
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.generate_implied_end_tags()
                        self.pop_elements_until("caption")
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                elif tag.name == "table":
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.generate_implied_end_tags()
                        self.pop_elements_until("caption")
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True
                elif tag.name in (
                    "body", "col", "colgroup", "html", "tbody", "td", "tfoot", "th", "thead", "tr"
                ):
                    # Ignore the token.
                    pass
                else:
                    reprocess_token = self.process_end_tag_in_body(tag, False)
            elif mode == HtmlTreeConstructor.InsertionMode.InColumnGroup:
                if tag.name == "colgroup":
                    if not self.current_element_is_root_html():
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                elif tag.name == "col":
                    # Ignore the token.
                    pass
                else:
                    if not self.current_element_is_root_html():
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InTableBody:
                if tag.name in ("tbody", "tfoot", "thead"):
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.clear_stack_back_to_table_body_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                elif tag.name == "table":
                    if self.has_table_body_element_in_table_scope():
                        self.clear_stack_back_to_table_body_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True
                elif tag.name in (
                    "body", "caption", "col", "colgroup", "html", "td", "th", "tr"
                ):
                    # Ignore the token.
                    pass
                else:
                    reprocess_token = self.process_end_tag_in_table(tag)
            elif mode == HtmlTreeConstructor.InsertionMode.InRow:
                if tag.name == "tr":
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.clear_stack_back_to_row_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
                elif tag.name == "table":
                    if self.has_element_in_table_scope("tr", w3cnamespaces.Xhtml):
                        self.clear_stack_back_to_row_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
                        reprocess_token = True
                elif tag.name in ("tbody", "tfoot", "thead"):
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        if self.has_element_in_table_scope("tr", w3cnamespaces.Xhtml):
                            self.clear_stack_back_to_row_context()
                            self._HtmlTreeConstructor__opened_elements.remove_last()
                            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
                        reprocess_token = True
                elif tag.name in ("body", "caption", "col", "colgroup", "html", "td", "th"):
                    # Ignore the token.
                    pass
                else:
                    reprocess_token = self.process_end_tag_in_table(tag)
            elif mode == HtmlTreeConstructor.InsertionMode.InCell:
                if tag.name in ("td", "th"):
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.generate_implied_end_tags()
                        self.pop_elements_until_cell()
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                elif tag.name in ("body", "caption", "col", "colgroup", "html"):
                    # Ignore the token.
                    pass
                elif tag.name in ("table", "tbody", "tfoot", "thead", "tr"):
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        self.generate_implied_end_tags()
                        self.pop_elements_until_cell()
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                        reprocess_token = True
                else:
                    reprocess_token = self.process_end_tag_in_body(tag, False)
            elif mode == HtmlTreeConstructor.InsertionMode.InSelect:
                self.process_end_tag_in_select(tag)
            elif mode == HtmlTreeConstructor.InsertionMode.InSelectInTable:
                if tag.name in ("caption", "table", "tbody", "tfoot", "thead", "tr", "td", "th"):
                    if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                        if self.has_element_in_select_scope("select", w3cnamespaces.Xhtml):
                            self.pop_elements_until("select")
                            self.reset_insertion_mode_appropriately()
                        reprocess_token = True
                else:
                    self.process_end_tag_in_select(tag)
            elif mode == HtmlTreeConstructor.InsertionMode.AfterBody:
                if tag.name == "html":
                    # If the HTML document being parsed is a fragment, the token should be ignored, but parsing
                    # of HTML fragments is not supported now.
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterAfterBody
                else:
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                    reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.InFrameset:
                if tag.name == "frameset":
                    if not self.current_element_is_root_html():
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        # The following code block must not be executed during parsing of HTML fragments,
                        # but parsing of HTML fragments is not currently supported, and the block is always executed.
                        if not self.current_element_is_frameset():
                            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterFrameset
                else:
                    # Ignore the token.
                    pass
            elif mode == HtmlTreeConstructor.InsertionMode.AfterFrameset:
                if tag.name == "html":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterAfterFrameset
                else:
                    # Ignore the token.
                    pass
            elif mode == HtmlTreeConstructor.InsertionMode.AfterAfterBody:
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                reprocess_token = True
            elif mode == HtmlTreeConstructor.InsertionMode.AfterAfterFrameset:
                # Ignore the token.
                pass
            else:
                raise InvalidOperationException("Unknown insertion mode.")

    def process_end_tag_in_foreign_content(self, tag: HtmlTagToken) -> None:
        opened_elements = self._HtmlTreeConstructor__opened_elements
        # The element name might be adjusted from lowercase to mixed case, and tag names are always lowercase.
        if opened_elements.get_last().name.lower() == tag.name:
            # Normal case. The end tag matches the current opened element.
            opened_elements.remove_last()
        else:
            # Error case. The end tag does not match the current opened element.
            # Try to find an opened element for the ened tag. Maybe fall out of foreign context in process.

            # The current element has just been examined, and the loop skips it.
            for i in range(opened_elements.count - 2, -1, -1):
                node = opened_elements[i]

                if node.namespace == w3cnamespaces.Xhtml:
                    # Fall out of foreign context back into HTML context.
                    self.process_end_tag(tag)
                    break

                # The element name might be adjusted from lowercase to mixed case, and tag names are always lowercase.
                if node.name.lower() == tag.name:
                    # Found an opened element that matches the end tag. Close the element.
                    opened_elements.remove_range(i)
                    break

    def process_end_tag_in_select(self, tag: HtmlTagToken) -> None:
        if tag.name == "optgroup":
            if self.current_element_is_option() and self.previous_element_is_optgroup():
                self._HtmlTreeConstructor__opened_elements.remove_last()
            if self.current_element_is_optgroup():
                self._HtmlTreeConstructor__opened_elements.remove_last()
        elif tag.name == "option":
            if self.current_element_is_option():
                self._HtmlTreeConstructor__opened_elements.remove_last()
        elif tag.name == "select":
            if self.has_element_in_select_scope("select", w3cnamespaces.Xhtml):
                self.pop_elements_until("select")
                self.reset_insertion_mode_appropriately()
        else:
            # Ignore the token.
            pass

    def process_end_tag_in_table(self, tag: HtmlTagToken) -> bool:
        reprocess_token = False

        if tag.name == "table":
            if self.has_element_in_table_scope(tag.name, w3cnamespaces.Xhtml):
                self.pop_elements_until("table")
                self.reset_insertion_mode_appropriately()
        elif tag.name in (
            "body", "caption", "col", "colgroup", "html", "tbody", "td", "tfoot", "th", "thead", "tr"
        ):
            # Ignore the token.
            pass
        else:
            reprocess_token = self.process_end_tag_in_body(tag, True)

        return reprocess_token

    def reset_insertion_mode_appropriately(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        # The algorithm is described here:
        # http://www.w3.org/TR/html5/syntax.html#reset-the-insertion-mode-appropriately

        opened_elements = self._HtmlTreeConstructor__opened_elements
        for i in range(opened_elements.count - 1, -1, -1):
            # If the HTML document being parsed is a fragment, the context element should be used instead of
            # the first opened element, but parsing of HTML fragments is not supported now.

            node = opened_elements[i]
            if node.namespace == w3cnamespaces.Xhtml:
                name = node.name
                if name == "select":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InSelect
                    return
                if name in ("td", "th") and i > 0:
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InCell
                    return
                if name == "tr":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                    return
                if name in ("tbody", "thead", "tfoot"):
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
                    return
                if name == "caption":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InCaption
                    return
                if name == "colgroup":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InColumnGroup
                    return
                if name == "table":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                    return
                if name in ("head", "body"):
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                    return
                if name == "frameset":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InFrameset
                    return
                if name == "html":
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHead
                    return
                # Other elements don't require special processing; they reset the insertion mode to 'in body'.
        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody