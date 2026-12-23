from __future__ import annotations
import struct

from aspose.words_foss.model.sections.orientation import Orientation
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.document import wordutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.sections.chapterpageseparator import ChapterPageSeparator
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.sections.linenumberrestartmode import LineNumberRestartMode
    from aspose.words_foss.model.document.localedefaults import LocaleDefaults
    from aspose.words_foss.model.sections.margins import Margins
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.sections.pageborderappliesto import PageBorderAppliesTo
    from aspose.words_foss.model.sections.pageborderdistancefrom import PageBorderDistanceFrom
    from aspose.words_foss.model.sections.pageside import PageSide
    from aspose.words_foss.model.sections.papersize import PaperSize
    from aspose.words_foss.model.text.textorientation import TextOrientation
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ChapterPageSeparator = _lazy_import(globals(), 'ChapterPageSeparator', 'aspose.words_foss.model.sections.chapterpageseparator', 'ChapterPageSeparator')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    LineNumberRestartMode = _lazy_import(globals(), 'LineNumberRestartMode', 'aspose.words_foss.model.sections.linenumberrestartmode', 'LineNumberRestartMode')
    LocaleDefaults = _lazy_import(globals(), 'LocaleDefaults', 'aspose.words_foss.model.document.localedefaults', 'LocaleDefaults')
    Margins = _lazy_import(globals(), 'Margins', 'aspose.words_foss.model.sections.margins', 'Margins')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    PageBorderAppliesTo = _lazy_import(globals(), 'PageBorderAppliesTo', 'aspose.words_foss.model.sections.pageborderappliesto', 'PageBorderAppliesTo')
    PageBorderDistanceFrom = _lazy_import(globals(), 'PageBorderDistanceFrom', 'aspose.words_foss.model.sections.pageborderdistancefrom', 'PageBorderDistanceFrom')
    PageSide = _lazy_import(globals(), 'PageSide', 'aspose.words_foss.model.sections.pageside', 'PageSide')
    PaperSize = _lazy_import(globals(), 'PaperSize', 'aspose.words_foss.model.sections.papersize', 'PaperSize')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')



def _to_float32(value: float) -> float:
    return struct.unpack("<f", struct.pack("<f", value))[0]

class PageSetup_partial_part_1:
    @property
    def border_always_in_front(self) -> bool:
        return bool(self.fetch_attr(sectattr.BorderAlwaysInFront))

    @border_always_in_front.setter
    def border_always_in_front(self, value: bool) -> None:
        self.set_attr(sectattr.BorderAlwaysInFront, value)

    @property
    def border_applies_to(self) -> PageBorderAppliesTo:
        return PageBorderAppliesTo(self.fetch_attr(sectattr.BorderAppliesTo))

    @border_applies_to.setter
    def border_applies_to(self, value: PageBorderAppliesTo) -> None:
        self.set_attr(sectattr.BorderAppliesTo, value)

    @property
    def border_distance_from(self) -> PageBorderDistanceFrom:
        return PageBorderDistanceFrom(self.fetch_attr(sectattr.BorderDistanceFrom))

    @border_distance_from.setter
    def border_distance_from(self, value: PageBorderDistanceFrom) -> None:
        self.set_attr(sectattr.BorderDistanceFrom, value)

    @property
    def border_surrounds_footer(self) -> bool:
        return not self._PageSetup__doc_pr.BordersDoNotSurroundFooter

    @border_surrounds_footer.setter
    def border_surrounds_footer(self, value: bool) -> None:
        self._PageSetup__doc_pr.BordersDoNotSurroundFooter = not value

    @property
    def border_surrounds_header(self) -> bool:
        return not self._PageSetup__doc_pr.BordersDoNotSurroundHeader

    @border_surrounds_header.setter
    def border_surrounds_header(self, value: bool) -> None:
        self._PageSetup__doc_pr.BordersDoNotSurroundHeader = not value

    @property
    def bottom_margin(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.BottomMargin)))

    @bottom_margin.setter
    def bottom_margin(self, value: float) -> None:
        self.set_attr(sectattr.BottomMargin, convertutilcore.point_to_twip(value))

    @property
    def chapter_page_separator(self) -> ChapterPageSeparator:
        # pgNumType/@chap-sep in WordML.
        return ChapterPageSeparator(self.fetch_attr(sectattr.ChapterPageSeparator))

    @chapter_page_separator.setter
    def chapter_page_separator(self, value: ChapterPageSeparator) -> None:
        self.set_attr(sectattr.ChapterPageSeparator, value)

    @property
    def content_bottom(self) -> float:
        return _to_float32(self.content_top + self.content_height)

    @property
    def content_height(self) -> float:
        calculator = self.create_page_margin_calculator()
        top_margin_twips = calculator.get_margin_with_gutter(PageSide.Top, True)
        bottom_margin_twips = calculator.get_margin_with_gutter(PageSide.Bottom, True)
        return _to_float32(
            self.page_height - convertutilcore.twip_to_point(top_margin_twips + bottom_margin_twips)
        )

    @property
    def content_height_in_text_direction(self) -> float:
        return self.content_height if self.is_horizontal_text_line else self.content_width

    @property
    def content_left(self) -> float:
        calculator = self.create_page_margin_calculator()
        return _to_float32(convertutilcore.twip_to_point(calculator.get_margin_with_gutter(PageSide.Left, True)))

    @property
    def content_right(self) -> float:
        return _to_float32(self.content_left + self.content_width)

    @property
    def content_top(self) -> float:
        calculator = self.create_page_margin_calculator()
        return _to_float32(convertutilcore.twip_to_point(calculator.get_margin_with_gutter(PageSide.Top, True)))

    @property
    def content_width(self) -> float:
        calculator = self.create_page_margin_calculator()
        left_margin_twips = calculator.get_margin_with_gutter(PageSide.Left, True)
        right_margin_twips = calculator.get_margin_with_gutter(PageSide.Right, True)
        return _to_float32(
            self.page_width - convertutilcore.twip_to_point(left_margin_twips + right_margin_twips)
        )

    @property
    def content_width_in_text_direction(self) -> float:
        return self.content_width if self.is_horizontal_text_line else self.content_height

    def create_page_margin_calculator(self) -> "PageMarginCalculator":
        from aspose.words_foss.model.sections.pagemargincalculator import PageMarginCalculator

        return PageMarginCalculator(
            self._PageSetup__parent,
            self._PageSetup__doc_pr,
            Orientation(
                self._PageSetup__first_section_attr_source.fetch_section_attr(sectattr.Orientation)
            ),
        )

    @property
    def first_page_tray(self) -> int:
        return int(self.fetch_attr(sectattr.FirstPageTray))

    @first_page_tray.setter
    def first_page_tray(self, value: int) -> None:
        self.set_attr(sectattr.FirstPageTray, value)

    @property
    def footer_distance(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.FooterDistance)))

    @footer_distance.setter
    def footer_distance(self, value: float) -> None:
        self.set_attr(sectattr.FooterDistance, convertutilcore.point_to_twip(value))

    @staticmethod
    def get_margin_values(margins: Margins) -> LocaleDefaults.Margins:
        from aspose.words_foss.model.sections.pagesetup import PageSetup
        from aspose.words_foss.model.sections.sectpr import SectPr

        if margins == Margins.Normal:
            return LocaleDefaults.get_page_margins(SectPr.get_current_lcid())

        return PageSetup._PageSetup__page_margins_presets[margins]

    @property
    def gutter(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.Gutter)))

    @gutter.setter
    def gutter(self, value: float) -> None:
        self.set_attr(sectattr.Gutter, convertutilcore.point_to_twip(value))

    @property
    def header_distance(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.HeaderDistance)))

    @header_distance.setter
    def header_distance(self, value: float) -> None:
        self.set_attr(sectattr.HeaderDistance, convertutilcore.point_to_twip(value))

    @property
    def heading_level_for_chapter(self) -> int:
        # pgNumType/@chap-style in WordML.
        return int(self.fetch_attr(sectattr.HeadingLevelForChapter))

    @heading_level_for_chapter.setter
    def heading_level_for_chapter(self, value: int) -> None:
        self.set_attr(sectattr.HeadingLevelForChapter, value)

    @property
    def is_horizontal_text_line(self) -> bool:
        return (
            self.text_orientation == TextOrientation.Horizontal
            or self.text_orientation == TextOrientation.HorizontalRotatedFarEast
        )

    @property
    def is_landscape(self) -> bool:
        return self.orientation == Orientation.Landscape

    @property
    def is_left_gutter(self) -> bool:
        return bool(self._PageSetup__doc_pr.is_gutter_side and not self.rtl_gutter)

    @property
    def is_right_gutter(self) -> bool:
        return bool(self._PageSetup__doc_pr.is_gutter_side and self.rtl_gutter)

    @property
    def left_margin(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.LeftMargin)))

    @left_margin.setter
    def left_margin(self, value: float) -> None:
        self.set_attr(sectattr.LeftMargin, convertutilcore.point_to_twip(value))

    @property
    def line_number_count_by(self) -> int:
        return int(self.fetch_attr(sectattr.LineNumberCountBy))

    @line_number_count_by.setter
    def line_number_count_by(self, value: int) -> None:
        self.set_attr(sectattr.LineNumberCountBy, value)

    @property
    def line_number_distance_from_text(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.LineNumberDistanceFromText)))

    @line_number_distance_from_text.setter
    def line_number_distance_from_text(self, value: float) -> None:
        self.set_attr(sectattr.LineNumberDistanceFromText, convertutilcore.point_to_twip(value))

    @property
    def line_number_restart_mode(self) -> LineNumberRestartMode:
        return LineNumberRestartMode(self.fetch_attr(sectattr.LineNumberRestartMode))

    @line_number_restart_mode.setter
    def line_number_restart_mode(self, value: LineNumberRestartMode) -> None:
        self.set_attr(sectattr.LineNumberRestartMode, value)

    @property
    def line_starting_number(self) -> int:
        # lnNumType/@start in WordML, note it must be stored (value - 1).
        return int(self.fetch_attr(sectattr.LineStartingNumber))

    @line_starting_number.setter
    def line_starting_number(self, value: int) -> None:
        self.set_attr(sectattr.LineStartingNumber, value)

    @property
    def margins(self) -> Margins:
        margin_types = [
            Margins.Normal,
            Margins.Narrow,
            Margins.Moderate,
            Margins.Wide,
            Margins.Mirrored,
        ]

        for margins in margin_types:
            margin_values = self.get_margin_values(margins)
            if (
                margin_values.left == int(self.fetch_attr(sectattr.LeftMargin))
                and margin_values.right == int(self.fetch_attr(sectattr.RightMargin))
                and margin_values.top == int(self.fetch_attr(sectattr.TopMargin))
                and margin_values.bottom == int(self.fetch_attr(sectattr.BottomMargin))
                and (
                    margins != Margins.Mirrored
                    or self._PageSetup__doc_pr.MultiplePages == MultiplePagesType.MirrorMargins
                )
            ):
                return margins

        return Margins.Custom

    @margins.setter
    def margins(self, value: Margins) -> None:
        margin_values = self.get_margin_values(value)
        self.set_attr(sectattr.LeftMargin, margin_values.left)
        self.set_attr(sectattr.RightMargin, margin_values.right)
        self.set_attr(sectattr.TopMargin, margin_values.top)
        self.set_attr(sectattr.BottomMargin, margin_values.bottom)

        if value == Margins.Mirrored:
            self._PageSetup__doc_pr.MultiplePages = MultiplePagesType.MirrorMargins

    @property
    def multiple_pages(self) -> MultiplePagesType:
        return self._PageSetup__doc_pr.MultiplePages

    @multiple_pages.setter
    def multiple_pages(self, value: MultiplePagesType) -> None:
        self._PageSetup__doc_pr.MultiplePages = value

    @property
    def orientation(self) -> Orientation:
        return Orientation(self.fetch_attr(sectattr.Orientation))

    @orientation.setter
    def orientation(self, value: Orientation) -> None:
        if self.orientation != value:
            self.set_attr(sectattr.Orientation, value)
            temp = self.page_width
            self.page_width = self.page_height
            self.page_height = temp

            # AM. Should we flip margins as well?

    @property
    def other_pages_tray(self) -> int:
        return int(self.fetch_attr(sectattr.OtherPagesTray))

    @other_pages_tray.setter
    def other_pages_tray(self, value: int) -> None:
        self.set_attr(sectattr.OtherPagesTray, value)

    @property
    def page_height(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.PageHeight)))

    @page_height.setter
    def page_height(self, value: float) -> None:
        self.set_attr(sectattr.PageHeight, convertutilcore.point_to_twip(value))

    @property
    def page_number_style(self) -> NumberStyle:
        # pgNumType/@fmt in WordML
        return NumberStyle(self.fetch_attr(sectattr.PageNumberStyle))

    @page_number_style.setter
    def page_number_style(self, value: NumberStyle) -> None:
        self.set_attr(sectattr.PageNumberStyle, value)

    @property
    def page_size(self) -> SizeF:
        return SizeF(float(self.page_width), float(self.page_height))

    @property
    def page_starting_number(self) -> int:
        return int(self.fetch_attr(sectattr.PageStartingNumber))

    @page_starting_number.setter
    def page_starting_number(self, value: int) -> None:
        self.set_attr(sectattr.PageStartingNumber, value)

    @property
    def page_width(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.PageWidth)))

    @page_width.setter
    def page_width(self, value: float) -> None:
        self.set_attr(sectattr.PageWidth, convertutilcore.point_to_twip(value))

    @property
    def paper_code(self) -> int:
        return int(self.fetch_attr(sectattr.PaperCode))

    @paper_code.setter
    def paper_code(self, value: int) -> None:
        self.set_attr(sectattr.PaperCode, value)

    @property
    def paper_size(self) -> PaperSize:
        return wordutil.size_to_paper_size(
            int(self.fetch_attr(sectattr.PageWidth)),
            int(self.fetch_attr(sectattr.PageHeight)),
            self.is_landscape,
        )

    @paper_size.setter
    def paper_size(self, value: PaperSize) -> None:
        # WORDSNET-1474 DV Setting PaperSize to Custom should not change the existing page width and height.
        if value == PaperSize.Custom:
            return

        size = wordutil.paper_size_to_size(value)
        if self.is_landscape:
            # Flip width and height when in landscape mode.
            self.set_attr(sectattr.PageWidth, size.height)
            self.set_attr(sectattr.PageHeight, size.width)
        else:
            self.set_attr(sectattr.PageWidth, size.width)
            self.set_attr(sectattr.PageHeight, size.height)

    @property
    def restart_page_numbering(self) -> bool:
        return bool(self.fetch_attr(sectattr.RestartPageNumbering))

    @restart_page_numbering.setter
    def restart_page_numbering(self, value: bool) -> None:
        self.set_attr(sectattr.RestartPageNumbering, value)

    @property
    def right_margin(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.RightMargin)))

    @right_margin.setter
    def right_margin(self, value: float) -> None:
        self.set_attr(sectattr.RightMargin, convertutilcore.point_to_twip(value))

    @property
    def rtl_gutter(self) -> bool:
        return bool(self.fetch_attr(sectattr.RtlGutter))

    @rtl_gutter.setter
    def rtl_gutter(self, value: bool) -> None:
        self.set_attr(sectattr.RtlGutter, value)

    @property
    def top_margin(self) -> float:
        return convertutilcore.twip_to_point(int(self.fetch_attr(sectattr.TopMargin)))

    @top_margin.setter
    def top_margin(self, value: float) -> None:
        self.set_attr(sectattr.TopMargin, convertutilcore.point_to_twip(value))