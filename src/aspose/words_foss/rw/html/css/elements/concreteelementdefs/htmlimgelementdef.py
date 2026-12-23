from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.elements.htmlelementdef import HtmlElementDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdocumentmode import CssDocumentMode
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    CssDocumentMode = _lazy_import(globals(), 'CssDocumentMode', 'aspose.words_foss.rw.html.css.cssdocumentmode', 'CssDocumentMode')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


def _map_case(value: str, upper: bool) -> str:
    chars: list[str] = []
    for ch in value:
        mapped = ch.upper() if upper else ch.lower()
        chars.append(mapped if len(mapped) == 1 else ch)
    return "".join(chars)


class HtmlImgElementDef(HtmlElementDef):
    def __init__(self, documentMode: CssDocumentMode) -> None:
        super().__init__()
        self.__document_mode: CssDocumentMode = documentMode

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...
    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        # User agent (default) style.
        if _map_case(element.get_attribute_value("type", ""), True) == "HIDDEN":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.none()))

        # Presentational hints.

        # "align" attribute
        # "center" and "middle" values should be mapped to special CSS property values
        # that align this element's vertical middle with the parent element's baseline.
        # Consider implementing that special CSS value (for example, "-aw-baseline-middle"),
        # if the CSS "middle" value causes trouble.
        align = _map_case(element.get_attribute_value("align", ""), False)
        if align == "left":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.left()))
            if self.__document_mode == CssDocumentMode.Quirks:
                three_px: CssValue = CssLengthValue(3, CssUnit.Px)
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-right", three_px))
        elif align == "right":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.right()))
            if self.__document_mode == CssDocumentMode.Quirks:
                three_px: CssValue = CssLengthValue(3, CssUnit.Px)
                cssDeclarations.add_or_replace(CssSpecifiedDeclaration("margin-left", three_px))
        elif align == "top":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.top()))
        elif align == "baseline":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.baseline()))
        elif align == "texttop":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.text_top()))
        elif align in ("center", "middle", "absmiddle", "abscenter"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.middle()))
        elif align == "bottom":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.bottom()))
        # Other 'align' attribute values are ignored.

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
        # within a hyperlink. But we ignore this rule because all popular browsers ignore this rule too.
        border_value = htmlutil.parse_non_negative_integer(element.get_attribute_value("border"))
        if border_value > 0:
            border_width: CssValue = CssLengthValue(border_value, CssUnit.Px)
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-width", border_width))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-width", border_width))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-width", border_width))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-width", border_width))

            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.solid()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.solid()))