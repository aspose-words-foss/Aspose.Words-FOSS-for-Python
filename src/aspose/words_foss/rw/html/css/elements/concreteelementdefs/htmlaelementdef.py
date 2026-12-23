from __future__ import annotations

from typing import overload

from aspose.foundation.drawing.drcolor import DrColor
from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssHashValue = _lazy_import(globals(), 'CssHashValue', 'aspose.words_foss.rw.html.css.rules.values.csshashvalue', 'CssHashValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssTextDecorationPropertyValue = _lazy_import(globals(), 'CssTextDecorationPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue', 'CssTextDecorationPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlAElementDef(HtmlElementDef):
    DefaultColorHtml: DrColor = DrColor(0, 0, 0xEE)

    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__default_color: DrColor = (
            DrColor.Blue if applyFormattingAsMsWord else HtmlAElementDef.DefaultColorHtml
        )

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.

        # If the href attribute is not present, the <a> tag is not a hyperlink.
        if element.get_attribute_value("href") is None:
            return

        # WORDSNET-27579 These declarations may or may not be overridable depending on the element's position
        # in the HTML tree. They may be removed at a later stage where the element's position is known.
        cssDeclarations.add_or_replace(
            CssSpecifiedDeclaration("color", CssHashValue.from_color(self.__default_color))
        )
        cssDeclarations.add_or_replace(
            CssSpecifiedDeclaration("text-decoration", CssTextDecorationPropertyValue(CssValue.underline()))
        )