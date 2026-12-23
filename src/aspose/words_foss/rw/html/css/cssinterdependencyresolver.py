from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.cssuseragentformatting import CssUserAgentFormatting
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssUserAgentFormatting = _lazy_import(globals(), 'CssUserAgentFormatting', 'aspose.words_foss.rw.html.css.cssuseragentformatting', 'CssUserAgentFormatting')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssInterdependencyResolver:

    def __init__(self, omittedUserAgentFormatting: CssUserAgentFormatting) -> None:
        self.__omitted_user_agent_formatting = omittedUserAgentFormatting

    @staticmethod
    def replace_start_custom_property(declarations: CssDeclarationCollectionBuilder, customPropertyName: str, commonPropertyPrefix: str) -> None:
        custom_property_declaration = declarations[customPropertyName]
        if custom_property_declaration is None:
            return

        # Determine element's direction and writing mode.
        direction_declaration = declarations["direction"]
        is_rtl = (direction_declaration is not None) and direction_declaration.value.equals(CssValue.rtl())

        writing_mode_declaration = declarations["writing-mode"]
        is_vertical = (writing_mode_declaration is not None) and (
            writing_mode_declaration.value.equals(CssValue.vertical_lr())
            or writing_mode_declaration.value.equals(CssValue.vertical_rl()))

        # Determine what 'start' in the custom property name means based on element's direction and writing mode.
        if is_rtl:
            suffix = "bottom" if is_vertical else "right"
        else:
            suffix = "top" if is_vertical else "left"
        counterpart_property_name = commonPropertyPrefix + "-" + suffix

        # Write a common counterpart to the replaced custom property.
        # The custom properties has lower priority than their counterparts, so the replacement is only performed
        # if no counterpart property is applied to the element.
        counterpart_declaration = declarations[counterpart_property_name]
        if counterpart_declaration is None:
            declarations.add(CssSpecifiedDeclaration(counterpart_property_name, custom_property_declaration.value))
            declarations.set_flags(counterpart_property_name, declarations.get_flags(customPropertyName))

        # Remove the custom property.
        declarations.remove(custom_property_declaration.property_)

    def resolve(self, declarations: CssDeclarationCollectionBuilder, element: IElementProvider) -> None:
        # Here the directionality of the element has already been resolved, so custom direction-specific properties
        # can be replaced with their counterparts.
        self.replace_start_custom_property(declarations, "-aw-margin-start", "margin")
        self.replace_start_custom_property(declarations, "-aw-padding-start", "padding")

        # Values of 'align' attributes of outer elements should not affect table contents, but values of 'text-align'
        # properties of outer elements should. Here the table's 'text-align' value is resetted to the initial value
        # if its current value comes from an 'align' attribute.
        if element.element_name == "table":
            text_align = declarations["text-align"]
            if text_align is not None:
                if (text_align.value.equals(CssValue.aw_left())
                        or text_align.value.equals(CssValue.aw_center())
                        or text_align.value.equals(CssValue.aw_right())):
                    declarations.remove(text_align.property_)
                    declarations.add(CssSpecifiedDeclaration("text-align", CssValue.aw_start()))
                    declarations.mark_user_agent("text-align")

            border_collapse = declarations["border-collapse"]
            if (border_collapse is not None) and border_collapse.value.equals(CssValue.collapse()):
                # WORDSNET-9462 According to w3w we should ignore border-spacing if value of 'border-collapse' equals to 'collapse'.
                declarations.add_or_replace(CssSpecifiedDeclaration("border-spacing", CssValue.zero()))
                declarations.mark_user_agent("border-spacing")

        # This rule is a part of the user agent style sheet, but it depends on CSS property values of the element's parent,
        # so we have to apply it here.
        if element.element_name == "th":
            text_aling_declaration = declarations["text-align"]
            if (text_aling_declaration is None) or text_aling_declaration.value.equals(CssValue.aw_start()):
                declarations.add_or_replace(CssSpecifiedDeclaration("text-align", CssValue.center()))
                declarations.mark_user_agent("text-align")

        # The following rules affect the font size. They are not applied if it is overridden by the font size specified
        # in the target document.
        apply_default_font_formatting = (self.__omitted_user_agent_formatting & CssUserAgentFormatting.Font) == 0
        if apply_default_font_formatting:
            # WORDSNET-9334 In modern browsers, if an element has the "font-family:monospace" declaration, its font size
            # is changed to 10pt (as a result, "font-family:monospace" means "font-family:'Courier New';font-size:10pt").
            # However, the font size is not changed when the 'font-family' declaration contains a list of font families,
            # even if 'monospace' is on that list.
            if declarations["font-size"] is None:
                font_family_declaration = declarations["font-family"]
                if (font_family_declaration is not None) and font_family_declaration.value.equals(CssValue.monospace()):
                    declarations.add(CssSpecifiedDeclaration("font-size", CssLengthValue(10.0, CssUnit.Pt)))
                    declarations.mark_user_agent("font-size")