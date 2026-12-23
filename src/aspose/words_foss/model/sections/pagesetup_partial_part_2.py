from __future__ import annotations
import math
from typing import TYPE_CHECKING

from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.styles import styleidentifier
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.sections.pageverticalalignment import PageVerticalAlignment
    from aspose.words_foss.model.sections.sectionlayoutmode import SectionLayoutMode
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    styleidentifier = _lazy_import(globals(), 'styleidentifier', 'aspose.words_foss.model.styles', 'styleidentifier')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    PageVerticalAlignment = _lazy_import(globals(), 'PageVerticalAlignment', 'aspose.words_foss.model.sections.pageverticalalignment', 'PageVerticalAlignment')
    SectionLayoutMode = _lazy_import(globals(), 'SectionLayoutMode', 'aspose.words_foss.model.sections.sectionlayoutmode', 'SectionLayoutMode')

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.textcolumncollection import TextColumnCollection


def _truncate_to_int32(value: float) -> int:
    # C# (int)Math.Truncate(double): truncates toward zero, saturates at the int range, NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


def _divide(numerator: float, denominator: float) -> float:
    # C# double division by zero gives an infinity or NaN; Python raises ZeroDivisionError.
    if denominator != 0.0:
        return numerator / denominator
    if numerator != numerator or numerator == 0.0:
        return math.nan
    return math.copysign(math.inf, numerator) * math.copysign(1.0, denominator)


class PageSetup_partial_part_2:
    @property
    def bidi(self) -> bool:
        return bool(self.fetch_attr(sectattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_attr(sectattr.Bidi, value)

    @property
    def char_space(self) -> int:
        return int(self.fetch_attr(sectattr.CharSpace))

    @char_space.setter
    def char_space(self, value: int) -> None:
        self.set_attr(sectattr.CharSpace, value)

    @property
    def characters_per_line(self) -> int:
        normal_style = self._PageSetup__styles[styleidentifier.StyleIdentifier.Normal]

        pitch = normal_style.font.size + self.char_space / 4096

        # MS Word calculates average column width with using space that is set in the 'cols' element, it does
        # not calculate sum of all column spaces: do the same.
        return _truncate_to_int32(_divide(self.text_columns.width, pitch))

    @characters_per_line.setter
    def characters_per_line(self, value: int) -> None:
        if self.characters_per_line != value:
            normal_style = self._PageSetup__styles[styleidentifier.StyleIdentifier.Normal]

            # Looks like MS Word uses the 0.9 factor without any depending on font face.
            max_value = _truncate_to_int32(
                _divide(self.text_columns.width, normal_style.font.size * 0.9)
            )

            argumentutil.check_range_inclusive(value, 1, max_value, "CharsPerLine")

            pitch = self.text_columns.width / value
            # We need to round to less integer to make the getter return the same value.
            self.char_space = _truncate_to_int32((pitch - normal_style.font.size) * 4096)

    @property
    def different_first_page_header_footer(self) -> bool:
        return bool(self.fetch_attr(sectattr.DifferentFirstPageHeaderFooter))

    @different_first_page_header_footer.setter
    def different_first_page_header_footer(self, value: bool) -> None:
        self.set_attr(sectattr.DifferentFirstPageHeaderFooter, value)

    @property
    def layout_mode(self) -> SectionLayoutMode:
        return SectionLayoutMode(self.fetch_attr(sectattr.GridType))

    @layout_mode.setter
    def layout_mode(self, value: SectionLayoutMode) -> None:
        self.set_attr(sectattr.GridType, int(value))

    @property
    def line_pitch(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.LinePitch)))

    @line_pitch.setter
    def line_pitch(self, value: float) -> None:
        self.set_attr(sectattr.LinePitch, convertutilcore.point_to_twip(value))

    @property
    def lines_per_page(self) -> int:
        return _truncate_to_int32(
            _divide(self.content_height_in_text_direction, self.line_pitch)
        )

    @lines_per_page.setter
    def lines_per_page(self, value: int) -> None:
        if self.lines_per_page != value:
            normal_style = self._PageSetup__styles[styleidentifier.StyleIdentifier.Normal]

            # Looks like MS Word uses the 1.36 factor without any depending on font face.
            max_value = _truncate_to_int32(
                _divide(self.content_height_in_text_direction, normal_style.font.size) / 1.36
            )
            argumentutil.check_range_inclusive(value, 1, max_value, "LinesPerPage")

            # We need to round to less integer to make the getter return the same value.
            self.set_attr(
                sectattr.LinePitch,
                _truncate_to_int32(
                    self.content_height_in_text_direction / value * convertutilcore.TwipsPerPoint
                ),
            )

    @property
    def odd_and_even_pages_header_footer(self) -> bool:
        return self._PageSetup__doc_pr.EvenAndOddHeaders

    @odd_and_even_pages_header_footer.setter
    def odd_and_even_pages_header_footer(self, value: bool) -> None:
        self._PageSetup__doc_pr.EvenAndOddHeaders = value

    @property
    def section_start(self) -> SectionStart:
        return SectionStart(self.fetch_attr(sectattr.SectionStart))

    @section_start.setter
    def section_start(self, value: SectionStart) -> None:
        self.set_attr(sectattr.SectionStart, value)

    @property
    def sheets_per_booklet(self) -> int:
        return self._PageSetup__doc_pr.BookFoldPrintingSheets

    @sheets_per_booklet.setter
    def sheets_per_booklet(self, value: int) -> None:
        self._PageSetup__doc_pr.BookFoldPrintingSheets = value

    @property
    def suppress_endnotes(self) -> bool:
        return bool(self.fetch_attr(sectattr.SuppressEndnotes))

    @suppress_endnotes.setter
    def suppress_endnotes(self, value: bool) -> None:
        self.set_attr(sectattr.SuppressEndnotes, value)

    @property
    def text_columns(self) -> "TextColumnCollection":
        if self._PageSetup__text_columns_cache is None:
            from aspose.words_foss.model.sections import textcolumncollection

            self._PageSetup__text_columns_cache = textcolumncollection.TextColumnCollection(self)
        return self._PageSetup__text_columns_cache

    @property
    def vertical_alignment(self) -> PageVerticalAlignment:
        return PageVerticalAlignment(self.fetch_attr(sectattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: PageVerticalAlignment) -> None:
        self.set_attr(sectattr.VerticalAlignment, value)