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


class HtmlEmbedElementDef(HtmlElementDef):

    @overload
    def apply_styles(self, element: IHtmlElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    @overload
    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None: ...

    def apply_styles(self, element: IHtmlElementProvider | IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, /) -> None:
        if not isinstance(element, IHtmlElementProvider):
            # The IElementProvider overload is the base class's, which C# keeps visible.
            HtmlElementDef.apply_styles(self, element, cssDeclarations)
            return

        # Presentational hints.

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
        # that align IFRAME's vertical middle with the parent element's baseline.
        # Consider implementing that special CSS value (for example, "-aw-baseline-middle"),
        # if the CSS "middle" value causes trouble.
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