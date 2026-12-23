from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.parser.htmlattribute import HtmlAttribute
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
else:
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    HtmlAttribute = _lazy_import(globals(), 'HtmlAttribute', 'aspose.words_foss.rw.html.parser.htmlattribute', 'HtmlAttribute')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')


class HtmlTreeConstructor_partial_part_4:
    def add_attributes_to_html_element(self, attributes: HtmlAttributeCollection) -> None:
        self.add_attributes_to_opened_element(attributes, 0)

    def clear_stack_back_to_table_context(self) -> None:
        while not self.current_element_is_table_context():
            self._HtmlTreeConstructor__opened_elements.remove_last()

    @staticmethod
    def has_color_face_or_size_attribute(attributes: HtmlAttributeCollection) -> bool:
        return (
            (attributes["color"] is not None)
            or (attributes["face"] is not None)
            or (attributes["size"] is not None)
        )

    def process_start_tag_in_body(self, tag: HtmlTagToken, fosterParent: bool) -> bool:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        reprocessToken = False

        # Check if the current tag starts with the VML prefix.
        vmlElementName = self.get_local_vml_name(tag.name)
        if vmlElementName != tag.name:
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_element(
                tag.name,
                nrxnamespaces.Vml,
                tag.attributes,
                not tag.is_self_closing,
                fosterParent,
            )
            return False

        tag_name = tag.name
        if tag_name == "html":
            self.add_attributes_to_html_element(tag.attributes)
        elif tag_name in (
            "base",
            "basefont",
            "bgsound",
            "command",
            "link",
            "meta",
            "noframes",
            "script",
            "style",
            "title",
        ):
            reprocessToken = self.process_start_tag_in_head(tag, fosterParent)
        elif tag_name == "body":
            if self.check_name_of_opened_element("body", w3cnamespaces.Xhtml, 1):
                self._HtmlTreeConstructor__frameset_ok = False
                self.add_attributes_to_opened_element(tag.attributes, 1)
        elif tag_name == "frameset":
            if (
                self.check_name_of_opened_element("body", w3cnamespaces.Xhtml, 1)
                and self._HtmlTreeConstructor__frameset_ok
            ):
                body_element = self.get_opened_element(1)
                if body_element.parent is not None:
                    body_element.parent.children.remove(body_element)

                # Pop all opened elements but the root "html" element.
                self._HtmlTreeConstructor__opened_elements.remove_range(1)

                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InFrameset
        elif tag_name in (
            "address",
            "article",
            "aside",
            "blockquote",
            "center",
            "details",
            "dialog",
            "dir",
            "div",
            "dl",
            "fieldset",
            "figcaption",
            "figure",
            "footer",
            "header",
            "hgroup",
            "menu",
            "nav",
            "ol",
            "p",
            "section",
            "summary",
            "ul",
        ):
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.close_paragraph_if_opened()
            if self.current_element_name_is_header():
                self._HtmlTreeConstructor__opened_elements.remove_last()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name in ("pre", "listing"):
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__remove_first_lf_from_text = True
            self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "form":
            if self._HtmlTreeConstructor__form_element is None:
                self.close_paragraph_if_opened()
                self._HtmlTreeConstructor__form_element = self.insert_html_element(
                    tag.name, tag.attributes, True, fosterParent
                )
        elif tag_name == "li":
            self._HtmlTreeConstructor__frameset_ok = False
            self.close_opened_item_elements("li", w3cnamespaces.Xhtml)
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name in ("dd", "dt"):
            self._HtmlTreeConstructor__frameset_ok = False
            self.close_opened_dd_and_dt_elements()
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name == "plaintext":
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__tokenizer.switch_to_plaintext_state()
        elif tag_name == "button":
            if self.has_element_in_scope("button", w3cnamespaces.Xhtml):
                self.generate_implied_end_tags()
                self.pop_elements_until("button")
                reprocessToken = True
            else:
                self.reconstruct_active_formatting_elements(fosterParent)
                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
                self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "a":
            active_element = self._HtmlTreeConstructor__active_formatting_elements.find_in_current_scope("a")
            if active_element is not None:
                self.close_formatting_element("a")
                self._HtmlTreeConstructor__active_formatting_elements.remove(active_element)
                self._HtmlTreeConstructor__opened_elements.remove(active_element)
            self.reconstruct_active_formatting_elements(fosterParent)
            html_element = self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__active_formatting_elements.add(html_element)
        elif tag_name in (
            "b",
            "big",
            "code",
            "em",
            "font",
            "i",
            "s",
            "small",
            "strike",
            "strong",
            "tt",
            "u",
        ):
            self.reconstruct_active_formatting_elements(fosterParent)
            html_element = self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__active_formatting_elements.add(html_element)
        elif tag_name == "nobr":
            self.reconstruct_active_formatting_elements(fosterParent)
            if self.has_element_in_scope("nobr", w3cnamespaces.Xhtml):
                self.close_formatting_element("nobr")
                self.reconstruct_active_formatting_elements(fosterParent)
            html_element = self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__active_formatting_elements.add(html_element)
        elif tag_name in ("applet", "marquee", "object"):
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__active_formatting_elements.open_new_scope()
            self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "table":
            if self._HtmlTreeConstructor__document_mode != HtmlDocumentMode.Quirks:
                self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
        elif tag_name in ("area", "br", "embed", "img", "keygen", "wbr"):
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "image":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element("img", tag.attributes, False, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "input":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
            type_attribute = tag.attributes["type"]
            if (type_attribute is None) or ((type_attribute.value or "").upper() != "HIDDEN"):
                self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name in ("param", "source", "track"):
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
        elif tag_name == "hr":
            self.close_paragraph_if_opened()
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "isindex":
            if self._HtmlTreeConstructor__form_element is None:
                self.close_paragraph_if_opened()

                form_attributes = HtmlAttributeCollection()
                action_attribute = tag.attributes["action"]
                if action_attribute is not None:
                    form_attributes.add(action_attribute)
                self._HtmlTreeConstructor__form_element = self.insert_html_element(
                    "form", form_attributes, True, fosterParent
                )

                self.insert_html_element("hr", HtmlAttributeCollection(), False, False)
                self.reconstruct_active_formatting_elements(False)
                self.insert_html_element("label", HtmlAttributeCollection(), True, False)

                prompt_attribute = tag.attributes["prompt"]
                if prompt_attribute is not None:
                    if stringutil.has_chars(prompt_attribute.value):
                        self.insert_into_current_node(prompt_attribute.value)
                else:
                    self.insert_into_current_node("This is a searchable index. Enter search keywords: ")

                input_attributes = HtmlAttributeCollection()
                for tag_attribute in tag.attributes:
                    if (
                        (tag_attribute.name != "name")
                        and (tag_attribute.name != "action")
                        and (tag_attribute.name != "prompt")
                    ):
                        input_attributes.add(tag_attribute)
                input_attributes.add(HtmlAttribute("name", "isindex"))
                self.insert_html_element("input", input_attributes, False, False)

                self.close_other_element("label")
                self.insert_html_element("hr", HtmlAttributeCollection(), False, False)

                self.generate_implied_end_tags()
                self._HtmlTreeConstructor__opened_elements.remove(self._HtmlTreeConstructor__form_element)
                self._HtmlTreeConstructor__form_element = None

                self._HtmlTreeConstructor__frameset_ok = False
        elif tag_name == "textarea":
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__remove_first_lf_from_text = True
            self._HtmlTreeConstructor__frameset_ok = False
            self.parse_rcdata()
        elif tag_name == "xmp":
            self.close_paragraph_if_opened()
            self.reconstruct_active_formatting_elements(fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_raw_text()
        elif tag_name == "iframe":
            self._HtmlTreeConstructor__frameset_ok = False
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_raw_text()
        elif tag_name == "noembed":
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_raw_text()
        elif tag_name == "noscript":
            if self._HtmlTreeConstructor__is_scripting_enabled:
                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
                self.parse_raw_text()
            else:
                self.reconstruct_active_formatting_elements(fosterParent)
                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name == "select":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self._HtmlTreeConstructor__frameset_ok = False
            insertion_mode = self._HtmlTreeConstructor__insertion_mode
            if insertion_mode in (
                HtmlTreeConstructor.InsertionMode.InCell,
                HtmlTreeConstructor.InsertionMode.InRow,
                HtmlTreeConstructor.InsertionMode.InTableBody,
                HtmlTreeConstructor.InsertionMode.InCaption,
                HtmlTreeConstructor.InsertionMode.InTable,
            ):
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InSelectInTable
            else:
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InSelect
        elif tag_name in ("optgroup", "option"):
            if self.current_element_is_option():
                self.close_opened_elements("option")
            self.reconstruct_active_formatting_elements(fosterParent)
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name in ("rp", "rt"):
            if self.has_element_in_scope("ruby", w3cnamespaces.Xhtml):
                self.generate_implied_end_tags()
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
        elif tag_name == "math":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.adjust_math_ml_attributes(tag.attributes)

            # Foreign attributes are not adjusted here, because namespaces are not supported for attributes.

            self.insert_element(
                tag.name,
                w3cnamespaces.MathML,
                tag.attributes,
                not tag.is_self_closing,
                fosterParent,
            )
        elif tag_name == "svg":
            self.reconstruct_active_formatting_elements(fosterParent)
            self.adjust_svg_attributes(tag.attributes)

            # Foreign attributes are not adjusted here, because namespaces are not supported for attributes.

            self.insert_element(
                tag.name,
                w3cnamespaces.Svg,
                tag.attributes,
                not tag.is_self_closing,
                fosterParent,
            )
        elif tag_name in (
            "caption",
            "col",
            "colgroup",
            "frame",
            "head",
            "tbody",
            "td",
            "tfoot",
            "th",
            "thead",
            "tr",
        ):
            # The token is ignored.
            pass
        else:
            self.reconstruct_active_formatting_elements(fosterParent)

            # RK According to the HTML5 standard, unknown elements are Normal Elements and do not support self-closing
            # syntax. So if the element is unknown and even if it is self-closing, we have to always open it
            # as a parent element. Indeed, this is what Chrome and IE do.

            # WORDSNET-23332 Self-closing "mbp:pagebreak" was added to exclusions, because large number of such
            # open elements led to performance issues when loading MOBI documents.
            # We've seen MOBI documents where text is stored as a single large HTML document with lots
            # of "mbp:pagebreak" that split it into pages. MOBI readers are able to show such documents without issues,
            # because apparently they handle "mbp:pagebreak" in a special manner and are able to somehow stop parsing
            # HTML at such elements in order to split the document and show one page at a time.
            # If we, however, parse such HTML according to HTML5 rules, we end up with a HTML tree with huge nesting
            # depth that we're unable to process in a reasonable time.
            is_closed = bool(
                self._HtmlTreeConstructor__support_self_closing_non_html_tags
                and tag.is_self_closing
                and (tag.name == "mbp:pagebreak")
            )

            self.insert_html_element(tag.name, tag.attributes, not is_closed, fosterParent)

        return reprocessToken

    def process_start_tag_in_foreign_content(self, tag: HtmlTagToken) -> bool:
        reprocess = False
        tag_name = tag.name
        if tag_name in (
            "b",
            "big",
            "blockquote",
            "body",
            "br",
            "center",
            "code",
            "dd",
            "div",
            "dl",
            "dt",
            "em",
            "embed",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "head",
            "hr",
            "i",
            "img",
            "li",
            "listing",
            "menu",
            "meta",
            "nobr",
            "ol",
            "p",
            "pre",
            "ruby",
            "s",
            "small",
            "span",
            "strong",
            "strike",
            "sub",
            "sup",
            "table",
            "tt",
            "u",
            "ul",
            "var",
        ):
            self._HtmlTreeConstructor__opened_elements.remove_last()
            self.clear_stack_back_to_html_content()
            reprocess = True
        elif tag_name == "font":
            if self.has_color_face_or_size_attribute(tag.attributes):
                self._HtmlTreeConstructor__opened_elements.remove_last()
                self.clear_stack_back_to_html_content()
                reprocess = True
            else:
                ns = self._HtmlTreeConstructor__opened_elements.get_last().namespace
                if ns == w3cnamespaces.MathML:
                    self.adjust_math_ml_attributes(tag.attributes)
                if ns == w3cnamespaces.Svg:
                    adjusted_name = self.adjust_svg_name(tag.name)
                    self.adjust_svg_attributes(tag.attributes)
                else:
                    adjusted_name = tag.name

                # Foreign attributes are not adjusted here, because namespaces are not supported for attributes.

                self.insert_element(adjusted_name, ns, tag.attributes, not tag.is_self_closing, False)
        else:
            ns = self._HtmlTreeConstructor__opened_elements.get_last().namespace
            if ns == w3cnamespaces.MathML:
                self.adjust_math_ml_attributes(tag.attributes)
            if ns == w3cnamespaces.Svg:
                adjusted_name = self.adjust_svg_name(tag.name)
                self.adjust_svg_attributes(tag.attributes)
            else:
                adjusted_name = tag.name

            # Foreign attributes are not adjusted here, because namespaces are not supported for attributes.

            self.insert_element(adjusted_name, ns, tag.attributes, not tag.is_self_closing, False)
        return reprocess

    def process_start_tag_in_head(self, tag: HtmlTagToken, fosterParent: bool) -> bool:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        reprocessToken = False
        tag_name = tag.name
        if tag_name == "html":
            self.add_attributes_to_html_element(tag.attributes)
        elif tag_name in ("base", "basefont", "bgsound", "command", "link"):
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
        elif tag_name == "meta":
            self.insert_html_element(tag.name, tag.attributes, False, fosterParent)
            # The charset information from META elements is ignored, because we use our own methods to determine
            # the encoding of the HTML document.
        elif tag_name == "title":
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_rcdata()
        elif tag_name == "noscript":
            # WORDSNET-21203 Skip any tags inside <noscript> if IgnoreNoScriptTag option was set.
            if self._HtmlTreeConstructor__is_scripting_enabled:
                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
                self.parse_raw_text()
            else:
                self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHeadNoscript
        elif tag_name in ("noframes", "style"):
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_raw_text()
        elif tag_name == "script":
            self.insert_html_element(tag.name, tag.attributes, True, fosterParent)
            self.parse_script_data()
        elif tag_name == "head":
            # Ignore the token.
            pass
        else:
            self._HtmlTreeConstructor__opened_elements.remove_last()
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.AfterHead
            reprocessToken = True
        return reprocessToken

    def process_start_tag_in_select(self, tag: HtmlTagToken) -> bool:
        reprocessToken = False
        tag_name = tag.name
        if tag_name == "html":
            reprocessToken = self.process_start_tag_in_body(tag, False)
        elif tag_name == "option":
            if self.current_element_is_option():
                self._HtmlTreeConstructor__opened_elements.remove_last()
            self.insert_html_element(tag.name, tag.attributes, True, False)
        elif tag_name == "optgroup":
            if self.current_element_is_option():
                self._HtmlTreeConstructor__opened_elements.remove_last()
            if self.current_element_is_optgroup():
                self._HtmlTreeConstructor__opened_elements.remove_last()
            self.insert_html_element(tag.name, tag.attributes, True, False)
        elif tag_name == "select":
            if self.has_element_in_select_scope(tag.name, w3cnamespaces.Xhtml):
                self.pop_elements_until("select")
                self.reset_insertion_mode_appropriately()
        elif tag_name in ("input", "keygen", "textarea"):
            if self.has_element_in_select_scope("select", w3cnamespaces.Xhtml):
                self.pop_elements_until("select")
                self.reset_insertion_mode_appropriately()
                reprocessToken = True
        elif tag_name == "script":
            reprocessToken = self.process_start_tag_in_head(tag, False)
        else:
            # Ignore the token.
            pass
        return reprocessToken

    def process_start_tag_in_table(self, tag: HtmlTagToken) -> bool:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor

        reprocessToken = False
        tag_name = tag.name
        if tag_name == "caption":
            self.clear_stack_back_to_table_context()
            self._HtmlTreeConstructor__active_formatting_elements.open_new_scope()
            self.insert_html_element(tag.name, tag.attributes, True, False)
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InCaption
        elif tag_name == "colgroup":
            self.clear_stack_back_to_table_context()
            self.insert_html_element(tag.name, tag.attributes, True, False)
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InColumnGroup
        elif tag_name == "col":
            self.clear_stack_back_to_table_context()
            self.insert_html_element("colgroup", HtmlAttributeCollection(), True, False)
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InColumnGroup
            reprocessToken = True
        elif tag_name in ("tbody", "tfoot", "thead"):
            self.clear_stack_back_to_table_context()
            self.insert_html_element(tag.name, tag.attributes, True, False)
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
        elif tag_name in ("td", "th", "tr"):
            self.clear_stack_back_to_table_context()
            self.insert_html_element("tbody", HtmlAttributeCollection(), True, False)
            self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
            reprocessToken = True
        elif tag_name == "table":
            if self.has_element_in_table_scope("table", w3cnamespaces.Xhtml):
                self.pop_elements_until("table")
                self.reset_insertion_mode_appropriately()
                reprocessToken = True
        elif tag_name == "style":
            self.insert_html_element(tag.name, tag.attributes, True, False)
            self.parse_raw_text()
        elif tag_name == "script":
            self.insert_html_element(tag.name, tag.attributes, True, False)
            self.parse_script_data()
        elif tag_name == "input":
            type_value = tag.attributes.get_attribute_value("type", "")
            if (type_value or "").upper() != "HIDDEN":
                reprocessToken = self.process_start_tag_in_body(tag, True)
            else:
                self.insert_html_element(tag.name, tag.attributes, False, False)
        elif tag_name == "form":
            if self._HtmlTreeConstructor__form_element is None:
                self._HtmlTreeConstructor__form_element = self.insert_html_element(
                    tag.name, tag.attributes, False, False
                )
        else:
            reprocessToken = self.process_start_tag_in_body(tag, True)
        return reprocessToken