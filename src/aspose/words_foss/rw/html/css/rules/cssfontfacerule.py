from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.cssrule import CssRule
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontsource import CssFontSource
    from aspose.words_foss.rw.html.css.rules.cssruletype import CssRuleType
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csssrcpropertyvalue import CssSrcPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssRuleType = _lazy_import(globals(), 'CssRuleType', 'aspose.words_foss.rw.html.css.rules.cssruletype', 'CssRuleType')
    CssSrcPropertyValue = _lazy_import(globals(), 'CssSrcPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csssrcpropertyvalue', 'CssSrcPropertyValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    EmbeddedFontStyle = _lazy_import(globals(), 'EmbeddedFontStyle', 'aspose.words_foss.model.fonts.embeddedfontstyle', 'EmbeddedFontStyle')


class CssFontFaceRule(CssRule):
    def __init__(self, declarations: CssDeclarationCollection) -> None:
        super().__init__(CssRuleType.FontFace)

        self.__declarations = declarations

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    def declares_font_family(self, fontFamily: str) -> bool:
        font_family_declaration = self.declarations["font-family"]
        if font_family_declaration is not None and isinstance(
            font_family_declaration.value, CssFontFamilyPropertyValue
        ):
            for i in range(font_family_declaration.value.count):
                font_family_value = font_family_declaration.value[i]
                value_type = font_family_value.value_type
                if value_type == CssValueType.Identifier:
                    declared_font_family = font_family_value.value
                elif value_type == CssValueType.String:
                    declared_font_family = font_family_value.value
                else:
                    continue

                if stringutil.equals_ordinal_ignore_case(fontFamily, declared_font_family):
                    return True

        return False

    def get_embedded_font_style(self) -> EmbeddedFontStyle:
        return EmbeddedFontStyle(self.get_font_style_int_value())

    def get_font_style(self) -> FontStyle:
        return FontStyle(self.get_font_style_int_value())

    def get_font_style_int_value(self) -> int:
        # regular       = 0x0 (0b00)
        # bold          = 0x1 (0b01)
        # italic        = 0x2 (0b10)
        # bold + italic = 0x3 (0b11)
        result = 0
        if cssutil.is_bold_font(self.declarations, "font-weight") == NullableBool.True_:
            result |= 0x1
        if cssutil.is_italic_font(self.declarations, "font-style") == NullableBool.True_:
            result |= 0x2
        return result

    def get_sources(self) -> list[CssFontSource]:
        src_declaration = self.declarations["src"]
        if src_declaration is not None and isinstance(src_declaration.value, CssSrcPropertyValue):
            src_property_value = src_declaration.value
            return src_property_value.font_sources

        return None

    def to_css(self) -> str:
        return "@font-face { " + self.declarations.get_shorthand_version().to_css() + " }"