from __future__ import annotations
from aspose.words_foss.rw.html.htmlconstants import StyleName
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker_partial_part_1 import CssStyleTracker_partial_part_1
from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker_partial_part_2 import CssStyleTracker_partial_part_2
from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker_partial_part_3 import CssStyleTracker_partial_part_3
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel import CssBoxModel
    from aspose.words_foss.rw.html.css.csscomputeddeclarationresolver import CssComputedDeclarationResolver
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters import CssCounters
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentstylenames import css_style_name_to_style_identifier
    from aspose.words_foss.rw.html.css.rules.csspagerule import CssPageRule
    from aspose.words_foss.rw.html.css.cssresolver import CssResolver
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration import CssTextDecoration
    from aspose.words_foss.rw.html.css.elements.defaultelementstyleresolver import DefaultElementStyleResolver
    from aspose.words_foss.rw.html.css.htmlattributeresolver import HtmlAttributeResolver
    from aspose.words_foss.rw.html.css.htmlelementcategorizer import HtmlElementCategorizer
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.rw.html.css.rules.mockhtmlelementprovider import MockHtmlElementProvider
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    CssCounters = _lazy_import(globals(), 'CssCounters', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscounters', 'CssCounters')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    css_style_name_to_style_identifier = _lazy_import(globals(), 'css_style_name_to_style_identifier', 'aspose.words_foss.rw.html.css.cssdocumentstylenames', 'css_style_name_to_style_identifier')
    CssSelector = _lazy_import(globals(), 'CssSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssselector', 'CssSelector')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    MockHtmlElementProvider = _lazy_import(globals(), 'MockHtmlElementProvider', 'aspose.words_foss.rw.html.css.rules.mockhtmlelementprovider', 'MockHtmlElementProvider')


class CssStyleTracker(CssStyleTracker_partial_part_1, CssStyleTracker_partial_part_2, CssStyleTracker_partial_part_3):
    def __init__(self, rules: list[CssStyleRule], pageRules: list[CssPageRule], htmlElementInlineCssStyle: str, bodyElementInlineCssStyle: str, cssResolver: CssResolver, elementCategorizer: HtmlElementCategorizer, attributeResolver: HtmlAttributeResolver, defaultElementStyleResolver: DefaultElementStyleResolver, computedDeclarationResolver: CssComputedDeclarationResolver, boxModel: CssBoxModel, resolveFormattingAsMsWord: bool, useHtmlBlocks: bool) -> None:
        from aspose.words_foss.rw.html.css.documentstyleresolver.backgroundresolver.backgroundresolver import BackgroundResolver
        from aspose.words_foss.rw.html.css.documentstyleresolver.supsubscriptresolver.supsubscriptresolver import SupSubScriptResolver


        # Field initializers and default values.
        self.__predefined_style_declarations: IntToObjDictionary[CssDeclarationCollection] = IntToObjDictionary()
        self.__declarations_by_selector: dict[str, CssDeclarationCollection] = {}
        self.__is_on_implicit_element: bool = False
        self.__return_to_element: IHtmlElementProvider = None
        self.__return_to_part: HtmlElementPart = HtmlElementPart(0)

        self.__style_rules: list[CssStyleRule] = rules
        self.__page_rules: list[CssPageRule] = pageRules
        self.__html_element_inline_css_style: str = htmlElementInlineCssStyle
        self.__body_element_inline_css_style: str = bodyElementInlineCssStyle
        self.__css_resolver: CssResolver = cssResolver
        self.__element_categorizer: HtmlElementCategorizer = elementCategorizer
        self.__attribute_resolver: HtmlAttributeResolver = attributeResolver
        self.__default_element_style_resolver: DefaultElementStyleResolver = defaultElementStyleResolver
        self.__computed_declaration_resolver: CssComputedDeclarationResolver = computedDeclarationResolver
        self.box_model = boxModel

        self.__elements: list[HtmlElementInfo] = []
        self.__text_decorations_stack: list[CssTextDecoration] = []
        self.__inline_border_stack: list[CssBorder] = []
        self.__background_resolver: "BackgroundResolver" = BackgroundResolver()
        self.__active_bidi_levels: IntList = IntList()
        self.__sup_sub_script_resolver: "SupSubScriptResolver" = SupSubScriptResolver()
        self.__counters: CssCounters = CssCounters()

        self.__resolve_formatting_as_ms_word: bool = resolveFormattingAsMsWord
        self.__use_html_blocks: bool = useHtmlBlocks

        # SPEED - In order to speed up getting of CSS declarations by CSS selectors, we cache CSS selector values and
        # their corresponding CSS rule declarations.
        self.fill_selector_to_computed_declarations_map()

        self.calculate_predefined_style_declarations()

    @property
    def box_model(self) -> CssBoxModel:
        return self.__box_model

    @box_model.setter
    def box_model(self, value: CssBoxModel) -> None:
        self.__box_model = value

    def calculate_predefined_style_declarations(self) -> None:
        # Check if formatting of any built-in styles is specified using rules with "-aw-style-name" declarations.
        for rule in self.__style_rules:
            style_name_declaration = rule.declarations[StyleName]
            if style_name_declaration is not None:
                style_identifier = css_style_name_to_style_identifier(style_name_declaration.value)
                if style_identifier != StyleIdentifier.Nil:
                    declarations = self.__computed_declaration_resolver.resolve_to_computed(rule.declarations)
                    self.__predefined_style_declarations[int(style_identifier)] = declarations

        # h1..h6 document styles.
        for heading_value in range(int(StyleIdentifier.Heading1), int(StyleIdentifier.Heading6) + 1):
            sti = StyleIdentifier(heading_value)

            # Skip built-in styles whose formatting is specified via rules with "-aw-style-name" declarations.
            if self.__predefined_style_declarations.contains_key(int(sti)):
                continue

            style_declarations_builder = CssDeclarationCollectionBuilder()

            default_declarations = self.get_default_declarations(f"h{int(sti)}")
            style_declarations_builder.add_or_replace(default_declarations)

            heading_element_name = "h" + formatterpal.int_to_str(int(sti))
            selector_declarations = self.get_selector_declarations(CssSelector.element(heading_element_name))
            if selector_declarations is not None:
                style_declarations_builder.add_or_replace(selector_declarations)

            self.__predefined_style_declarations[int(sti)] = style_declarations_builder.get_declarations()

        # If formatting of the "Normal" style is not specified via a rule with a "-aw-style-name" declaration.
        if not self.__predefined_style_declarations.contains_key(int(StyleIdentifier.Normal)):
            # "html" and "body" should affect the "Normal" style even when the HTML document uses inline CSS. In order to make
            # this happen we fill the "style" attribute values of the mock elements with inline CSS taken from real elements.

            element_html = MockHtmlElementProvider.create("html")
            element_html.add_attribute("style", self.__html_element_inline_css_style)
            self.__css_resolver.push_element(element_html)

            element_body = MockHtmlElementProvider.create("body", element_html)
            element_body.add_attribute("style", self.__body_element_inline_css_style)
            self.__css_resolver.push_element(element_body)

            body_declarations = self.__css_resolver.get_declarations()

            normal_declarations_builder = CssDeclarationCollectionBuilder(body_declarations)
            normal_declarations_builder.remove("background-color")

            self.__predefined_style_declarations[int(StyleIdentifier.Normal)] = normal_declarations_builder.get_declarations()

            self.__css_resolver.pop_element()
            self.__css_resolver.pop_element()

    def fill_selector_to_computed_declarations_map(self) -> None:
        # Collect declarations by selectors.
        declaration_builder_by_selector: dict[str, CssDeclarationCollectionBuilder] = {}
        for rule in self.__style_rules:
            for rule_selector in rule.selectors:
                css_selector = rule_selector.to_css()
                if css_selector in declaration_builder_by_selector:
                    declaration_builder = declaration_builder_by_selector[css_selector]
                else:
                    declaration_builder = CssDeclarationCollectionBuilder()
                    declaration_builder_by_selector[css_selector] = declaration_builder
                # When combining declarations from multiple CSS rules, we must take their importance into account.
                declaration_builder.add_or_replace_if_more_or_equally_important(rule.declarations)

        # Compute and cache collected declarations.
        self.__declarations_by_selector.clear()
        for selector, declaration_builder in declaration_builder_by_selector.items():
            declarations = declaration_builder.get_declarations()
            declarations = self.__computed_declaration_resolver.resolve_to_computed(declarations)
            self.__declarations_by_selector[selector] = declarations

    def get_default_declarations(self, elementName: str) -> CssDeclarationCollection:
        element = MockHtmlElementProvider(elementName)
        declarations = self.__default_element_style_resolver.get_declarations(element)
        return self.__computed_declaration_resolver.resolve_to_computed(declarations)

    def get_selector_declarations(self, selector: CssSelector) -> CssDeclarationCollection:
        # SPEED - In order to speed up getting of CSS declarations by CSS selectors, we cache CSS selector values and
        # their corresponding CSS rule declarations.
        selector_text = selector.to_css()

        if selector_text in self.__declarations_by_selector:
            return self.__declarations_by_selector[selector_text]
        return None