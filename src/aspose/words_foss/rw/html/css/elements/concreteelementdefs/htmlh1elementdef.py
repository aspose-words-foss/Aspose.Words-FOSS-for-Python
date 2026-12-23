from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlH1ElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_overridable_font_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if self.__apply_formatting_as_ms_word:
            font_size_value = CssLengthValue(24.0, CssUnit.Pt)
        else:
            font_size_value = HtmlH1ElementDef.get_html_font_size(element)
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-size", font_size_value))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-weight", CssValue.bold()))

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        # Presentational hints.
        HtmlElementDef.translate_align_attribute_to_css(element, cssDeclarations, False)

    @staticmethod
    def get_html_font_size(element: IHtmlElementProvider) -> CssLengthValue:
        nesting_level = 0
        max_nesting_level = 5
        parent = element.get_parent_element()
        while (parent is not None) and (nesting_level < max_nesting_level):
            if (parent.element_name == "article" or
                    parent.element_name == "aside" or
                    parent.element_name == "nav" or
                    parent.element_name == "section"):
                nesting_level += 1
            parent = parent.get_parent_element()

        if nesting_level == 0:
            font_size_value = CssLengthValue(2.0, CssUnit.Em)
        elif nesting_level == 1:
            font_size_value = CssLengthValue(1.5, CssUnit.Em)
        elif nesting_level == 2:
            font_size_value = CssLengthValue(1.17, CssUnit.Em)
        elif nesting_level == 3:
            font_size_value = CssLengthValue(1.0, CssUnit.Em)
        elif nesting_level == 4:
            font_size_value = CssLengthValue(0.83, CssUnit.Em)
        else:
            font_size_value = CssLengthValue(0.67, CssUnit.Em)

        return font_size_value