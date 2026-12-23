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
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlColgroupElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.table_column_group()))
        if element.get_attribute_value("hidden") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("visibility", CssValue.collapse()))

        # Presentational hints.

        # Parent TABLE's "rules" attribute
        parent = element.get_parent_element()
        if parent is not None and parent.element_name == "table":
            rules = parent.get_attribute_value("rules", "")
            # string.Equals with OrdinalIgnoreCase: only ASCII letters match "groups"
            if rules is not None and rules.isascii() and rules.lower() == "groups":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))

    def can_be_hidden(self) -> bool:
        return False