from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssurivalue import CssUriValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUriValue = _lazy_import(globals(), 'CssUriValue', 'aspose.words_foss.rw.html.css.rules.values.cssurivalue', 'CssUriValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    ElementDef = _lazy_import(globals(), 'ElementDef', 'aspose.words_foss.rw.html.css.elements.elementdef', 'ElementDef')
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlBodyElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # User agent (default) style.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))

        # Presentational hints.

        # The "link", "alink", and "vlink" attributes are not supported.
        # WORDSNET-8615 "background" attribute is not supported in HTML5 but we support it.
        HtmlBodyElementDef.translate_background_attribute_to_css(element, cssDeclarations)

        # Margin attributes

        top_margin_value = HtmlBodyElementDef.map_first_met_attribute_to_margin_value(element, ["marginheight", "topmargin"])
        if top_margin_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-top", top_margin_value))

        right_margin_value = HtmlBodyElementDef.map_first_met_attribute_to_margin_value(element, ["marginwidth", "rightmargin"])
        if right_margin_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", right_margin_value))

        bottom_margin_value = HtmlBodyElementDef.map_first_met_attribute_to_margin_value(element, ["marginheight", "bottommargin"])
        if bottom_margin_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-bottom", bottom_margin_value))

        left_margin_value = HtmlBodyElementDef.map_first_met_attribute_to_margin_value(element, ["marginwidth", "leftmargin"])
        if left_margin_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", left_margin_value))

        # End of margin attributes

        ElementDef.translate_bg_color_attribute_to_css(element, cssDeclarations)

        # "text" attribute
        text_value = CssValue.parse_legacy_color(element.get_attribute_value("text"))
        if text_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("color", text_value))

    @staticmethod
    def map_first_met_attribute_to_margin_value(element: IHtmlElementProvider, attributeNames: list[str]) -> CssValue:
        result = None
        for attribute_name in attributeNames:
            attribute_value = element.get_attribute_value(attribute_name)
            if attribute_value is not None:
                result = CssValue.parse_legacy_pixel_length(attribute_value)
                break

        # The HTML 5 specification says that <body> elements should have default 8px margins.
        # We do not apply the default margins (return null), because in Word documents we have page margins.
        return result

    @staticmethod
    def translate_background_attribute_to_css(element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # "background" attribute
        background_uri = element.get_attribute_value("background")
        if background_uri is not None:
            background_value = CssUriValue(background_uri)
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("background-image", background_value))