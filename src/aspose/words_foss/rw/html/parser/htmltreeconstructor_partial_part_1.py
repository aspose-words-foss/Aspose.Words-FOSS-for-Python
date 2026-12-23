from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
else:
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')


class HtmlTreeConstructor_partial_part_1:
    def check_name_of_opened_element(self, name: str, ns: str, index: int) -> bool:
        element = self.get_opened_element(index)
        return (element is not None) and (element.name == name) and (element.namespace == ns)

    def clear_stack_back_to_html_content(self) -> None:
        while not self.current_element_is_html_content():
            self._HtmlTreeConstructor__opened_elements.remove_last()

    def close_element(self, name: str) -> None:
        self.generate_implied_end_tags_except(name)
        self.pop_elements_until(name)

    def close_opened_dd_and_dt_elements(self) -> None:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if ((element.name == "dd") or (element.name == "dt")) and (element.namespace == w3cnamespaces.Xhtml):
                self.generate_implied_end_tags_except(element.name)
                self.pop_elements_until(element.name)
                return
            if self.is_in_special_category_except_address_div_p(element):
                return

    def close_opened_item_elements(self, name: str, ns: str) -> None:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if (element.name == name) and (element.namespace == ns):
                self.generate_implied_end_tags_except("li")
                self.pop_elements_until("li")
                return
            if self.is_in_special_category_except_address_div_p(element):
                return

    def close_paragraph_if_opened(self) -> None:
        if self.has_element_in_button_scope("p", w3cnamespaces.Xhtml):
            self.close_element("p")

    def current_element_is_html_content(self) -> bool:
        return (self.current_element_is_math_ml_text_integration_point()
                or self.current_element_is_html_integration_point()
                or self.current_element_is_in_html_namespace())

    def current_element_is_in_html_namespace(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return current_element.namespace == w3cnamespaces.Xhtml

    def current_element_is_math_ml_text_integration_point(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.MathML) and (
            (current_element.name == "mi")
            or (current_element.name == "mo")
            or (current_element.name == "mn")
            or (current_element.name == "ms")
            or (current_element.name == "mtext")
        )

    def current_element_is_root_html(self) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        current_element = opened.get_last()
        return ((current_element.namespace == w3cnamespaces.Xhtml)
                and (current_element.name == "html")
                and (opened.count == 1))

    def current_element_is_row_context(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            (current_element.name == "tr")
            or (current_element.name == "html")
        )

    def current_element_is_table_body_context(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            (current_element.name == "tbody")
            or (current_element.name == "tfoot")
            or (current_element.name == "thead")
            or (current_element.name == "html")
        )

    def current_element_is_table_context(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return (current_element.namespace == w3cnamespaces.Xhtml) and (
            (current_element.name == "table")
            or (current_element.name == "html")
        )

    def current_element_name_is_header(self) -> bool:
        current_element = self._HtmlTreeConstructor__opened_elements.get_last()
        return self.is_heading_element(current_element)

    def generate_implied_end_tags_except(self, excludedName: str) -> None:
        # There will be no infinite loop, because the "html" element is not in the list.
        while True:
            current_element = self._HtmlTreeConstructor__opened_elements.get_last()
            end_tag_is_implied = (
                (current_element.namespace == w3cnamespaces.Xhtml)
                and (current_element.name in ("dd", "dt", "li", "option", "optgroup", "p", "rp", "rt"))
            )
            end_tag_is_implied = end_tag_is_implied and (current_element.name != excludedName)
            if not end_tag_is_implied:
                break
            self._HtmlTreeConstructor__opened_elements.remove_last()

    def get_opened_element(self, index: int) -> HtmlElementNode:
        opened = self._HtmlTreeConstructor__opened_elements
        if (index >= 0) and (index < opened.count):
            return opened[index]
        else:
            return None

    def has_element_in_button_scope(self, name: str, ns: str) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if (element.name == name) and (element.namespace == ns):
                return True
            if self.is_scope_element(element):
                return False
            if (element.name == "button") and (element.namespace == ns):
                return False
        # Should never get here.
        return False

    def has_element_in_list_item_scope(self, name: str, ns: str) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if (element.name == name) and (element.namespace == ns):
                return True
            if self.is_scope_element(element):
                return False
            if ((element.name == "ol") or (element.name == "ul")) and (element.namespace == ns):
                return False
        # Should never get here.
        return False

    def has_heading_element_in_scope(self) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if self.is_heading_element(element):
                return True
            if self.is_scope_element(element):
                return False
        # Should never get here.
        return False

    def has_table_cell_element_in_table_scope(self) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        for i in range(opened.count - 1, -1, -1):
            element = opened[i]
            if ((element.name == "td") or (element.name == "th")) and (element.namespace == w3cnamespaces.Xhtml):
                return True
            if ((element.name == "html") or (element.name == "table")) and (element.namespace == w3cnamespaces.Xhtml):
                return False
        # Should never get here.
        return False

    @staticmethod
    def is_heading_element(element: HtmlElementNode) -> bool:
        if element.namespace == w3cnamespaces.Xhtml:
            return (
                (element.name == "h1")
                or (element.name == "h2")
                or (element.name == "h3")
                or (element.name == "h4")
                or (element.name == "h5")
                or (element.name == "h6")
            )
        else:
            return False

    @staticmethod
    def is_in_special_category(element: HtmlElementNode) -> bool:
        name = element.name
        if name in (
            "address", "applet", "area", "article", "aside", "base", "basefont", "bgsound",
            "blockquote", "body", "br", "button", "caption", "center", "col", "colgroup",
            "command", "dd", "details", "dir", "div", "dl", "dt", "embed", "fieldset",
            "figcaption", "figure", "footer", "form", "frame", "frameset", "h1", "h2", "h3",
            "h4", "h5", "h6", "head", "header", "hgroup", "hr", "html", "iframe", "img",
            "input", "isindex", "li", "link", "listing", "marquee", "menu", "meta", "nav",
            "noembed", "noframes", "noscript", "object", "ol", "p", "param", "plaintext",
            "pre", "script", "section", "select", "source", "style", "summary", "table",
            "tbody", "td", "textarea", "tfoot", "th", "thead", "tr", "track", "ul", "wbr", "xmp",
        ):
            return element.namespace == w3cnamespaces.Xhtml
        if name in ("mi", "mo", "mn", "ms", "mtext"):
            return element.namespace == w3cnamespaces.MathML
        if name in ("foreignObject", "desc"):
            return element.namespace == w3cnamespaces.Svg
        if name == "title":
            return (element.namespace == w3cnamespaces.Xhtml) or (element.namespace == w3cnamespaces.Svg)
        return False

    @staticmethod
    def is_in_special_category_except_address_div_p(element: HtmlElementNode) -> bool:
        # The namespace is checked in the first method.
        return (
            HtmlTreeConstructor_partial_part_1.is_in_special_category(element)
            and (element.name != "address")
            and (element.name != "div")
            and (element.name != "p")
        )

    def pop_elements_until(self, name: str) -> None:
        opened = self._HtmlTreeConstructor__opened_elements
        while not opened.is_empty:
            popped_element = opened.get_last()
            opened.remove_last()
            if popped_element.name == name:
                return
        # Should not get here.

    def pop_elements_until_cell(self) -> None:
        opened = self._HtmlTreeConstructor__opened_elements
        while not opened.is_empty:
            popped_element = opened.get_last()
            opened.remove_last()
            if (popped_element.name == "td") or (popped_element.name == "th"):
                return
        # Should not get here.

    def pop_elements_until_heading(self) -> None:
        opened = self._HtmlTreeConstructor__opened_elements
        while not opened.is_empty:
            popped_element = opened.get_last()
            opened.remove_last()
            if self.is_heading_element(popped_element):
                return
        # Should not get here.

    def previous_element_is_optgroup(self) -> bool:
        opened = self._HtmlTreeConstructor__opened_elements
        if opened.count > 1:
            element = opened[opened.count - 2]
            return (element.namespace == w3cnamespaces.Xhtml) and (element.name == "optgroup")
        else:
            return False