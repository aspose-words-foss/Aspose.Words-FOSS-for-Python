from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')
    IHtmlElementProvider = _lazy_import(globals(), 'IHtmlElementProvider', 'aspose.words_foss.rw.html.ihtmlelementprovider', 'IHtmlElementProvider')


class HtmlFontElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # User agent (default) style.
        # "color" attribute
        color_value = CssValue.parse_legacy_color(element.get_attribute_value("color"))
        if color_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("color", color_value))

        # "face" attribute
        face_value = element.get_attribute_value("face")
        if face_value is not None and face_value.strip() != "":
            # WORDSNET-4667 Multiple font families specified in HTML are not imported as expected.
            # Attribute "face" may have list of fonts separated by comma.
            font_values = face_value.split(",")

            css_value_list = CssValueList()
            for value in font_values:
                font_value = value.strip()
                if font_value:
                    css_value_list.add(CssValue.create_font_family_value(font_value))

            cssDeclarations.add_or_replace(
                CssSpecifiedDeclaration(
                    "font-family",
                    CssFontFamilyPropertyValue(css_value_list)))

        # "size" attribute
        size_value = CssValue.parse_legacy_font_size(element.get_attribute_value("size"))
        if size_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-size", size_value))