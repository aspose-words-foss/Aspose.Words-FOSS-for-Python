from __future__ import annotations
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules_partial_part_1 import StyleFormatterWordRules_partial_part_1
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules_partial_part_2 import StyleFormatterWordRules_partial_part_2
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatter import StyleFormatter
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.rw.html.css.documentstyleresolver.fontformatter import FontFormatter
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
else:
    StringToStringDictionary = _lazy_import(globals(), 'StringToStringDictionary', 'aspose.foundation.collections.auto.stringtostringdictionary', 'StringToStringDictionary')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class StyleFormatterWordRules(StyleFormatterWordRules_partial_part_1, StyleFormatterWordRules_partial_part_2, StyleFormatter):
    __mso_normal_class_name: str = "msonormal"
    __mso_chp_default_class_name: str = "msochpdefault"

    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker, paragraphFormatter: ParagraphFormatter, fontFormatter: FontFormatter) -> None:
        StyleFormatter.__init__(self, document, cssStyleTracker, paragraphFormatter, fontFormatter)
        # Empty constructor.
        self.__para_pr_from_paragraph_selector = ParaPr()
        self.__run_pr_from_paragraph_selector = RunPr()
        self.__run_pr_from_span_selector = RunPr()
        self.__paragraph_styles_created_by_name = StringToStringDictionary()
        self.__character_styles_created_by_name = StringToStringDictionary()

    def apply_additional_formatting(self, style: Style, declarations: CssDeclarationCollection) -> None:
        if ((style.type_ != StyleType.Paragraph) and (style.type_ != StyleType.Character)) or (declarations.count == 0):
            return

        if style.type_ == StyleType.Paragraph:
            para_pr = ParaPr()
            self._paragraph_formatter.format(ParagraphFormat(para_pr, self._document.styles), declarations)
            StyleFormatterWordRules.apply_formatting_to_style(style, para_pr, None)

        run_pr = RunPr()
        self._font_formatter.format(Font.make_font(run_pr, self._document), style.type_, declarations)
        if style.type_ == StyleType.Character:
            # MS Word applies all formatting to character styles, even if it duplicates inherited formatting. The reason
            # is that inherited formatting for a character style also depends on the paragraph style at the place where
            # text is located. Consequently, inherited formatting for a character style is not final at the moment
            # the style is formatted.
            run_pr.copy_to(style.run_pr)
        else:
            StyleFormatterWordRules.apply_formatting_to_style(style, None, run_pr)

    @staticmethod
    def apply_formatting_to_style(style: Style, newParaPr: ParaPr, newRunPr: RunPr) -> None:
        # Paragraph formatting.
        if newParaPr is not None:
            i = 0
            while i < newParaPr.count:
                key = newParaPr.get_key(i)
                desired_value = newParaPr.get_by_index(i)
                inherited_value = style.fetch_inherited_para_attr(key)
                if desired_value == inherited_value:
                    # Don't add direct formatting. Reuse the inherited value.
                    style.para_pr.remove(key)
                else:
                    # Override the inherited value by direct formatting.
                    style.para_pr.set_attr(key, desired_value)
                i += 1

        # Character formatting.
        if newRunPr is not None:
            i = 0
            while i < newRunPr.count:
                key = newRunPr.get_key(i)
                desired_value = newRunPr.get_by_index(i)
                inherited_value = style.get_inherited_font_attr(key, True)
                if desired_value == inherited_value:
                    # Don't add direct formatting. Reuse the inherited value.
                    style.run_pr.remove(key)
                else:
                    # Override the inherited value by direct formatting.
                    style.run_pr.set_attr(key, desired_value)
                i += 1