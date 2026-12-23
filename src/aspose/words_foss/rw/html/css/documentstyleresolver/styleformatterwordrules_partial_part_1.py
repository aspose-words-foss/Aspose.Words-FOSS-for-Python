from __future__ import annotations
from typing import overload

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


class StyleFormatterWordRules_partial_part_1:
    def apply_basic_formatting(self, style: Style) -> None:
        # WORDSNET-24917 MS Word sets the following default values for the Normal Web style.
        if style.style_identifier == StyleIdentifier.NormalWeb:
            style.semi_hidden = True
            style.unhide_when_used = True
            style.priority = 99
        self.apply_default_formatting(style)
        self.apply_formatting_from_element_selectors(style)

    @staticmethod
    def apply_default_formatting(style: Style) -> None:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules

        # Only paragraph styles have default formatting in MS Word.
        if style.type_ != StyleType.Paragraph:
            return

        default_para_pr = ParaPr()
        default_para_pr.alignment = ParagraphAlignment.Left
        default_para_pr.space_before = 100
        default_para_pr.space_before_auto = True
        default_para_pr.space_after = 100
        default_para_pr.space_after_auto = True
        default_para_pr.line_spacing = 240
        default_para_pr.line_spacing_rule = LineSpacingRule.Multiple
        default_para_pr.keep_with_next = False
        default_para_pr.keep_together = False

        style_identifier = style.style_identifier
        if style_identifier == StyleIdentifier.Heading1:
            default_font_size = 48
        elif style_identifier == StyleIdentifier.Heading2:
            default_font_size = 36
        elif style_identifier == StyleIdentifier.Heading3:
            default_font_size = 27
        elif style_identifier == StyleIdentifier.Heading5:
            default_font_size = 20
        elif style_identifier == StyleIdentifier.Heading6:
            default_font_size = 15
        else:
            default_font_size = 24

        default_run_pr = RunPr()
        default_run_pr.name_ascii = "Times New Roman"
        default_run_pr.name_bi = "Times New Roman"
        default_run_pr.name_other = "Times New Roman"
        default_run_pr.complex_name_far_east = ComplexFontName.from_theme(ThemeFontCore.MinorEastAsia)
        default_run_pr.size = default_font_size
        default_run_pr.size_bi = default_font_size
        default_run_pr.color = DrColor.Empty

        if style.style_identifier == StyleIdentifier.Heading1:
            default_run_pr.kerning = 36
        if style.is_heading:
            default_run_pr.bold = AttrBoolEx.True_
            default_run_pr.bold_bi = AttrBoolEx.True_
            default_run_pr.italic = AttrBoolEx.False_
            default_run_pr.italic_bi = AttrBoolEx.False_

        StyleFormatterWordRules.apply_formatting_to_style(style, default_para_pr, default_run_pr)

    def apply_formatting_from_element_selectors(self, style: Style) -> None:
        # In MS Word, declarations imported from 'p' and 'span' selectors are not applied to heading styles.
        if style.is_heading:
            return

        if style.type_ == StyleType.Paragraph:
            para_pr = self._StyleFormatterWordRules__para_pr_from_paragraph_selector
            run_pr = self._StyleFormatterWordRules__run_pr_from_paragraph_selector
        elif style.type_ == StyleType.Character:
            para_pr = None
            run_pr = self._StyleFormatterWordRules__run_pr_from_span_selector
        else:
            return

        from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules

        StyleFormatterWordRules.apply_formatting_to_style(style, para_pr, run_pr)

    @staticmethod
    def element_name_to_heading_style_identifier(elementName: str) -> StyleIdentifier:
        if elementName == "h1":
            return StyleIdentifier.Heading1
        if elementName == "h2":
            return StyleIdentifier.Heading2
        if elementName == "h3":
            return StyleIdentifier.Heading3
        if elementName == "h4":
            return StyleIdentifier.Heading4
        if elementName == "h5":
            return StyleIdentifier.Heading5
        if elementName == "h6":
            return StyleIdentifier.Heading6
        return StyleIdentifier.Nil

    @overload
    def get_and_format_style(self, styleIdentifier: StyleIdentifier, declarations: CssDeclarationCollection, /) -> Style: ...
    @overload
    def get_and_format_style(self, preferredName: str, styleType: StyleType, declarations: CssDeclarationCollection, /) -> Style: ...
    def get_and_format_style(self, styleIdentifier: StyleIdentifier | str, declarations: CssDeclarationCollection | StyleType, declarations_3: CssDeclarationCollection = ..., /) -> Style:
        if not isinstance(styleIdentifier, str):
            css_declarations = declarations
            # If the style exists, the basic formatting has been applied to it already.
            style = self._document.styles.get_by_sti(styleIdentifier, False)
            if style is None:
                # The style doesn't exist so we created it and set up its formatting.
                style = self._document.styles.get_by_sti(styleIdentifier, True)
                self.apply_basic_formatting(style)
            self.apply_additional_formatting(style, css_declarations)
            return style

        from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules

        preferred_name = styleIdentifier
        style_type = declarations
        css_declarations = declarations_3

        # WORDSNET-24917 Updates the 'MsoNormal' style in accordance with the MS Word behavior.
        # WORDSNET-27053 'MsoNormal' is only applicable to paragraphs.
        if style_type == StyleType.Paragraph and preferred_name.upper() == StyleFormatterWordRules._StyleFormatterWordRules__mso_normal_class_name.upper():
            style = self.get_and_format_style(StyleIdentifier.Normal, css_declarations)
            style.run_pr.remove(fontattr.CharacterCategoryHint)
            # MS Word changes the style properties only if it has any declarations.
            if css_declarations.count > 0:
                style_para_pr = style.para_pr
                if css_declarations["margin-left"] is None:
                    if not style_para_pr.contains(paraattr.SpaceBefore):
                        style_para_pr.space_before = 100
                    if not style_para_pr.contains(paraattr.SpaceBeforeAuto):
                        style_para_pr.space_before_auto = True
                if css_declarations["margin-right"] is None:
                    if not style_para_pr.contains(paraattr.SpaceAfter):
                        style_para_pr.space_after = 100
                    if not style_para_pr.contains(paraattr.SpaceAfterAuto):
                        style_para_pr.space_after_auto = True
        else:
            if style_type == StyleType.Paragraph:
                created_styles_dictionary: StringToStringDictionary = self._StyleFormatterWordRules__paragraph_styles_created_by_name
            elif style_type == StyleType.Character:
                created_styles_dictionary = self._StyleFormatterWordRules__character_styles_created_by_name
            else:
                return None

            # MS Word converts CSS class names to lower case.
            preferred_name = preferred_name.lower()

            # Try to reuse the style we've created earlier for the same preferred name.
            used_name = created_styles_dictionary[preferred_name]
            if used_name is None:
                # No style to reuse. We'll create a new one after we choose an unique name for it.
                used_name = preferred_name
                existing_style = self._document.styles.get_by_name(used_name, False)
                i = 1
                while existing_style is not None and existing_style.type_ != style_type:
                    used_name = preferred_name + formatterpal.int_to_str(i)
                    i += 1
                    existing_style = self._document.styles.get_by_name(used_name, False)

            style = self._document.styles.get_by_name(used_name, False)
            if style is None:
                istd = self._document.styles.get_next_free_istd()
                style = Style.create(style_type, istd, StyleIdentifier.User, used_name)
                style.based_on_istd = (
                    styleindex.DefaultParagraphFont
                    if style_type == StyleType.Character
                    else styleindex.Normal
                )
                self._document.styles.add(style)
                self.apply_basic_formatting(style)
                created_styles_dictionary.add(preferred_name, used_name)

            self.apply_additional_formatting(style, css_declarations)

        return style