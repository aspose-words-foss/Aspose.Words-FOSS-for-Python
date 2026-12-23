from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.elementdef import ElementDef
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


class HtmlElementDef(ElementDef):
    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_overridable_font_styles(self, element: IElementProvider | IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            raise TypeError("Unable to cast the element to IHtmlElementProvider.")
        # Most HTML element don't have default overridable CSS styles.

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IElementProvider | IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            raise TypeError("Unable to cast the element to IHtmlElementProvider.")
        raise NotImplementedError

    @staticmethod
    def translate_align_attribute_to_css(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, allowAbsmiddleValue: bool) -> None:
        text_align = "text-align"
        value = element.get_attribute_value("align", "").lower()
        if value in ("middle", "center"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration(text_align, CssValue.aw_center()))
        elif value == "absmiddle":
            if allowAbsmiddleValue:
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration(text_align, CssValue.center()))
        elif value == "left":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration(text_align, CssValue.aw_left()))
        elif value == "right":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration(text_align, CssValue.aw_right()))
        elif value == "justify":
            # WORDSNET-7232 MS Word processes "justify" value of "align" attribute as "start" (the initial value
            # of the "text-align" attribute). So do we.
            cssDeclarations.remove(text_align)
        else:
            # Other 'align' attribute values are ignored.
            pass

    @staticmethod
    def translate_height_attribute_to_css(element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # "height" attribute
        height_value = CssValue.parse_legacy_dimension(element.get_attribute_value("height"))
        if height_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("height", height_value))

    @staticmethod
    def translate_width_attribute_to_css(element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # "width" attribute
        width_value = CssValue.parse_legacy_dimension(element.get_attribute_value("width"))
        if width_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("width", width_value))