from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ElementDef = _lazy_import(globals(), 'ElementDef', 'aspose.words_foss.rw.html.css.elements.elementdef', 'ElementDef')


class HtmlMarqueeElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # Presentational hints.

        ElementDef.translate_bg_color_attribute_to_css(element, cssDeclarations)
        HtmlElementDef.translate_height_attribute_to_css(element, cssDeclarations)
        HtmlElementDef.translate_width_attribute_to_css(element, cssDeclarations)

        # "hspace" attribute
        hspace_value = CssValue.parse_legacy_dimension(element.get_attribute_value("hspace"))
        if hspace_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", hspace_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", hspace_value))

        # "vspace" attribute
        vspace_value = CssValue.parse_legacy_dimension(element.get_attribute_value("vspace"))
        if vspace_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-top", vspace_value))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-bottom", vspace_value))