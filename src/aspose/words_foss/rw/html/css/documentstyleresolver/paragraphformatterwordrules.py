from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csslineheightstyleconverter
    from aspose.words_foss.rw.html.cssmargins import CssMargins
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssBlockFlowDirection = _lazy_import(globals(), 'CssBlockFlowDirection', 'aspose.words_foss.rw.html.cssblockflowdirection', 'CssBlockFlowDirection')
    csslineheightstyleconverter = _lazy_import(globals(), 'csslineheightstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csslineheightstyleconverter')
    CssMargins = _lazy_import(globals(), 'CssMargins', 'aspose.words_foss.rw.html.cssmargins', 'CssMargins')
    CssStyleTracker = _lazy_import(globals(), 'CssStyleTracker', 'aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker', 'CssStyleTracker')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')


class ParagraphFormatterWordRules(ParagraphFormatter):

    @staticmethod
    def apply_margin_bottom(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        length = declarations.get_length("margin-bottom")
        if not mathutil.is_min_value(length):
            ParagraphFormatterWordRules.validate_and_set_space_after(paragraphFormat, length)

    @staticmethod
    def apply_margin_left(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        length = declarations.get_length("margin-left")
        if not mathutil.is_min_value(length):
            paragraphFormat.left_indent = length

    @staticmethod
    def apply_margin_right(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        length = declarations.get_length("margin-right")
        if not mathutil.is_min_value(length):
            paragraphFormat.right_indent = length

    @staticmethod
    def apply_margin_top(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        length = declarations.get_length("margin-top")
        if not mathutil.is_min_value(length):
            ParagraphFormatterWordRules.validate_and_set_space_before(paragraphFormat, length)

    @staticmethod
    def apply_margins(paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker) -> None:
        left = cssStyleTracker.element_declarations.get_length("margin-left")
        right = cssStyleTracker.element_declarations.get_length("margin-right")
        top = cssStyleTracker.element_declarations.get_length("margin-top")
        bottom = cssStyleTracker.element_declarations.get_length("margin-bottom")

        physical_margins = CssMargins()
        if not mathutil.is_min_value(left):
            physical_margins.left = left
        if not mathutil.is_min_value(right):
            physical_margins.right = right
        if not mathutil.is_min_value(top):
            physical_margins.top = top
        if not mathutil.is_min_value(bottom):
            physical_margins.bottom = bottom

        logical_margins = physical_margins.to_logical_margins(
            CssBlockFlowDirection.HorizontalTb,
            paragraphFormat.bidi)

        if logical_margins.use_left:
            # If the paragraph is a list item then MS Word sets the left indent
            # as the sum of the list item left indent and the paragraph left margin.
            if paragraphFormat.is_list_item:
                paragraphFormat.left_indent += logical_margins.left
            else:
                paragraphFormat.left_indent = logical_margins.left
        if logical_margins.use_right:
            paragraphFormat.right_indent = logical_margins.right
        if logical_margins.use_top:
            ParagraphFormatterWordRules.validate_and_set_space_before(
                paragraphFormat, max(logical_margins.top, 0.0))
        if logical_margins.use_bottom:
            ParagraphFormatterWordRules.validate_and_set_space_after(
                paragraphFormat, max(logical_margins.bottom, 0.0))

    @staticmethod
    def apply_mso_html_formatting(paragraphFormat: ParagraphFormat, elementDeclarations: CssDeclarationCollection) -> None:
        if elementDeclarations.contains_identifier("mso-add-space", "auto"):
            paragraphFormat.no_space_between_paragraphs_of_same_style = True

    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker, /) -> None: ...
    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection, /) -> None: ...
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker | CssDeclarationCollection, /) -> None:
        if isinstance(cssStyleTracker, CssStyleTracker):
            # MS Word applies the following default styles to paragraphs imported from <li> elements.
            current_element = cssStyleTracker.current_element
            if current_element.element_name == "li":
                paragraphFormat.space_before = 5.0
                paragraphFormat.space_before_auto = True
                paragraphFormat.space_after = 5.0
                paragraphFormat.space_after_auto = True
                paragraphFormat.line_spacing_rule = LineSpacingRule.Multiple
                paragraphFormat.line_spacing = 12.0

            # WORDSNET-17035 When HTML is imported by MS Word, the "MsoNormal" class name has special meaning:
            # it is an alias for the "Normal" paragraph style. for MS Word. This means that the paragraph imported for
            # the <p class="msonormal"> element will be formatted using the "Normal" style instead of "Normal (Web)".
            # In constrast to "Normal" paragraphs imported from plain text (from anonymous text blocks), paragraphs
            # with the "msonormal" class still get default (auto) vertical margins (paragraph spacing) in MS Word.
            if current_element.element_name == "p":
                classes = current_element.get_classes()
                if len(classes) > 0 and classes[0].upper() == "MSONORMAL":
                    paragraphFormat.space_before = 5.0
                    paragraphFormat.space_before_auto = True
                    paragraphFormat.space_after = 5.0
                    paragraphFormat.space_after_auto = True

            # WORDSNET-23496 Now, we use HtmlBlock nodes to store borders and margins of block-level HTML elements,
            # we don't need the box model and we apply only the current element margins directly to the current paragraph.
            ParagraphFormatterWordRules.apply_margins(paragraphFormat, cssStyleTracker)

            csslineheightstyleconverter.to_paragraph_format(
                cssStyleTracker.element_declarations, paragraphFormat, True)
        else:
            declarations = cssStyleTracker
            csslineheightstyleconverter.to_paragraph_format(declarations, paragraphFormat, True)
            ParagraphFormatterWordRules.apply_margin_top(paragraphFormat, declarations)
            ParagraphFormatterWordRules.apply_margin_right(paragraphFormat, declarations)
            ParagraphFormatterWordRules.apply_margin_bottom(paragraphFormat, declarations)
            ParagraphFormatterWordRules.apply_margin_left(paragraphFormat, declarations)

            ParagraphFormatterWordRules.apply_mso_html_formatting(paragraphFormat, declarations)

    @staticmethod
    def validate_and_set_space_after(paragraphFormat: ParagraphFormat, value: float) -> None:
        # WORDSNET-20282 Validate the new space value and if it's too large, use auto-spacing instead.
        # This mimics the MS Word's behavior.
        if value <= convertutilcore.MaxSizePoint:
            paragraphFormat.space_after = value
            paragraphFormat.space_after_auto = False
        else:
            paragraphFormat.space_after_auto = True

    @staticmethod
    def validate_and_set_space_before(paragraphFormat: ParagraphFormat, value: float) -> None:
        # WORDSNET-20282 Validate the new space value and if it's too large, use auto-spacing instead.
        # This mimics the MS Word's behavior.
        if value <= convertutilcore.MaxSizePoint:
            paragraphFormat.space_before = value
            paragraphFormat.space_before_auto = False
        else:
            paragraphFormat.space_before_auto = True