from __future__ import annotations

import threading

from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
from aspose.words_foss.model.document.localedefaults import LocaleDefaults
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.sections.sectpr_partial_part_1 import SectPr_partial_part_1
from aspose.words_foss.model.sections.sectpr_partial_part_2 import SectPr_partial_part_2
from aspose.words_foss.model.sections.textflow import TextFlow
from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.chapterpageseparator import ChapterPageSeparator
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.footnotes.footnoteposition import FootnotePosition
    from aspose.words_foss.model.nrx.grpfihdt import GrpfIhdt
    from aspose.words_foss.model.sections.linenumberrestartmode import LineNumberRestartMode
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.sections.pageborderappliesto import PageBorderAppliesTo
    from aspose.words_foss.model.sections.pageborderdistancefrom import PageBorderDistanceFrom
    from aspose.words_foss.model.sections.pageverticalalignment import PageVerticalAlignment
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.sections.textcolumncollectioninternal import TextColumnCollectionInternal
else:
    ChapterPageSeparator = _lazy_import(globals(), 'ChapterPageSeparator', 'aspose.words_foss.model.sections.chapterpageseparator', 'ChapterPageSeparator')
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    FootnotePosition = _lazy_import(globals(), 'FootnotePosition', 'aspose.words_foss.model.footnotes.footnoteposition', 'FootnotePosition')
    GrpfIhdt = _lazy_import(globals(), 'GrpfIhdt', 'aspose.words_foss.model.nrx.grpfihdt', 'GrpfIhdt')
    LineNumberRestartMode = _lazy_import(globals(), 'LineNumberRestartMode', 'aspose.words_foss.model.sections.linenumberrestartmode', 'LineNumberRestartMode')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    PageBorderAppliesTo = _lazy_import(globals(), 'PageBorderAppliesTo', 'aspose.words_foss.model.sections.pageborderappliesto', 'PageBorderAppliesTo')
    PageBorderDistanceFrom = _lazy_import(globals(), 'PageBorderDistanceFrom', 'aspose.words_foss.model.sections.pageborderdistancefrom', 'PageBorderDistanceFrom')
    PageVerticalAlignment = _lazy_import(globals(), 'PageVerticalAlignment', 'aspose.words_foss.model.sections.pageverticalalignment', 'PageVerticalAlignment')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    TextColumnCollectionInternal = _lazy_import(globals(), 'TextColumnCollectionInternal', 'aspose.words_foss.model.sections.textcolumncollectioninternal', 'TextColumnCollectionInternal')


class SectPr(SectPr_partial_part_1, SectPr_partial_part_2, WordAttrCollection, ISectionAttrSource):
    DefaultsCache: IntToObjDictionary[SectPr] = IntToObjDictionary()
    BorderAttrs: list[int] = [2130, 2140, 2150, 2160]
    __defaults_sync: threading.RLock = threading.RLock()
    __defaults: SectPr
    __test_mode: threading.local = threading.local()
    # Instance field self.__system_lcid; the class value is the default 0 a new instance has in C#.
    __system_lcid: int = 0
    __test_default_margins: LocaleDefaults.Margins = LocaleDefaults.Margins(1800, 1800, 1440, 1440)
    __test_indefinite_locale: int = -1
    __test_header_footer_distance_for_load: int = 720
    __test_header_footer_distance_for_new: int = 708
    __test_column_spacing_for_load: int = 720
    __test_column_spacing_for_new: int = 708

    @classmethod
    def _static_init(cls) -> None:
        defaults = SectPr()
        SectPr.__defaults = defaults

        defaults.add(sectattr.SectionStart, SectionStart.NewPage)
        defaults.add(sectattr.DifferentFirstPageHeaderFooter, False)
        defaults.add(sectattr.SuppressEndnotes, False)
        defaults.add(sectattr.VerticalAlignment, PageVerticalAlignment.Top)
        defaults.add(sectattr.TextFlow, TextFlow.Horizontal)
        defaults.add(sectattr.Bidi, False)

        defaults.add(sectattr.PageWidth, 12240)
        defaults.add(sectattr.PageHeight, 15840)
        defaults.add(sectattr.Orientation, Orientation.Portrait)
        defaults.add(sectattr.PaperCode, 0)

        defaults.add(sectattr.Gutter, 0)

        defaults.add(sectattr.FirstPageTray, 0)
        defaults.add(sectattr.OtherPagesTray, 0)

        defaults.add(sectattr.ChapterPageSeparator, ChapterPageSeparator.Hyphen)
        defaults.add(sectattr.HeadingLevelForChapter, 0)
        defaults.add(sectattr.PageNumberStyle, NumberStyle.Arabic)
        defaults.add(sectattr.RestartPageNumbering, False)
        defaults.add(sectattr.PageStartingNumber, 1)

        defaults.add(sectattr.LineNumberRestartMode, LineNumberRestartMode.RestartPage)
        defaults.add(sectattr.LineNumberCountBy, 0)
        defaults.add(sectattr.LineNumberDistanceFromText, 0)
        defaults.add(sectattr.LineStartingNumber, 1)

        defaults.add(sectattr.ColumnsEvenlySpaced, True)
        defaults.add(sectattr.ColumnsCount, 1)
        defaults.add(sectattr.ColumnsLineBetween, False)
        # This is a complex attribute. Be careful not to modify the actual values in it.
        defaults.add(sectattr.Columns, TextColumnCollectionInternal())

        defaults.add(sectattr.RtlGutter, False)
        defaults.add(sectattr.Unlocked, False)

        # These are complex attributes. Be careful not to modify the actual values in them.
        defaults.add(sectattr.BorderLeft, Border())
        defaults.add(sectattr.BorderRight, Border())
        defaults.add(sectattr.BorderTop, Border())
        defaults.add(sectattr.BorderBottom, Border())

        defaults.add(sectattr.BorderAppliesTo, PageBorderAppliesTo.AllPages)
        defaults.add(sectattr.BorderDistanceFrom, PageBorderDistanceFrom.Text)
        defaults.add(sectattr.BorderAlwaysInFront, True)

        defaults.add(sectattr.CharSpace, 0)
        defaults.add(sectattr.LinePitch, 0)
        defaults.add(sectattr.GridType, 0)

        defaults.add(sectattr.FootnoteLocation, FootnotePosition.BottomOfPage)
        defaults.add(sectattr.FootnoteNumberStyle, NumberStyle.Arabic)
        defaults.add(sectattr.FootnoteStartNumber, 1)
        defaults.add(sectattr.FootnoteNumberingRule, FootnoteNumberingRule.Continuous)
        defaults.add(sectattr.FootnoteColumns, 0)

        defaults.add(sectattr.EndnoteLocation, EndnotePosition.EndOfDocument)
        defaults.add(sectattr.EndnoteNumberStyle, NumberStyle.LowercaseRoman)
        defaults.add(sectattr.EndnoteStartNumber, 1)
        defaults.add(sectattr.EndnoteNumberingRule, FootnoteNumberingRule.Continuous)

        defaults.add(sectattr.Sys_GprfIhdt, GrpfIhdt.None_)

        defaults.add(sectattr.Rsid, 0)

    @property
    def border_always_in_front(self) -> bool:
        return self.fetch_attr(sectattr.BorderAlwaysInFront)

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
    def border_bottom(self) -> Border:
        return self.fetch_attr(sectattr.BorderBottom)

    @border_bottom.setter
    def border_bottom(self, value: Border) -> None:
        self.set_attr(sectattr.BorderBottom, value)

    @property
    def border_distance_from(self) -> PageBorderDistanceFrom:
        return PageBorderDistanceFrom(self.fetch_attr(sectattr.BorderDistanceFrom))

    @border_distance_from.setter
    def border_distance_from(self, value: PageBorderDistanceFrom) -> None:
        self.set_attr(sectattr.BorderDistanceFrom, value)

    @property
    def border_left(self) -> Border:
        return self.fetch_attr(sectattr.BorderLeft)

    @border_left.setter
    def border_left(self, value: Border) -> None:
        self.set_attr(sectattr.BorderLeft, value)

    @property
    def border_right(self) -> Border:
        return self.fetch_attr(sectattr.BorderRight)

    @border_right.setter
    def border_right(self, value: Border) -> None:
        self.set_attr(sectattr.BorderRight, value)

    @property
    def border_top(self) -> Border:
        return self.fetch_attr(sectattr.BorderTop)

    @border_top.setter
    def border_top(self, value: Border) -> None:
        self.set_attr(sectattr.BorderTop, value)

    @property
    def chapter_page_separator(self) -> ChapterPageSeparator:
        return ChapterPageSeparator(self.fetch_attr(sectattr.ChapterPageSeparator))

    @chapter_page_separator.setter
    def chapter_page_separator(self, value: ChapterPageSeparator) -> None:
        self.set_attr(sectattr.ChapterPageSeparator, value)

    @property
    def chapter_page_separator_final(self) -> ChapterPageSeparator:
        return ChapterPageSeparator(
            self.fetch_attr(sectattr.ChapterPageSeparator, RevisionsView.Final))

    @property
    def char_space(self) -> int:
        return self.fetch_attr(sectattr.CharSpace)

    @char_space.setter
    def char_space(self, value: int) -> None:
        self.set_attr(sectattr.CharSpace, value)

    @property
    def columns_count(self) -> int:
        return self.fetch_attr(sectattr.ColumnsCount)

    @columns_count.setter
    def columns_count(self, value: int) -> None:
        self.set_attr(sectattr.ColumnsCount, value)

    @property
    def columns_line_between(self) -> bool:
        return self.fetch_attr(sectattr.ColumnsLineBetween)

    @columns_line_between.setter
    def columns_line_between(self, value: bool) -> None:
        self.set_attr(sectattr.ColumnsLineBetween, value)

    @property
    def different_first_page_header_footer(self) -> bool:
        return self.fetch_attr(sectattr.DifferentFirstPageHeaderFooter)

    @different_first_page_header_footer.setter
    def different_first_page_header_footer(self, value: bool) -> None:
        self.set_attr(sectattr.DifferentFirstPageHeaderFooter, value)

    @property
    def first_page_tray(self) -> int:
        return self.fetch_attr(sectattr.FirstPageTray)

    @first_page_tray.setter
    def first_page_tray(self, value: int) -> None:
        self.set_attr(sectattr.FirstPageTray, value)

    @property
    def heading_level_for_chapter(self) -> int:
        return self.fetch_attr(sectattr.HeadingLevelForChapter)

    @heading_level_for_chapter.setter
    def heading_level_for_chapter(self, value: int) -> None:
        self.set_attr(sectattr.HeadingLevelForChapter, value)

    @property
    def heading_level_for_chapter_final(self) -> int:
        return self.fetch_attr(sectattr.HeadingLevelForChapter, RevisionsView.Final)

    @property
    def line_number_count_by(self) -> int:
        return self.fetch_attr(sectattr.LineNumberCountBy)

    @line_number_count_by.setter
    def line_number_count_by(self, value: int) -> None:
        self.set_attr(sectattr.LineNumberCountBy, value)

    @property
    def line_number_restart_mode(self) -> LineNumberRestartMode:
        return LineNumberRestartMode(self.fetch_attr(sectattr.LineNumberRestartMode))

    @line_number_restart_mode.setter
    def line_number_restart_mode(self, value: LineNumberRestartMode) -> None:
        self.set_attr(sectattr.LineNumberRestartMode, value)

    @property
    def line_pitch(self) -> int:
        return self.fetch_attr(sectattr.LinePitch)

    @line_pitch.setter
    def line_pitch(self, value: int) -> None:
        self.set_attr(sectattr.LinePitch, value)

    @property
    def line_starting_number(self) -> int:
        return self.fetch_attr(sectattr.LineStartingNumber)

    @line_starting_number.setter
    def line_starting_number(self, value: int) -> None:
        self.set_attr(sectattr.LineStartingNumber, value)

    @property
    def orientation(self) -> Orientation:
        return Orientation(self.fetch_attr(sectattr.Orientation))

    @orientation.setter
    def orientation(self, value: Orientation) -> None:
        self.set_attr(sectattr.Orientation, value)

    @property
    def other_pages_tray(self) -> int:
        return self.fetch_attr(sectattr.OtherPagesTray)

    @other_pages_tray.setter
    def other_pages_tray(self, value: int) -> None:
        self.set_attr(sectattr.OtherPagesTray, value)

    @property
    def page_height(self) -> int:
        return self.fetch_attr(sectattr.PageHeight)

    @page_height.setter
    def page_height(self, value: int) -> None:
        self.set_attr(sectattr.PageHeight, value)

    @property
    def page_number_style(self) -> NumberStyle:
        return NumberStyle(self.fetch_attr(sectattr.PageNumberStyle))

    @page_number_style.setter
    def page_number_style(self, value: NumberStyle) -> None:
        self.set_attr(sectattr.PageNumberStyle, value)

    @property
    def page_number_style_final(self) -> NumberStyle:
        return NumberStyle(self.fetch_attr(sectattr.PageNumberStyle, RevisionsView.Final))

    @property
    def page_starting_number(self) -> int:
        return self.fetch_attr(sectattr.PageStartingNumber)

    @page_starting_number.setter
    def page_starting_number(self, value: int) -> None:
        self.set_attr(sectattr.PageStartingNumber, value)

    @property
    def page_starting_number_final(self) -> int:
        return self.fetch_attr(sectattr.PageStartingNumber, RevisionsView.Final)

    @property
    def page_width(self) -> int:
        return self.fetch_attr(sectattr.PageWidth)

    @page_width.setter
    def page_width(self, value: int) -> None:
        self.set_attr(sectattr.PageWidth, value)

    @property
    def restart_page_numbering(self) -> bool:
        return self.fetch_attr(sectattr.RestartPageNumbering)

    @restart_page_numbering.setter
    def restart_page_numbering(self, value: bool) -> None:
        self.set_attr(sectattr.RestartPageNumbering, value)

    @property
    def section_start(self) -> SectionStart:
        return SectionStart(self.fetch_attr(sectattr.SectionStart))

    @section_start.setter
    def section_start(self, value: SectionStart) -> None:
        self.set_attr(sectattr.SectionStart, value)

    @property
    def suppress_endnotes(self) -> bool:
        return self.fetch_attr(sectattr.SuppressEndnotes)

    @suppress_endnotes.setter
    def suppress_endnotes(self, value: bool) -> None:
        self.set_attr(sectattr.SuppressEndnotes, value)

    @property
    def vertical_alignment(self) -> PageVerticalAlignment:
        return PageVerticalAlignment(self.fetch_attr(sectattr.VerticalAlignment))

    @vertical_alignment.setter
    def vertical_alignment(self, value: PageVerticalAlignment) -> None:
        self.set_attr(sectattr.VerticalAlignment, value)


SectPr._static_init()