from __future__ import annotations
import math
from typing import overload

from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.rw.html.css.documentstyleresolver.paragraphformatter import ParagraphFormatter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csslineheightstyleconverter
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.cssmargins import CssMargins
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    csslineheightstyleconverter = _lazy_import(globals(), 'csslineheightstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csslineheightstyleconverter')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssMargins = _lazy_import(globals(), 'CssMargins', 'aspose.words_foss.rw.html.cssmargins', 'CssMargins')
    CssStyleTracker = _lazy_import(globals(), 'CssStyleTracker', 'aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker', 'CssStyleTracker')


class ParagraphFormatterHtmlRules(ParagraphFormatter):
    def __init__(self, useHtmlBlocks: bool) -> None:
        super().__init__()
        self.__use_html_blocks: bool = useHtmlBlocks

    @staticmethod
    def apply_margins(physicalMargins: CssMargins, paragraphFormat: ParagraphFormat, blockFlowDirection: CssBlockFlowDirection) -> None:
        logical_margins = physicalMargins.to_logical_margins(blockFlowDirection, paragraphFormat.bidi)

        # Apply paragraph indents if they are specified in HTML or CSS. Note that left indent of list items is applied
        # by the list reader and we don't want to override its value.
        if not paragraphFormat.is_list_item:
            if logical_margins.use_left or (not mathutil.is_zero(logical_margins.left)):
                paragraphFormat.left_indent = logical_margins.left
        if logical_margins.use_right or not mathutil.is_zero(logical_margins.right):
            paragraphFormat.right_indent = logical_margins.right

        # Top spacing.
        if logical_margins.use_top or not mathutil.is_zero(logical_margins.top):
            # WORDSNET-20282 Validate and set the top margin in the range.
            paragraphFormat.space_before = mathutil.fit_to_range(logical_margins.top, 0.0, convertutilcore.MaxSizePoint)

        # Bottom spacing.
        if logical_margins.use_bottom or not mathutil.is_zero(logical_margins.bottom):
            # WORDSNET-20282 Validate and set the bottom margin in the range.
            paragraphFormat.space_after = mathutil.fit_to_range(logical_margins.bottom, 0.0, convertutilcore.MaxSizePoint)

    @staticmethod
    def apply_outline_level(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection, elementName: str) -> None:
        # WORDSNET-23183 Apply OutlineLevel to paragraphs created from HTML heading elements ('h1'..'h6') in order
        # to preserve the semantics of those elements and make their text appear on the navigation pane in MS Word.
        # This is needed for elements that have custom paragraph styles applied via CSS classes, because those custom
        # styles are created with the default outline level.
        if len(elementName) == 2 and elementName[0] == 'h':
            heading_level = elementName[1]
            if '1' <= heading_level <= '6':
                paragraphFormat.outline_level = OutlineLevel(ord(heading_level) - ord('1'))

        outline_level_value = declarations.get_number(htmlconstants.OutlineLevel)
        if mathutil.is_min_value(outline_level_value) or (outline_level_value < 1) or (outline_level_value > 9):
            return
        # (int) cast of a double: truncation toward zero, NaN gives 0.
        level_index = 0 if math.isnan(outline_level_value) else int(outline_level_value)
        paragraphFormat.outline_level = OutlineLevel(level_index - 1)

    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker, /) -> None: ...
    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection, /) -> None: ...
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker | CssDeclarationCollection, /) -> None:
        if isinstance(cssStyleTracker, CssStyleTracker):
            csslineheightstyleconverter.to_paragraph_format(cssStyleTracker.element_declarations, paragraphFormat, False)

            # WORDSNET-16334 If we use HtmlBlock nodes to store borders and margins of block-level HTML elements,
            # we don't need the box model and we apply only the current element margins directly to the current paragraph.
            if self.__use_html_blocks:
                left = self.get_margin(cssStyleTracker.element_declarations, "margin-left")
                right = self.get_margin(cssStyleTracker.element_declarations, "margin-right")
                top = self.get_margin(cssStyleTracker.element_declarations, "margin-top")
                bottom = self.get_margin(cssStyleTracker.element_declarations, "margin-bottom")
                physical_margins = CssMargins()

                if not mathutil.is_zero(left):
                    physical_margins.left = left

                if not mathutil.is_zero(right):
                    physical_margins.right = right

                if not mathutil.is_zero(top):
                    physical_margins.top = top

                if not mathutil.is_zero(bottom):
                    physical_margins.bottom = bottom
            else:
                physical_margins = cssStyleTracker.box_model.margins

            ParagraphFormatterHtmlRules.apply_margins(physical_margins, paragraphFormat, cssStyleTracker.get_block_flow_direction())

            ParagraphFormatterHtmlRules.apply_outline_level(
                paragraphFormat,
                cssStyleTracker.element_declarations,
                cssStyleTracker.current_element.element_name)
        else:
            declarations = cssStyleTracker
            csslineheightstyleconverter.to_paragraph_format(declarations, paragraphFormat, False)
            ParagraphFormatterHtmlRules.apply_outline_level(paragraphFormat, declarations, "")

    @staticmethod
    def get_margin(declarations: CssDeclarationCollection, propertyName: str) -> float:
        margin = declarations.get_length(propertyName)
        return 0.0 if mathutil.is_min_value(margin) else margin