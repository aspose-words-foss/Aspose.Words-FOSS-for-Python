from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ElementDef = _lazy_import(globals(), 'ElementDef', 'aspose.words_foss.rw.html.css.elements.elementdef', 'ElementDef')


class HtmlTRElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.table_row()))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", CssValue.inherit()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", CssValue.inherit()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", CssValue.inherit()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", CssValue.inherit()))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.inherit()))

        if element.get_attribute_value("hidden") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("visibility", CssValue.collapse()))

        # Presentational hints.

        # The "background" attribute is not supported.

        HtmlElementDef.translate_align_attribute_to_css(element, cssDeclarations, True)
        ElementDef.translate_v_align_attribute_to_css(element, cssDeclarations)

        # "height" attribute
        # Read HTML row height. Normally, there is no such attribute, but we do write it
        # (like Microsoft Word) for last row to support misaligned columns.
        height_str = element.get_attribute_value("height")
        if stringutil.has_chars(height_str):
            height_value = CssValue.parse_legacy_dimension(height_str)
            if height_value is None:
                height_value = CssValue.parse_legacy_pixel_length(height_str)
            if height_value is not None:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("height", height_value))

        ElementDef.translate_bg_color_attribute_to_css(element, cssDeclarations)

        # Parent TABLE's attributes.

        # Find the parent TABLE element.
        parent = element.get_parent_element()
        if parent is not None and (parent.element_name == "thead" or parent.element_name == "tbody" or parent.element_name == "tfoot"):
            parent = parent.get_parent_element()

        # Process parent TABLE's attributes.
        if parent is not None and parent.element_name == "table":
            # "rules" attribute
            rules = parent.get_attribute_value("rules", "")
            if rules is not None and rules.lower() == "rows":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))

                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.solid()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.solid()))

    def can_be_hidden(self) -> bool:
        return False