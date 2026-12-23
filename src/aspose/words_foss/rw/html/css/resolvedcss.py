from __future__ import annotations

from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
from aspose.words_foss.rw.html.css.cssmatchedrules import CssMatchedRules
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.rw.html.css.csscascadingorderresolver import CssCascadingOrderResolver
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdeclarationorigin import CssDeclarationOrigin
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    CssCascadingOrderResolver = _lazy_import(globals(), 'CssCascadingOrderResolver', 'aspose.words_foss.rw.html.css.csscascadingorderresolver', 'CssCascadingOrderResolver')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssDeclarationOrigin = _lazy_import(globals(), 'CssDeclarationOrigin', 'aspose.words_foss.rw.html.css.cssdeclarationorigin', 'CssDeclarationOrigin')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')


class ResolvedCss:
    Empty: ResolvedCss

    def __init__(self, declarations: CssDeclarationCollection, rules: CssMatchedRules) -> None:

        self.__declarations: CssDeclarationCollection = declarations
        self.__selectors: list[CssSelector] = rules.get_selectors(HtmlElementPart.Element)
        self.__rules: CssMatchedRules = rules
        self.__pseudo_element_declarations: IntToObjDictionary[CssDeclarationCollection] = None

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    def get_declarations(self, part: HtmlElementPart) -> CssDeclarationCollection:
        if part == HtmlElementPart.Element:
            result = self.__declarations
        elif self.__pseudo_element_declarations is not None:
            result = self.__pseudo_element_declarations[int(part)]
            if result is None:
                result = CssDeclarationCollection.Empty
        else:
            result = CssDeclarationCollection.Empty

        return result

    def get_selector_declarations(self) -> CssDeclarationCollection:
        declarations_builder = CssDeclarationCollectionBuilder()
        resolver = CssCascadingOrderResolver()
        for rule in self.__rules.get_rules(HtmlElementPart.Element):
            for selector in rule.selectors:
                resolver.add(rule.declarations, CssDeclarationOrigin.Author, selector.specificity)
        resolver.resolve(declarations_builder)
        return declarations_builder.get_declarations()

    @property
    def selectors(self) -> list[CssSelector]:
        return self.__selectors

    def set_declarations(self, part: HtmlElementPart, declarations: CssDeclarationCollection) -> None:

        if self.__pseudo_element_declarations is None:
            self.__pseudo_element_declarations = IntToObjDictionary()

        existing_declarations = self.__pseudo_element_declarations[int(part)]
        if existing_declarations is None:
            self.__pseudo_element_declarations[int(part)] = declarations
        else:
            # Replacing declarations is not allowed.
            pass


ResolvedCss.Empty = ResolvedCss(CssDeclarationCollection.Empty, CssMatchedRules())