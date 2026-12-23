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


class HtmlIframeElementDef(HtmlElementDef):
    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # Presentational hints.

        # "frameborder" attribute
        frameborder_attribute_value = element.get_attribute_value("frameborder", "").lower()
        if (frameborder_attribute_value == "0") or (frameborder_attribute_value == "no"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-top-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-right-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-bottom-style", CssValue.none()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("border-left-style", CssValue.none()))

        # "align" attribute
        align_value = element.get_attribute_value("align", "").lower()
        if align_value == "left":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.left()))
        elif align_value == "right":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("float", CssValue.right()))
        elif align_value == "top":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.top()))
        elif align_value == "baseline":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.baseline()))
        elif align_value == "texttop":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.text_top()))
        # "center" and "middle" values should be mapped to special CSS property values
        # that align IFRAME's vertical middle with the parent element's baseline.
        # Consider implementing that special CSS value (for example, "-aw-baseline-middle"),
        # if the CSS "middle" value causes trouble.
        elif align_value in ("center", "middle", "absmiddle", "abscenter"):
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.middle()))
        elif align_value == "bottom":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.bottom()))
        else:
            # Other values of the 'align' attribute are ignored.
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