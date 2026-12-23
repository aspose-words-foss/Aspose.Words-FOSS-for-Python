from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class HtmlLIElementDef(HtmlElementDef):
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        super().__init__()
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.list_item()))
        # This style is applied only by Chrome. Firefox and Internet Explorer do not specify any special text alignment
        # on <li> elements. Although this style is uncommon, we still apply it for the following reasons:
        #  - during export this style helps to style <li> elements so that they look identical in all browsers;
        #  - Chrome is the most popular browser, so it is reasonable to use this browser's styles as a reference
        #    during import; moreover, Chrome formatting looks more consistent when a list contains mixed LTR and RTL items.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("text-align", CssValue.aw_match_parent()))

        if self.__apply_formatting_as_ms_word:
            return

        # Presentational hints.

        # "type" attribute
        type = element.get_attribute_value("type", "")

        if type == "1":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.decimal()))
        elif type == "a":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.lower_alpha()))
        elif type == "A":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.upper_alpha()))
        elif type == "i":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.lower_roman()))
        elif type == "I":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.upper_roman()))
        # SQ fix: nothing to do.

        lowered_type = type.lower()

        if lowered_type == "disc":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.disc()))
        elif lowered_type == "circle":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.circle()))
        elif lowered_type == "square":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("list-style-type", CssValue.square()))
        # SQ fix: nothing to do.