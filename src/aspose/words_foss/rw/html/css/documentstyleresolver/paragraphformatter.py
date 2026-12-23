from __future__ import annotations

import sys
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import cssborderstyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor import CssBackgroundColor
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import cssframestyleconverter
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import csstextalignstyleconverter
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    cssborderstyleconverter = _lazy_import(globals(), 'cssborderstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'cssborderstyleconverter')
    CssBackgroundColor = _lazy_import(globals(), 'CssBackgroundColor', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssbackgroundcolor', 'CssBackgroundColor')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    cssframestyleconverter = _lazy_import(globals(), 'cssframestyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'cssframestyleconverter')
    CssStyleTracker = _lazy_import(globals(), 'CssStyleTracker', 'aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker', 'CssStyleTracker')
    csstextalignstyleconverter = _lazy_import(globals(), 'csstextalignstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'csstextalignstyleconverter')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class ParagraphFormatter(ABC):
    @staticmethod
    def apply_background_color(paragraphFormat: ParagraphFormat, backgroundColor: CssBackgroundColor) -> None:
        # Note that ParagraphFormat.Shading will create a Shading object and we want to avoid this
        # unless the background color is defined.
        if backgroundColor.is_defined:
            backgroundColor.to_shading(paragraphFormat.shading)

    @staticmethod
    def apply_declarations(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        ParagraphFormatter.apply_paddings(paragraphFormat, declarations)
        ParagraphFormatter.apply_page_break_inside(paragraphFormat, declarations)
        ParagraphFormatter.apply_page_break_before(paragraphFormat, declarations)
        ParagraphFormatter.apply_page_break_after(paragraphFormat, declarations)
        ParagraphFormatter.apply_orphans(paragraphFormat, declarations)
        ParagraphFormatter.apply_widows(paragraphFormat, declarations)
        ParagraphFormatter.apply_writing_mode(paragraphFormat, declarations)
        ParagraphFormatter.apply_text_indent(paragraphFormat, declarations)
        ParagraphFormatter.apply_vertical_align(paragraphFormat, declarations)
        # WORDSNET-22192 Preserve frame properties during roundtrip.
        ParagraphFormatter.apply_frame_properties(paragraphFormat, declarations)

    @staticmethod
    def apply_frame_properties(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssframestyleconverter.to_paragraph_format(declarations, paragraphFormat)

    @staticmethod
    def apply_orphans(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "orphans")
        if cssValue is None:
            return

        if cssValue.value_type == CssValueType.Number:
            paragraphFormat.widow_control = cssValue.double_value > 0

    @staticmethod
    def apply_padding(propertyName: str, borderType: BorderType, paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, propertyName)
        if cssValue is None:
            return

        length = cssutil.length_to_point(cssValue)
        if not mathutil.are_equal(length, -sys.float_info.max):
            border = paragraphFormat.borders[borderType]
            border.set_distance_from_text_safe(length)

    @staticmethod
    def apply_paddings(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        ParagraphFormatter.apply_padding("padding-top", BorderType.Top, paragraphFormat, declarations)
        ParagraphFormatter.apply_padding("padding-right", BorderType.Right, paragraphFormat, declarations)
        ParagraphFormatter.apply_padding("padding-bottom", BorderType.Bottom, paragraphFormat, declarations)
        ParagraphFormatter.apply_padding("padding-left", BorderType.Left, paragraphFormat, declarations)

    @staticmethod
    def apply_page_break_after(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "page-break-after")
        if cssValue is None:
            return

        paragraphFormat.keep_with_next = cssValue.equals(CssValue.avoid())

    @staticmethod
    def apply_page_break_before(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "page-break-before")
        if cssValue is None:
            return

        paragraphFormat.page_break_before = cssValue.equals(CssValue.always())

    @staticmethod
    def apply_page_break_inside(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "page-break-inside")
        if cssValue is None:
            return

        paragraphFormat.keep_together = cssValue.equals(CssValue.avoid())

    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker, /) -> None: ...
    @overload
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection, /) -> None: ...
    @abstractmethod
    def apply_special_formatting(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker | CssDeclarationCollection, /) -> None:
        raise NotImplementedError

    @staticmethod
    def apply_text_indent(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        if paragraphFormat.is_list_item:
            return

        textIndent = declarations.get_length("text-indent")

        # WORDSNET-24212 Add support for percentage "text-indent" values.
        if mathutil.is_min_value(textIndent):
            percentage = declarations.get_percentage("text-indent")
            if not mathutil.is_min_value(percentage):
                # Mimic MS Word's behavior and use a fixed base value to compute percentage.
                textIndent = percentage * cssutil.DefaultBlockWidth / 100

        if not mathutil.is_min_value(textIndent):
            # Mimic MS Word's behavior for out-of-range values. Convert the result in twips to Int16 (short), possibly
            # causing an overflow.
            twips = convertutilcore.point_to_twip(textIndent)
            twips = ((twips + 0x8000) & 0xFFFF) - 0x8000
            textIndent = convertutilcore.twip_to_point(twips)

            paragraphFormat.first_line_indent = textIndent

    @staticmethod
    def apply_vertical_align(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "vertical-align")
        if cssValue is None:
            return

        if cssValue.value_type == CssValueType.Identifier:
            paragraphFormat.baseline_alignment = cssutil.css_to_baseline_alignment(cssValue.value)

    @staticmethod
    def apply_widows(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "widows")
        if cssValue is None:
            return

        if cssValue.value_type == CssValueType.Number:
            paragraphFormat.widow_control = cssValue.double_value > 0

    @staticmethod
    def apply_writing_mode(paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection) -> None:
        cssValue = ParagraphFormatter.get_single_value(declarations, "writing-mode")
        if cssValue is None:
            return

        if cssValue.value_type == CssValueType.Identifier:
            paragraphFormat.frame_text_orientation = cssutil.css_to_text_orientation(cssValue.value)

    @overload
    def format(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker, /) -> None: ...
    @overload
    def format(self, paragraphFormat: ParagraphFormat, declarations: CssDeclarationCollection, /) -> None: ...
    def format(self, paragraphFormat: ParagraphFormat, cssStyleTracker: CssStyleTracker | CssDeclarationCollection, /) -> None:
        if isinstance(cssStyleTracker, CssStyleTracker):
            # Text direction of the paragraph affect mapping of alignment and indentation, so it is important to determine
            # the direction before alignment and indentation are applied.
            if cssStyleTracker.current_element_info.BlockLevelDirection != CssDirection.Unspecified:
                paragraphFormat.bidi = cssStyleTracker.current_element_info.BlockLevelDirection == CssDirection.Rtl

            declarations = cssStyleTracker.element_declarations
            cssborderstyleconverter.to_paragraph_format(declarations, paragraphFormat)
            csstextalignstyleconverter.to_paragraph_format(declarations, paragraphFormat.bidi, paragraphFormat)
            ParagraphFormatter.apply_declarations(paragraphFormat, declarations)
            ParagraphFormatter.apply_background_color(
                paragraphFormat,
                CssBackgroundColor(cssStyleTracker.background.get_paragraph_background_color()),
            )

            self.apply_special_formatting(paragraphFormat, cssStyleTracker)
        else:
            declarations = cssStyleTracker
            # Here we do no know the context in which the style will be used. We do not know parent and root elements.
            # Also, we do not know what will be the direction of elements to which the style will be applied,
            # so we load style formatting for the default direction (LTR).
            cssborderstyleconverter.to_paragraph_format(declarations, paragraphFormat)
            csstextalignstyleconverter.to_paragraph_format(declarations, False, paragraphFormat)
            ParagraphFormatter.apply_declarations(paragraphFormat, declarations)
            ParagraphFormatter.apply_background_color(paragraphFormat, CssBackgroundColor(declarations))

            self.apply_special_formatting(paragraphFormat, declarations)

    @staticmethod
    def get_single_value(declarations: CssDeclarationCollection, propertyName: str) -> CssValue:
        declaration = declarations[propertyName]
        if declaration is None:
            return None

        return declaration.value.first_value