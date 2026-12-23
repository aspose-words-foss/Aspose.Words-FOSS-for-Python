from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.cssfontfacerule import CssFontFaceRule
    from aspose.words_foss.rw.html.css.rules.csslistrule import CssListRule
    from aspose.words_foss.rw.html.css.rules.cssmediarule import CssMediaRule
    from aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixresolver import CssNamespacePrefixResolver
    from aspose.words_foss.rw.html.css.rules.csspagerule import CssPageRule
    from aspose.words_foss.rw.html.css.parser.cssparser import CssParser
    from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.css.rules.selectors.msohtmlselector import MsoHtmlSelector
else:
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssNamespacePrefixResolver = _lazy_import(globals(), 'CssNamespacePrefixResolver', 'aspose.words_foss.rw.html.css.rules.namespaces.cssnamespaceprefixresolver', 'CssNamespacePrefixResolver')
    CssParser = _lazy_import(globals(), 'CssParser', 'aspose.words_foss.rw.html.css.parser.cssparser', 'CssParser')
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    CssStyleRule = _lazy_import(globals(), 'CssStyleRule', 'aspose.words_foss.rw.html.css.rules.cssstylerule', 'CssStyleRule')
    MsoHtmlSelector = _lazy_import(globals(), 'MsoHtmlSelector', 'aspose.words_foss.rw.html.css.rules.selectors.msohtmlselector', 'MsoHtmlSelector')


class CssReader:
    def __init__(self, baseUri: str, htmlResourceLoader: HtmlResourceLoader, documentMode: CssDocumentMode, mimicMsWordBehavior: bool) -> None:

        self.__html_resource_loader: HtmlResourceLoader = htmlResourceLoader
        self.__style_sheets_being_processed: HashSetGeneric[str] = HashSetGeneric()
        self.__base_uri: str = baseUri
        if self.__base_uri is None:
            self.__base_uri = ""
        self.__document_mode: CssDocumentMode = documentMode
        self.__namespace_prefix_resolver: CssNamespacePrefixResolver = CssNamespacePrefixResolver()
        self.__mimic_ms_word_behavior: bool = mimicMsWordBehavior

    def collect_element_style_information(self, element: IElementProvider) -> None:
        # WORDSNET-20441 We used to do recursive tree traversal here but it caused stack overflow exceptions
        # on huge trees. Now we do non-recursive depth-first traversal instead.
        current_element = element.get_first_child_element()
        while current_element is not None:
            self.find_styles_in_node(current_element)

            first_child = current_element.get_first_child_element()
            if first_child is not None:
                current_element = first_child
                continue

            next_sibling = current_element.get_next_sibling_element()
            if next_sibling is not None:
                current_element = next_sibling
                continue

            parent = current_element.get_parent_element()
            current_element = None
            while (parent is not None) and (parent is not element):
                next_sibling = parent.get_next_sibling_element()
                if next_sibling is not None:
                    current_element = next_sibling
                    break
                parent = parent.get_parent_element()

    def find_styles_in_node(self, element: IElementProvider) -> None:
        element_name = element.element_name
        if element_name == "style":
            self.handle_style(element)
        elif element_name == "link":
            self.handle_link(element)
        elif element_name == "base":
            # If found before a style sheet or link should affect them
            self.__base_uri = htmlutil.validate_uri(element.get_attribute_value("href", ""))
        else:
            # Styles in other elements are ignored.
            pass

    @property
    def font_face_rules(self) -> list[CssFontFaceRule]:
        return self.__font_face_rules

    @font_face_rules.setter
    def font_face_rules(self, value: list[CssFontFaceRule]) -> None:
        self.__font_face_rules = value

    def handle_link(self, element: IElementProvider) -> None:
        if (stringutil.equals_ignore_case(element.get_attribute_value("type", "text/css"), "text/css")
                and stringutil.equals_ignore_case(element.get_attribute_value("rel", ""), "stylesheet")):
            # WORDSNET-17788 Previously, we loaded CSS files with 'disabled' attribute.
            # Now we skip such files.
            is_disabled = element.get_attribute_value("disabled") == ""
            if is_disabled:
                return

            href = htmlutil.validate_uri(element.get_attribute_value("href", ""))
            if len(href) > 0:
                media = element.get_attribute_value("media", "")
                media_query_list = CssParser.parse_media_query_list(media)
                if media_query_list.is_supported:
                    # Resource might be inaccessible. At this moment just ignore the absence of stylesheet.
                    # Most common behavior is resilience in case when referenced file is inaccessible.
                    self.process_external_style_sheet(href)

    def handle_style(self, element: IElementProvider) -> None:
        # The HTML Specification says that:
        # Authors should not specify a type attribute on a style element. If the attribute is present, its value
        # must be an ASCII case-insensitive match for "text/css".
        # See https://html.spec.whatwg.org/multipage/obsolete.html#obsolete-but-conforming-features
        type_value = element.get_attribute_value("type")  # None if "type" is not present.
        if (not stringutil.has_chars(type_value)
                or stringutil.equals_ignore_case(type_value, "text/css")):
            self.process_embedded_style_sheet(element.get_inner_text())

    @property
    def list_rules(self) -> list[CssListRule]:
        return self.__list_rules

    @list_rules.setter
    def list_rules(self, value: list[CssListRule]) -> None:
        self.__list_rules = value

    def optimize_style_rules(self) -> None:
        # Contains optimized (combined) CSS rules indexed by their selectors. Note that after optimization each rule
        # has only one selector.
        selectors_to_optimized_rules_map = StringToObjDictionary()

        anything_optimized = False
        for rule in self.style_rules:
            # Split rules by their selectors.
            for selector in rule.selectors:
                # Since our CSS parser guarantees that in parsed CSS rules no CSS namespaces will share the same prefix,
                # it's safe to compare selectors from different rules just by their CSS text.
                selector_css = selector.to_css()

                rule_with_same_selector = selectors_to_optimized_rules_map[selector_css]
                if rule_with_same_selector is not None:
                    # Found a rule with the same selector. Optimize two rules by combining their declarations.
                    combined_declarations_builder = CssDeclarationCollectionBuilder(
                        rule_with_same_selector.declarations)
                    # Combine declarations paying attention to their importance.
                    combined_declarations_builder.add_or_replace_if_more_or_equally_important(rule.declarations)

                    optimized_rule = CssStyleRule(
                        rule_with_same_selector.selectors,
                        combined_declarations_builder.get_declarations())

                    anything_optimized = True
                else:
                    # No rules with this selector have been processed yet, so there is nothing to optimize.
                    # Remember the rule for further optimization.
                    single_selector = rule.selectors if len(rule.selectors) == 1 else [selector]
                    optimized_rule = CssStyleRule(single_selector, rule.declarations)

                # Update the optimized rule.
                selectors_to_optimized_rules_map[selector_css] = optimized_rule

        # Replace loaded rules with optimized version.
        if anything_optimized:
            self.style_rules.clear()
            for style_rule in selectors_to_optimized_rules_map.values:
                self.style_rules.append(style_rule)

    @property
    def page_rules(self) -> list[CssPageRule]:
        return self.__page_rules

    @page_rules.setter
    def page_rules(self, value: list[CssPageRule]) -> None:
        self.__page_rules = value

    def process_embedded_style_sheet(self, styleSheet: str) -> None:
        self.process_style_sheet_core(styleSheet, "")

    def process_external_style_sheet(self, stylesheetUri: str) -> None:

        # Use the absolute URI of the stylesheet to make sure we load each stylesheet only once.
        absolute_uri = uriutil.construct_unescaped_absolute_uri(self.__base_uri, stylesheetUri)
        if not self.__style_sheets_being_processed.add(absolute_uri):
            return

        style_sheet = self.__html_resource_loader.load_css(self.__base_uri, stylesheetUri)
        if style_sheet is not None:
            self.process_style_sheet_core(style_sheet, stylesheetUri)

    def process_media_rule(self, rule: CssMediaRule) -> None:
        if not rule.media_query_list.is_supported:
            return

        for nested_rule in rule.rules:
            self.process_rule(nested_rule)

    def process_rule(self, rule: CssRule) -> None:
        rule_type = rule.type_

        if rule_type == CssRuleType.Import:
            if rule.media_query.is_supported:
                self.process_external_style_sheet(rule.url)
        elif rule_type == CssRuleType.Media:
            self.process_media_rule(rule)
        elif rule_type == CssRuleType.Page:
            self.page_rules.append(rule)
        elif rule_type == CssRuleType.Style:
            self.style_rules.append(rule)
        elif rule_type == CssRuleType.FontFace:
            self.font_face_rules.append(rule)
        elif rule_type == CssRuleType.List:
            self.list_rules.append(rule)
        else:
            pass

    def process_style_sheet_core(self, styleSheet: str, stylesheetUri: str) -> None:

        rules = CssParser.parse_stylesheet(
            styleSheet,
            self.__document_mode,
            stylesheetUri,
            self.__namespace_prefix_resolver)
        for rule in rules:
            self.process_rule(rule)

    def read_all_rules(self, rootElement: IElementProvider) -> None:
        self.style_rules = []
        self.page_rules = []
        self.font_face_rules = []
        self.list_rules = []

        # WORDSNET-9318 Browsers read styles from "style" and "link" nodes
        # throughout the entire document before processing the document.
        self.collect_element_style_information(rootElement)

        # WORDSNET-27811 MS Word supports only a small subset of CSS selectors. Remove rules with unsupported selectors.
        if self.__mimic_ms_word_behavior:
            self.remove_rules_with_selectors_not_supported_by_ms_word()

        # WORDSNET-18682 Optimize loaded stylesheet by combining style rules with equal selectors. This also
        # removes duplicate style rules from the stylesheet. MS Word processes style rules individually so we
        # cannot optimize them when loading MsoHtml.
        if not self.__mimic_ms_word_behavior:
            self.optimize_style_rules()

    def remove_rules_with_selectors_not_supported_by_ms_word(self) -> None:
        i = 0
        while i < len(self.style_rules):
            rule_has_unsupported_selectors = False
            for selector in self.style_rules[i].selectors:
                mso_html_selector = MsoHtmlSelector.parse(selector.to_css())
                if not mso_html_selector.is_supported_by_ms_word():
                    rule_has_unsupported_selectors = True
                    break
            if rule_has_unsupported_selectors:
                # Remove the whole rule if any of its selectors is not supported by MS Word.
                # Continue without incrementing the index, because removal shifts the list's tail.
                self.style_rules.pop(i)
            else:
                i += 1

    @property
    def style_rules(self) -> list[CssStyleRule]:
        return self.__style_rules

    @style_rules.setter
    def style_rules(self, value: list[CssStyleRule]) -> None:
        self.__style_rules = value