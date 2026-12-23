from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.csscascadingorderresolver import CssCascadingOrderResolver
    from aspose.words_foss.rw.html.css.csscomputeddeclarationresolver import CssComputedDeclarationResolver
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdeclarationorigin import CssDeclarationOrigin
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue
    from aspose.words_foss.rw.html.css import cssinheritanceresolver
    from aspose.words_foss.rw.html.css.cssinterdependencyresolver import CssInterdependencyResolver
    from aspose.words_foss.rw.html.css.cssmatchedrules import CssMatchedRules
    from aspose.words_foss.rw.html.css.cssmatcher import CssMatcher
    from aspose.words_foss.rw.html.css.parser.cssparser import CssParser
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.css.elements.defaultelementstyleresolver import DefaultElementStyleResolver
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.iinlinestyledeclarationsprovider import IInlineStyleDeclarationsProvider
    from aspose.words_foss.rw.html.css.resolvedcss import ResolvedCss
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssDeclarationOrigin = _lazy_import(globals(), 'CssDeclarationOrigin', 'aspose.words_foss.rw.html.css.cssdeclarationorigin', 'CssDeclarationOrigin')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssHashValue = _lazy_import(globals(), 'CssHashValue', 'aspose.words_foss.rw.html.css.rules.values.csshashvalue', 'CssHashValue')
    cssinheritanceresolver = _lazy_import(globals(), 'cssinheritanceresolver', 'aspose.words_foss.rw.html.css', 'cssinheritanceresolver')
    CssMatcher = _lazy_import(globals(), 'CssMatcher', 'aspose.words_foss.rw.html.css.cssmatcher', 'CssMatcher')
    CssParser = _lazy_import(globals(), 'CssParser', 'aspose.words_foss.rw.html.css.parser.cssparser', 'CssParser')
    CssSelectorSpecificity = _lazy_import(globals(), 'CssSelectorSpecificity', 'aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity', 'CssSelectorSpecificity')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    IInlineStyleDeclarationsProvider = _lazy_import(globals(), 'IInlineStyleDeclarationsProvider', 'aspose.words_foss.rw.html.iinlinestyledeclarationsprovider', 'IInlineStyleDeclarationsProvider')
    ResolvedCss = _lazy_import(globals(), 'ResolvedCss', 'aspose.words_foss.rw.html.css.resolvedcss', 'ResolvedCss')


class CssResolver:

    def __init__(self, documentStyleRules: list[CssStyleRule], defaultElementStyleResolver: DefaultElementStyleResolver, cascadingOrderResolver: CssCascadingOrderResolver, interdependencyResolver: CssInterdependencyResolver, computedDeclarationResolver: CssComputedDeclarationResolver, documentMode: CssDocumentMode, defaultQuirksBodyColor: DrColor) -> None:

        self.__css_matcher: CssMatcher = CssMatcher(documentStyleRules, documentMode)
        self.__default_element_style_resolver: DefaultElementStyleResolver = defaultElementStyleResolver
        self.__cascading_order_resolver: CssCascadingOrderResolver = cascadingOrderResolver
        self.__interdependency_resolver: CssInterdependencyResolver = interdependencyResolver
        self.__document_mode: CssDocumentMode = documentMode
        self.__default_quirks_body_color: DrColor = defaultQuirksBodyColor
        self.__computed_declaration_resolver: CssComputedDeclarationResolver = computedDeclarationResolver
        self.__ancestor_css: list[ResolvedCss] = []
        self.__body_color: DrColor = None

    def calculate_and_fill_pseudo_element_declarations(self, matchedRules: CssMatchedRules, part: HtmlElementPart) -> None:
        # Fill declarations for the pseudo-element if there are any CSS rules for that pseudo-element in the
        # document's stylesheet. Implicit elements don't have pseudo-elements.
        # Pseudo-elements that have no matched rules cannot have any content and are ignored.
        rules = matchedRules.get_rules(part)
        if len(rules) > 0:
            pseudo_element_declarations = self.calculate_pseudo_element_declarations(rules)
            current_css = self.get_current_css()
            # The parent's declarations are stored first, then the pseudo-element's are stored next to them.
            current_css.set_declarations(part, pseudo_element_declarations)

    def calculate_from_cascade(self, declarations: CssDeclarationCollectionBuilder, element: IElementProvider, matchedRules: list[CssStyleRule], additionalInlineDeclarations: CssDeclarationCollection) -> None:
        # Reset the cascade resolver to initial state.
        self.__cascading_order_resolver.clear()
        # Default CSS style and presentational hints.
        default_style_declarations = self.__default_element_style_resolver.get_declarations(element)

        self.__cascading_order_resolver.add(default_style_declarations, CssDeclarationOrigin.UserAgent, CssSelectorSpecificity.PresentationalHintSpecificity)

        # In Quirks mode, tables get the 'color' value from the <body> element.
        if self.__document_mode == CssDocumentMode.Quirks and element.element_name == "table":
            color = self.__body_color if self.__body_color is not None else self.__default_quirks_body_color
            if color is not None:
                builder = CssDeclarationCollectionBuilder()
                builder.add(CssSpecifiedDeclaration("color", CssHashValue.from_color(color)))
                self.__cascading_order_resolver.add(builder.get_declarations(), CssDeclarationOrigin.UserAgent, CssSelectorSpecificity.InlineStyleSpecificity)

        # Author style sheet.
        for rule in matchedRules:
            for selector in rule.selectors:
                self.__cascading_order_resolver.add(rule.declarations, CssDeclarationOrigin.Author, selector.specificity)

        # 'style' HTML attribute.
        style_declarations = None
        if isinstance(element, IInlineStyleDeclarationsProvider):
            style_declarations = element.inline_style
        else:
            inline_style = element.get_attribute_value("style")
            if stringutil.has_chars(inline_style):
                style_declarations = CssParser.parse_declarations(inline_style, self.__document_mode)
        if style_declarations is not None and style_declarations.count != 0:
            self.__cascading_order_resolver.add(style_declarations, CssDeclarationOrigin.Author, CssSelectorSpecificity.InlineStyleSpecificity)

        # Additional inline declarations, processed as if appended to the end of the 'style' attribute.
        if additionalInlineDeclarations is not None:
            self.__cascading_order_resolver.add(additionalInlineDeclarations, CssDeclarationOrigin.Author, CssSelectorSpecificity.InlineStyleSpecificity)

        self.__cascading_order_resolver.resolve(declarations)

    def calculate_from_parent_element(self, declarations: CssDeclarationCollectionBuilder) -> None:
        if len(self.__ancestor_css) == 0:
            return

        parent_element_declarations = self.get_current_css().declarations
        cssinheritanceresolver.resolve(declarations, parent_element_declarations)

    def calculate_pseudo_element_declarations(self, rules: list[CssStyleRule]) -> CssDeclarationCollection:

        if len(rules) == 0:
            return CssDeclarationCollection.Empty

        declarations = CssDeclarationCollectionBuilder()

        # Calculate rules applied through the CSS cascade.
        self.__cascading_order_resolver.clear()
        for rule in rules:
            for selector in rule.selectors:
                self.__cascading_order_resolver.add(rule.declarations, CssDeclarationOrigin.Author, selector.specificity)
        self.__cascading_order_resolver.resolve(declarations)

        # The element itself is the parent for its pseudo-elements.
        parent_element_declarations = self.get_declarations()
        cssinheritanceresolver.resolve(declarations, parent_element_declarations)

        return self.resolve_computed_values(declarations, True)

    @property
    def default_element_style_resolver(self) -> DefaultElementStyleResolver:
        return self.__default_element_style_resolver

    @default_element_style_resolver.setter
    def default_element_style_resolver(self, value: DefaultElementStyleResolver) -> None:
        self.__default_element_style_resolver = value

    def get_ancestor_css(self, depth: int) -> ResolvedCss:
        count = len(self.__ancestor_css)
        index = count - depth
        if 0 <= index < count:
            return self.__ancestor_css[index]
        return ResolvedCss.Empty

    def get_current_css(self) -> ResolvedCss:
        return self.get_ancestor_css(1)

    @overload
    def get_declarations(self) -> CssDeclarationCollection: ...
    @overload
    def get_declarations(self, part: HtmlElementPart, /) -> CssDeclarationCollection: ...
    def get_declarations(self, part: HtmlElementPart = ..., /) -> CssDeclarationCollection:
        if part is ...:
            part = HtmlElementPart.Element
        current_css = self.get_current_css()
        return current_css.get_declarations(part)

    def get_root_css(self) -> ResolvedCss:
        return self.get_ancestor_css(len(self.__ancestor_css))

    def get_selector_declarations(self) -> CssDeclarationCollection:
        return self.get_current_css().get_selector_declarations()

    def get_selectors(self) -> list[CssSelector]:
        return self.get_current_css().selectors

    def pop_element(self) -> None:
        self.__ancestor_css.pop()
        self.__css_matcher.pop()

    @overload
    def push_element(self, element: IElementProvider, /) -> None: ...
    @overload
    def push_element(self, element: IElementProvider, additionalInlineDeclarations: CssDeclarationCollection, /) -> None: ...
    def push_element(self, element: IElementProvider, additionalInlineDeclarations: CssDeclarationCollection = ..., /) -> None:
        if additionalInlineDeclarations is ...:
            additionalInlineDeclarations = None

        declarations = CssDeclarationCollectionBuilder()
        matched_rules = self.__css_matcher.push(element)

        # Implicit elements don't exist in original HTML code and don't have declarations from cascade.
        if not element.is_implicit:
            self.calculate_from_cascade(declarations, element, matched_rules.get_rules(HtmlElementPart.Element), additionalInlineDeclarations)

        self.calculate_from_parent_element(declarations)
        self.resolve_interdependency(declarations, element)

        # A resolved declaration list must contain only computed (not specified) values.
        resolved_element_declarations = self.resolve_computed_values(declarations, False)
        resolved_element_declarations.debug_check_all_computed()

        # Saving the "color" value for the body. This is the color the table gets in the quirk mode by default.
        if element.element_name == "body":
            self.__body_color = resolved_element_declarations.get_color("color")

        resolved_css = ResolvedCss(resolved_element_declarations, matched_rules)
        self.__ancestor_css.append(resolved_css)

        self.calculate_and_fill_pseudo_element_declarations(matched_rules, HtmlElementPart.Before)
        self.calculate_and_fill_pseudo_element_declarations(matched_rules, HtmlElementPart.After)

    def resolve_computed_values(self, declarations: CssDeclarationCollectionBuilder, isPseudoElement: bool) -> CssDeclarationCollection:
        root_declarations = self.get_root_css().declarations
        parent_declarations = self.get_current_css().declarations
        return self.__computed_declaration_resolver.resolve_to_computed(
            declarations.get_declarations(), parent_declarations, root_declarations, isPseudoElement)

    def resolve_interdependency(self, declarations: CssDeclarationCollectionBuilder, element: IElementProvider) -> None:
        self.__interdependency_resolver.resolve(declarations, element)