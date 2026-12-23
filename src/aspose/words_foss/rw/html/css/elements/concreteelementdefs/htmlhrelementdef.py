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
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_non_negative_integer
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    parse_non_negative_integer = _lazy_import(globals(), 'parse_non_negative_integer', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_non_negative_integer')


class HtmlHRElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.block()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("color", CssValue.gray()))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", CssValue.one_px()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", CssValue.one_px()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.one_px()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", CssValue.one_px()))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.inset()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.inset()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.inset()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.inset()))

        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", CssValue.auto()))
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", CssValue.auto()))

        # Presentational hints.

        # "align" attribute
        align_value = element.get_attribute_value("align", "").lower()
        if align_value == "center":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", CssValue.auto()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", CssValue.auto()))
        elif align_value == "left":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", CssValue.zero()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", CssValue.auto()))
        elif align_value == "right":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", CssValue.auto()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", CssValue.zero()))
        else:
            # Other 'align' attribute values are ignored.
            pass

        # Border style if both "color" and "noshade" attribute is not present.
        if element.get_attribute_value("color") is not None or element.get_attribute_value("noshade") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))

            # "color" attribute
            # The following code violates the HTML 5 specification, but browsers do the same.
            color_value = CssValue.parse_legacy_color(element.get_attribute_value("color"))
            if color_value is not None:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", color_value))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", color_value))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", color_value))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", color_value))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("background-color", color_value))
            elif element.get_attribute_value("noshade") is not None:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-color", CssValue.gray()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-color", CssValue.gray()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-color", CssValue.gray()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-color", CssValue.gray()))
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("background-color", CssValue.gray()))

        # "size" attribute
        # The algrorithm of parsing a "size" attribute value provided in HTML 5 is too complicated.
        # It states that "size" must affect "border-size" properties, but it is not the case in modern browsers.
        # The following code mimics Google Chrome behavior instead.
        # This code assumes that a UA style sheet sets HR's "border-width" properties to 1px.
        size_value_str = element.get_attribute_value("size")
        if size_value_str is None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("height", CssValue.zero()))
        else:
            size_value = parse_non_negative_integer(size_value_str)
            if size_value <= 1:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", CssValue.zero()))
            height_value = CssValue.zero() if size_value <= 2 else CssLengthValue(size_value - 2, CssUnit.Px)
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("height", height_value))

        HtmlElementDef.translate_width_attribute_to_css(element, cssDeclarations)