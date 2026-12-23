from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUserAgentFormatting = _lazy_import(globals(), 'CssUserAgentFormatting', 'aspose.words_foss.rw.html.css.cssuseragentformatting', 'CssUserAgentFormatting')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class ElementDef:
    def apply_default_css(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder, omittedFormatting: CssUserAgentFormatting) -> None:
        # The 'dir' attribute affects 'unicode-bidi' but this style has lower priority than the default 'unicode-bidi'
        # style of the element, so it is applied before default styles.
        ElementDef.translate_dir_attribute_to_css(element, cssDeclarations)

        # Default styles of the element that cannot be overridden by target document formatting.
        self.apply_styles(element, cssDeclarations)

        # Default styles of the element that can be overridden by target document formatting.
        if (omittedFormatting & CssUserAgentFormatting.Font) == 0:
            self.apply_overridable_font_styles(element, cssDeclarations)

        # Value of the 'hidden' attribute has higher priority than default 'display' style of the element,
        # so it is applied after default styles.
        if self.can_be_hidden():
            ElementDef.translate_hidden_attribute_to_css(element, cssDeclarations)

    def apply_overridable_font_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # Empty method. Expected to be implemented in descendant classes.
        pass

    def apply_styles(self, element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        raise NotImplementedError

    def can_be_hidden(self) -> bool:
        # For most HTML elements the "hidden" attribute is translated to "display:none".
        return True

    @staticmethod
    def translate_bg_color_attribute_to_css(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # "bgcolor" attribute
        bgcolor_value = CssValue.parse_legacy_color(element.get_attribute_value("bgcolor"))
        if bgcolor_value is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("background-color", bgcolor_value))

    @staticmethod
    def translate_dir_attribute_to_css(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        dir_value = element.get_attribute_value("dir", "").lower()
        if dir_value == "ltr":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("direction", CssValue.ltr()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("unicode-bidi", CssValue.embed()))
        elif dir_value == "rtl":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("direction", CssValue.rtl()))
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("unicode-bidi", CssValue.embed()))
        else:
            # Other 'align' attribute values are ignored.
            pass

    @staticmethod
    def translate_hidden_attribute_to_css(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        if element.get_attribute_value("hidden") is not None:
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("display", CssValue.none()))

    @staticmethod
    def translate_v_align_attribute_to_css(element: IElementProvider, cssDeclarations: CssDeclarationCollectionBuilder) -> None:
        # "valign" attribute
        valign_value = element.get_attribute_value("valign", "").lower()
        if valign_value == "top":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.top()))
        elif valign_value == "middle":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.middle()))
        elif valign_value == "bottom":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.bottom()))
        elif valign_value == "baseline":
            cssDeclarations.add_or_replace(CssSpecifiedDeclaration("vertical-align", CssValue.baseline()))
        else:
            # Other 'valign' attribute values are ignored.
            pass