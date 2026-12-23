from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.tokens.htmldoctypetoken import HtmlDoctypeToken
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
    from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
    from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')
    HtmlTagToken = _lazy_import(globals(), 'HtmlTagToken', 'aspose.words_foss.rw.html.parser.tokens.htmltagtoken', 'HtmlTagToken')
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')


def _fold_case_char(c: str) -> str:
    upper = c.upper()
    return upper if len(upper) == 1 else c


def _starts_with_ignore_case(value: str, prefix: str) -> bool:
    if len(value) < len(prefix):
        return False
    return all(_fold_case_char(a) == _fold_case_char(b) for a, b in zip(value, prefix))


def _equals_ignore_case(value: str, other: str) -> bool:
    if len(value) != len(other):
        return False
    return all(_fold_case_char(a) == _fold_case_char(b) for a, b in zip(value, other))


class HtmlTreeConstructor_partial_part_5:
    @staticmethod
    def construct(tokenizer: HtmlTokenizer, isScriptingEnabled: bool, supportSelfClosingNonHtmlTags: bool) -> "HtmlDocument":
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor
        from aspose.words_foss.rw.html.parser.htmldocument import HtmlDocument
        constructor = HtmlTreeConstructor(
            tokenizer,
            isScriptingEnabled,
            supportSelfClosingNonHtmlTags)
        constructor.run()
        return HtmlDocument(
            constructor._HtmlTreeConstructor__root_element,
            constructor._HtmlTreeConstructor__document_mode)

    def is_in_html_content(self, token: HtmlToken) -> bool:
        # The algorithm is described here:
        # http://www.w3.org/TR/html5/syntax.html#tree-construction

        if self._HtmlTreeConstructor__opened_elements.is_empty:
            return True

        if self.current_element_is_in_html_namespace():
            return True

        if self.current_element_is_math_ml_text_integration_point():
            token_as_tag = token if isinstance(token, HtmlTagToken) else None
            if ((token_as_tag is not None) and token_as_tag.is_start
                    and (token_as_tag.name != "mglyph") and (token_as_tag.name != "malignmark")):
                return True

            if token.type_ == HtmlTokenType.Text:
                return True

        current_node = self._HtmlTreeConstructor__opened_elements.get_last()
        if (current_node.namespace == w3cnamespaces.MathML) and (current_node.name == "annotation-xml"):
            token_as_tag = token if isinstance(token, HtmlTagToken) else None
            if (token_as_tag is not None) and token_as_tag.is_start and (token_as_tag.name == "svg"):
                return True

        if self.current_element_is_html_integration_point():
            token_as_tag = token if isinstance(token, HtmlTagToken) else None
            if (token_as_tag is not None) and token_as_tag.is_start:
                return True

            if token.type_ == HtmlTokenType.Text:
                return True

        if token.type_ == HtmlTokenType.EndOfFile:
            return True

        return False

    def process_doctype(self, doctype: HtmlDoctypeToken) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor
        if self._HtmlTreeConstructor__insertion_mode != HtmlTreeConstructor.InsertionMode.Initial:
            return
        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHtml

        if doctype.force_quirks:
            self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
            return

        if doctype.name != "html":
            self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
            return

        quirky_public_prefixes = [
    '+//silmaril//dtd html pro v0r11 19970101//',
    '-//advasoft ltd//dtd html 3.0 aswedit + extensions//',
    '-//as//dtd html 3.0 aswedit + extensions//', '-//ietf//dtd html 2.0 level 1//',
    '-//ietf//dtd html 2.0 level 2//', '-//ietf//dtd html 2.0 strict level 1//',
    '-//ietf//dtd html 2.0 strict level 2//', '-//ietf//dtd html 2.0 strict//',
    '-//ietf//dtd html 2.0//', '-//ietf//dtd html 2.1e//', '-//ietf//dtd html 3.0//',
    '-//ietf//dtd html 3.2 final//', '-//ietf//dtd html 3.2//', '-//ietf//dtd html 3//',
    '-//ietf//dtd html level 0//', '-//ietf//dtd html level 1//', '-//ietf//dtd html level 2//',
    '-//ietf//dtd html level 3//', '-//ietf//dtd html strict level 0//',
    '-//ietf//dtd html strict level 1//', '-//ietf//dtd html strict level 2//',
    '-//ietf//dtd html strict level 3//', '-//ietf//dtd html strict//', '-//ietf//dtd html//',
    '-//metrius//dtd metrius presentational//',
    '-//microsoft//dtd internet explorer 2.0 html strict//',
    '-//microsoft//dtd internet explorer 2.0 html//',
    '-//microsoft//dtd internet explorer 2.0 tables//',
    '-//microsoft//dtd internet explorer 3.0 html strict//',
    '-//microsoft//dtd internet explorer 3.0 html//',
    '-//microsoft//dtd internet explorer 3.0 tables//',
    '-//netscape comm. corp.//dtd html//', '-//netscape comm. corp.//dtd strict html//',
    "-//o'reilly and associates//dtd html 2.0//",
    "-//o'reilly and associates//dtd html extended 1.0//",
    "-//o'reilly and associates//dtd html extended relaxed 1.0//",
    '-//softquad software//dtd hotmetal pro 6.0::19990601::extensions to html 4.0//',
    '-//softquad//dtd hotmetal pro 4.0::19971010::extensions to html 4.0//',
    '-//spyglass//dtd html 2.0 extended//', '-//sq//dtd html 2.0 hotmetal + extensions//',
    '-//sun microsystems corp.//dtd hotjava html//',
    '-//sun microsystems corp.//dtd hotjava strict html//',
    '-//w3c//dtd html 3 1995-03-24//', '-//w3c//dtd html 3.2 draft//',
    '-//w3c//dtd html 3.2 final//', '-//w3c//dtd html 3.2//', '-//w3c//dtd html 3.2s draft//',
    '-//w3c//dtd html 4.0 frameset//', '-//w3c//dtd html 4.0 transitional//',
    '-//w3c//dtd html experimental 19960712//', '-//w3c//dtd html experimental 970421//',
    '-//w3c//dtd w3 html//', '-//w3o//dtd w3 html 3.0//', '-//webtechs//dtd mozilla html 2.0//',
    '-//webtechs//dtd mozilla html//',
]

        if doctype.public_id is not None:
            for prefix in quirky_public_prefixes:
                if _starts_with_ignore_case(doctype.public_id, prefix):
                    self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                    return

        quirky_public_ids = ['-//w3o//dtd w3 html strict 3.0//en//', '-/w3c/dtd html 4.0 transitional/en', 'html']

        if doctype.public_id is not None:
            for quirky_public_id in quirky_public_ids:
                if _equals_ignore_case(doctype.public_id, quirky_public_id):
                    self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                    return

        if doctype.system_id == "http://www.ibm.com/data/dtd/v11/ibmxhtml1-transitional.dtd":
            self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
            return

        if (doctype.system_id is None) and (doctype.public_id is not None):
            if (_starts_with_ignore_case(doctype.public_id, "-//w3c//dtd html 4.01 frameset//")
                    or _starts_with_ignore_case(doctype.public_id, "-//w3c//dtd html 4.01 transitional//")):
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                return

        if doctype.public_id is not None:
            if (_starts_with_ignore_case(doctype.public_id, "-//w3c//dtd xhtml 1.0 frameset//")
                    or _starts_with_ignore_case(doctype.public_id, "-//w3c//dtd xhtml 1.0 transitional//")):
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.LimitedQuirks
                return

        if (doctype.system_id is not None) and (doctype.public_id is not None):
            if (_starts_with_ignore_case(doctype.public_id, "-//w3c//dtd html 4.01 frameset//")
                    or _starts_with_ignore_case(doctype.public_id, "-//w3c//dtd html 4.01 transitional//")):
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.LimitedQuirks
                return

        self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Standards

    def process_start_tag(self, tag: HtmlTagToken) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor
        reprocess_token = True
        while reprocess_token:
            reprocess_token = False
            insertion_mode = self._HtmlTreeConstructor__insertion_mode

            if insertion_mode == HtmlTreeConstructor.InsertionMode.Initial:
                # The srcdoc attribute of an IFRAME is not supported, so the document is always quirks here.
                self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Quirks
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHtml
                reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.BeforeHtml:
                if tag.name == "html":
                    self._HtmlTreeConstructor__root_element = self.create_element(
                        "html", w3cnamespaces.Xhtml, tag.attributes, True)

                    # Get namespace prefix of VML elements. If VML namespace is declared, we will import VML content.
                    for attribute in self._HtmlTreeConstructor__root_element.attributes:
                        if attribute.value == nrxnamespaces.Vml:
                            xmlns_prefix = "xmlns:"
                            if attribute.name.startswith(xmlns_prefix):
                                vml_namespace_prefix = attribute.name[len(xmlns_prefix):]
                                if stringutil.has_chars(vml_namespace_prefix) and (":" not in vml_namespace_prefix):
                                    self._HtmlTreeConstructor__vml_element_prefix = vml_namespace_prefix + ":"
                else:
                    self._HtmlTreeConstructor__root_element = self.create_element(
                        "html", w3cnamespaces.Xhtml, HtmlAttributeCollection(), True)
                    reprocess_token = True
                self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.BeforeHead

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.BeforeHead:
                if tag.name == "html":
                    self.add_attributes_to_html_element(tag.attributes)
                elif tag.name == "head":
                    self._HtmlTreeConstructor__head_element = self.insert_html_element(
                        "head", tag.attributes, True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                else:
                    self._HtmlTreeConstructor__head_element = self.insert_html_element(
                        "head", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                    reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InHead:
                reprocess_token = self.process_start_tag_in_head(tag, False)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InHeadNoscript:
                if tag.name == "html":
                    self.add_attributes_to_html_element(tag.attributes)
                elif tag.name in ("basefont", "bgsound", "link"):
                    self.insert_html_element(tag.name, tag.attributes, False, False)
                elif tag.name == "meta":
                    self.insert_html_element(tag.name, tag.attributes, False, False)
                    # The charset information from META elements is ignored.
                elif tag.name in ("noframes", "style"):
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                    self.parse_raw_text()
                elif tag.name in ("head", "noscript"):
                    pass  # Ignore the token.
                else:
                    self._HtmlTreeConstructor__opened_elements.remove_last()
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InHead
                    reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.AfterHead:
                if tag.name == "html":
                    reprocess_token = self.process_start_tag_in_body(tag, False)
                elif tag.name == "body":
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                    self._HtmlTreeConstructor__frameset_ok = False
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                elif tag.name == "frameset":
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InFrameset
                elif tag.name in ("base", "basefont", "bgsound", "link", "meta", "noframes",
                                  "script", "style", "title"):
                    self._HtmlTreeConstructor__opened_elements.add(self._HtmlTreeConstructor__head_element)
                    reprocess_token = self.process_start_tag_in_head(tag, False)
                    self._HtmlTreeConstructor__opened_elements.remove(self._HtmlTreeConstructor__head_element)
                elif tag.name == "head":
                    pass  # Ignore the token.
                else:
                    self.insert_html_element("body", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                    reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InBody:
                reprocess_token = self.process_start_tag_in_body(tag, False)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.Text:
                pass  # Ignore the token.

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InTable:
                reprocess_token = self.process_start_tag_in_table(tag)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InTableText:
                self.insert_pending_characters()
                reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InCaption:
                if tag.name in ("caption", "col", "colgroup", "tbody", "td", "tfoot", "th", "thead", "tr"):
                    if self.has_element_in_table_scope("caption", w3cnamespaces.Xhtml):
                        self.generate_implied_end_tags()
                        self.pop_elements_until("caption")
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True
                else:
                    reprocess_token = self.process_start_tag_in_body(tag, False)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InColumnGroup:
                if tag.name == "html":
                    reprocess_token = self.process_start_tag_in_body(tag, False)
                elif tag.name == "col":
                    self.insert_html_element(tag.name, tag.attributes, False, False)
                else:
                    if not self.current_element_is_root_html():
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InTableBody:
                if tag.name == "tr":
                    self.clear_stack_back_to_table_body_context()
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                elif tag.name in ("th", "td"):
                    self.clear_stack_back_to_table_body_context()
                    self.insert_html_element("tr", HtmlAttributeCollection(), True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                    reprocess_token = True
                elif tag.name in ("caption", "col", "colgroup", "tbody", "tfoot", "thead"):
                    if self.has_table_body_element_in_table_scope():
                        self.clear_stack_back_to_table_body_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTable
                        reprocess_token = True
                else:
                    reprocess_token = self.process_start_tag_in_table(tag)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InRow:
                if tag.name in ("th", "td"):
                    self.clear_stack_back_to_row_context()
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InCell
                    self._HtmlTreeConstructor__active_formatting_elements.open_new_scope()
                elif tag.name in ("caption", "col", "colgroup", "tbody", "tfoot", "thead", "tr"):
                    if self.has_element_in_table_scope("tr", w3cnamespaces.Xhtml):
                        self.clear_stack_back_to_row_context()
                        self._HtmlTreeConstructor__opened_elements.remove_last()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InTableBody
                        reprocess_token = True
                else:
                    reprocess_token = self.process_start_tag_in_table(tag)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InCell:
                if tag.name in ("caption", "col", "colgroup", "tbody", "td", "tfoot", "th", "thead", "tr"):
                    if self.has_table_cell_element_in_table_scope():
                        self.generate_implied_end_tags()
                        self.pop_elements_until_cell()
                        self._HtmlTreeConstructor__active_formatting_elements.close_current_scope()
                        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InRow
                        reprocess_token = True
                else:
                    reprocess_token = self.process_start_tag_in_body(tag, False)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InSelect:
                reprocess_token = self.process_start_tag_in_select(tag)

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InSelectInTable:
                if tag.name in ("caption", "table", "tbody", "tfoot", "thead", "tr", "td", "th"):
                    if self.has_element_in_select_scope("select", w3cnamespaces.Xhtml):
                        self.pop_elements_until("select")
                        self.reset_insertion_mode_appropriately()
                    reprocess_token = True
                else:
                    reprocess_token = self.process_start_tag_in_select(tag)

            elif insertion_mode in (HtmlTreeConstructor.InsertionMode.AfterBody,
                                    HtmlTreeConstructor.InsertionMode.AfterAfterBody):
                if tag.name == "html":
                    reprocess_token = self.process_start_tag_in_body(tag, False)
                else:
                    self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.InBody
                    reprocess_token = True

            elif insertion_mode == HtmlTreeConstructor.InsertionMode.InFrameset:
                if tag.name == "html":
                    reprocess_token = self.process_start_tag_in_body(tag, False)
                elif tag.name == "frameset":
                    self.insert_html_element(tag.name, tag.attributes, True, False)
                elif tag.name == "frame":
                    self.insert_html_element(tag.name, tag.attributes, False, False)
                elif tag.name == "noframes":
                    reprocess_token = self.process_start_tag_in_head(tag, False)
                else:
                    pass  # Ignore the token.

            elif insertion_mode in (HtmlTreeConstructor.InsertionMode.AfterFrameset,
                                    HtmlTreeConstructor.InsertionMode.AfterAfterFrameset):
                if tag.name == "html":
                    reprocess_token = self.process_start_tag_in_body(tag, False)
                elif tag.name == "noframes":
                    reprocess_token = self.process_start_tag_in_head(tag, False)
                else:
                    pass  # Ignore the token.

            else:
                raise InvalidOperationException("Unknown insertion mode.")

    def run(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltreeconstructor import HtmlTreeConstructor
        self._HtmlTreeConstructor__root_element = None
        self._HtmlTreeConstructor__head_element = None
        self._HtmlTreeConstructor__form_element = None
        self._HtmlTreeConstructor__opened_elements.clear()
        self._HtmlTreeConstructor__document_mode = HtmlDocumentMode.Standards
        self._HtmlTreeConstructor__frameset_ok = True
        self._HtmlTreeConstructor__remove_first_lf_from_text = False

        self._HtmlTreeConstructor__insertion_mode = HtmlTreeConstructor.InsertionMode.Initial
        while True:
            html_content = (self._HtmlTreeConstructor__opened_elements.is_empty
                            or self.current_element_is_in_html_namespace())
            token = self._HtmlTreeConstructor__tokenizer.next_token(html_content)

            # WORDSNET-10059 Leading line break character should be removed only if it goes right after a tag
            # that requires such behavior.
            if token.type_ != HtmlTokenType.Text:
                self._HtmlTreeConstructor__remove_first_lf_from_text = False

            reprocess = True
            while reprocess:
                reprocess = False
                token_type = token.type_
                if token_type == HtmlTokenType.Text:
                    if self.is_in_html_content(token):
                        self.process_text(token)
                    else:
                        self.process_text_in_foreign_content(token)
                elif token_type == HtmlTokenType.Comment:
                    pass  # Comments are dropped here.
                elif token_type == HtmlTokenType.Doctype:
                    if self.is_in_html_content(token):
                        self.process_doctype(token)
                elif token_type == HtmlTokenType.Tag:
                    if token.is_start:
                        if self.is_in_html_content(token):
                            self.process_start_tag(token)
                        else:
                            reprocess = self.process_start_tag_in_foreign_content(token)
                    else:
                        if self.is_in_html_content(token):
                            self.process_end_tag(token)
                        else:
                            self.process_end_tag_in_foreign_content(token)
                else:
                    self.process_end_of_file()

            if token.type_ == HtmlTokenType.EndOfFile:
                break