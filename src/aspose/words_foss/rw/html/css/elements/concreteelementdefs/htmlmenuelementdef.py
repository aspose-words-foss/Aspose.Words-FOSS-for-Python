from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlMenuElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        nesting_level = 0
        max_nesting_level = 2
        parent = element.get_parent_element()
        while (parent is not None) and (nesting_level < max_nesting_level):
            if (
                parent.element_name == "ol"
                or parent.element_name == "ul"
                or parent.element_name == "dir"
                or parent.element_name == "menu"
            ):
                nesting_level += 1
            parent = parent.get_parent_element()

        if nesting_level == 0:
            list_style_type_value = CssValue.disc()
        elif nesting_level == 1:
            list_style_type_value = CssValue.circle()
        else:
            list_style_type_value = CssValue.square()
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", list_style_type_value))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("-aw-padding-start", CssLengthValue(40, CssUnit.Px)))