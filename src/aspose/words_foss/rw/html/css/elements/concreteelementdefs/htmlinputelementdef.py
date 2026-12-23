from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.htmlcommon.htmlutil import parse_non_negative_integer
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    parse_non_negative_integer = _lazy_import(globals(), 'parse_non_negative_integer', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'parse_non_negative_integer')


class HtmlInputElementDef(HtmlElementDef):

    def __init__(self, documentMode: CssDocumentMode) -> None:
        super().__init__()
        self.__document_mode: CssDocumentMode = documentMode

    @overload
    def apply_overridable_font_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_overridable_font_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        cssDeclarations.add_or_replace(CssSpecifiedDeclaration("font-family", CssFontFamilyPropertyValue(CssIdentifierValue("sans-serif"))))

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        element_type = element.get_attribute_value("type", "")
        if element_type.isascii() and element_type.lower() == "hidden":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.none()))

        # Presentational hints.

        # The "size" attribute is not supported at the moment, as its processing requires information
        # about element's font.
        element_type = element.get_attribute_value("type", "")
        if element_type.isascii() and element_type.lower() == "image":
            # "align" attribute
            align = element.get_attribute_value("align", "").lower()
            if align == "left":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.left()))
            elif align == "right":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.right()))
            elif align == "top":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.top()))
            elif align == "baseline":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.baseline()))
            elif align == "texttop":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.text_top()))
            # "center" and "middle" values should be mapped to special CSS property values
            # that align this element's vertical middle with the parent element's baseline.
            # Consider implementing that special CSS value (for example, "-aw-baseline-middle"),
            # if the CSS "middle" value causes trouble.
            elif align in ("center", "middle", "absmiddle", "abscenter"):
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.middle()))
            elif align == "bottom":
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.bottom()))
            else:
                # Other 'align' attribute values are ignored.
                pass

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

            # "border" attribute
            # As stated by the HTML 5 specification, the following rules only apply when an element is contained
            # within a hyperlink. I hope, checking that parent element is an anchor is enough.
            parent = element.get_parent_element()
            if parent is not None and parent.element_name == "a":
                border_value = parse_non_negative_integer(element.get_attribute_value("border"))
                if border_value > 0:
                    border_width = CssLengthValue(border_value, CssUnit.Px)
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", border_width))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", border_width))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", border_width))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", border_width))

                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.solid()))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.solid()))
                    cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))

        if self.__document_mode == CssDocumentMode.Quirks:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("box-sizing", CssValue.border_box()))