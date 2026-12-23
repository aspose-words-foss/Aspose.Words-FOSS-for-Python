from __future__ import annotations
from aspose.words_foss.model.sections.orientation import Orientation
from aspose.words_foss.model.sections.sectionstart import SectionStart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.sections.chapterpageseparator import ChapterPageSeparator
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.footnotes.footnoteposition import FootnotePosition
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.sections.linenumberrestartmode import LineNumberRestartMode
    from aspose.words_foss.model.sections.pageborderappliesto import PageBorderAppliesTo
    from aspose.words_foss.model.sections.pageborderdistancefrom import PageBorderDistanceFrom
    from aspose.words_foss.model.sections.pageverticalalignment import PageVerticalAlignment
    from aspose.words_foss.model.sections.sectionlayoutmode import SectionLayoutMode
else:
    ChapterPageSeparator = _lazy_import(globals(), 'ChapterPageSeparator', 'aspose.words_foss.model.sections.chapterpageseparator', 'ChapterPageSeparator')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    FootnotePosition = _lazy_import(globals(), 'FootnotePosition', 'aspose.words_foss.model.footnotes.footnoteposition', 'FootnotePosition')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    LineNumberRestartMode = _lazy_import(globals(), 'LineNumberRestartMode', 'aspose.words_foss.model.sections.linenumberrestartmode', 'LineNumberRestartMode')
    PageBorderAppliesTo = _lazy_import(globals(), 'PageBorderAppliesTo', 'aspose.words_foss.model.sections.pageborderappliesto', 'PageBorderAppliesTo')
    PageBorderDistanceFrom = _lazy_import(globals(), 'PageBorderDistanceFrom', 'aspose.words_foss.model.sections.pageborderdistancefrom', 'PageBorderDistanceFrom')
    PageVerticalAlignment = _lazy_import(globals(), 'PageVerticalAlignment', 'aspose.words_foss.model.sections.pageverticalalignment', 'PageVerticalAlignment')
    SectionLayoutMode = _lazy_import(globals(), 'SectionLayoutMode', 'aspose.words_foss.model.sections.sectionlayoutmode', 'SectionLayoutMode')


def chapter_page_separator_to_xml(value: ChapterPageSeparator, isDocx: bool) -> str:
    if value == ChapterPageSeparator.Hyphen:
        return "hyphen"
    if value == ChapterPageSeparator.Period:
        return "period"
    if value == ChapterPageSeparator.Colon:
        return "colon"
    if value == ChapterPageSeparator.EmDash:
        return "emDash" if isDocx else "em-dash"
    if value == ChapterPageSeparator.EnDash:
        return "enDash" if isDocx else "en-dash"
    return ""


def doc_grid_type_to_xml(value: SectionLayoutMode, isDocx: bool) -> str:
    if value == SectionLayoutMode.Grid:
        return "linesAndChars" if isDocx else "lines-and-chars"
    if value == SectionLayoutMode.LineGrid:
        return "lines"
    if value == SectionLayoutMode.SnapToChars:
        return "snapToChars" if isDocx else "snap-to-chars"
    return ""


def endnote_position_to_xml(value: EndnotePosition, isDocx: bool) -> str:
    if value == EndnotePosition.EndOfSection:
        return "sectEnd" if isDocx else "sect-end"
    if value == EndnotePosition.EndOfDocument:
        return "docEnd" if isDocx else "doc-end"
    return ""


def footnote_position_to_xml(value: FootnotePosition, isDocx: bool) -> str:
    if value == FootnotePosition.BottomOfPage:
        return "pageBottom" if isDocx else "page-bottom"
    if value == FootnotePosition.BeneathText:
        return "beneathText" if isDocx else "beneath-text"
    return ""


def header_footer_type_to_xml(value: HeaderFooterType, isDocx: bool) -> str:
    if value in (HeaderFooterType.HeaderEven, HeaderFooterType.FooterEven):
        return "even"
    if value in (HeaderFooterType.HeaderFirst, HeaderFooterType.FooterFirst):
        return "first"
    if value in (HeaderFooterType.HeaderPrimary, HeaderFooterType.FooterPrimary):
        return "default" if isDocx else "odd"
    raise InvalidOperationException("Unknown header footer type.")


def line_number_restart_mode_to_xml(value: LineNumberRestartMode, isDocx: bool) -> str:
    if value == LineNumberRestartMode.Continuous:
        return "continuous"
    if value == LineNumberRestartMode.RestartPage:
        return "newPage" if isDocx else "new-page"
    if value == LineNumberRestartMode.RestartSection:
        return "newSection" if isDocx else "new-section"
    return ""


def note_numbering_rule_to_xml(value: FootnoteNumberingRule, isDocx: bool) -> str:
    if value == FootnoteNumberingRule.Default:
        return ""
    if value == FootnoteNumberingRule.Continuous:
        return "continuous"
    if value == FootnoteNumberingRule.RestartSection:
        return "eachSect" if isDocx else "each-sect"
    if value == FootnoteNumberingRule.RestartPage:
        return "eachPage" if isDocx else "each-page"
    return ""


def orientation_to_xml(value: Orientation) -> str:
    if value == Orientation.Landscape:
        return "landscape"
    if value == Orientation.Portrait:
        return "portrait"
    return ""


def page_border_applies_to_to_xml(value: PageBorderAppliesTo, isDocx: bool) -> str:
    if value == PageBorderAppliesTo.AllPages:
        return "allPages" if isDocx else "all-pages"
    if value == PageBorderAppliesTo.FirstPage:
        return "firstPage" if isDocx else "first-page"
    if value == PageBorderAppliesTo.OtherPages:
        return "notFirstPage" if isDocx else "not-first-page"
    return ""


def page_border_distance_from_to_xml(value: PageBorderDistanceFrom) -> str:
    if value == PageBorderDistanceFrom.PageEdge:
        return "page"
    if value == PageBorderDistanceFrom.Text:
        return "text"
    return ""


def page_vertical_alignment_to_xml(value: PageVerticalAlignment) -> str:
    if value == PageVerticalAlignment.Top:
        return "top"
    if value == PageVerticalAlignment.Center:
        return "center"
    if value == PageVerticalAlignment.Justify:
        return "both"
    if value == PageVerticalAlignment.Bottom:
        return "bottom"
    return ""


def section_start_to_xml(value: SectionStart, isDocx: bool) -> str:
    if value == SectionStart.Continuous:
        return "continuous"
    if value == SectionStart.EvenPage:
        return "evenPage" if isDocx else "even-page"
    if value == SectionStart.NewColumn:
        return "nextColumn" if isDocx else "next-column"
    if value == SectionStart.NewPage:
        return "nextPage" if isDocx else "next-page"
    if value == SectionStart.OddPage:
        return "oddPage" if isDocx else "odd-page"
    return ""


def xml_to_chapter_page_separator(value: str) -> ChapterPageSeparator:
    if value == "hyphen":
        return ChapterPageSeparator.Hyphen
    if value == "period":
        return ChapterPageSeparator.Period
    if value == "colon":
        return ChapterPageSeparator.Colon
    if value in ("emDash", "em-dash"):
        return ChapterPageSeparator.EmDash
    if value in ("enDash", "en-dash"):
        return ChapterPageSeparator.EnDash
    return ChapterPageSeparator.Hyphen


def xml_to_doc_grid_type(value: str) -> SectionLayoutMode:
    if value in ("linesAndChars", "lines-and-chars"):
        return SectionLayoutMode.Grid
    if value == "lines":
        return SectionLayoutMode.LineGrid
    if value in ("snapToChars", "snap-to-chars"):
        return SectionLayoutMode.SnapToChars
    return SectionLayoutMode.Default


def xml_to_endnote_position(value: str) -> EndnotePosition:
    if value in ("sectEnd", "sect-end"):
        return EndnotePosition.EndOfSection
    if value in ("docEnd", "doc-end"):
        return EndnotePosition.EndOfDocument
    return EndnotePosition.EndOfDocument


def xml_to_footnote_position(value: str) -> FootnotePosition:
    if value in ("pageBottom", "page-bottom"):
        return FootnotePosition.BottomOfPage
    if value in ("beneathText", "beneath-text"):
        return FootnotePosition.BeneathText
    return FootnotePosition.BottomOfPage


def xml_to_header_footer_type(value: str, isHeader: bool) -> HeaderFooterType:
    if value == "even":
        if isHeader:
            return HeaderFooterType.HeaderEven
        return HeaderFooterType.FooterEven
    if value == "first":
        if isHeader:
            return HeaderFooterType.HeaderFirst
        return HeaderFooterType.FooterFirst
    if isHeader:
        return HeaderFooterType.HeaderPrimary
    return HeaderFooterType.FooterPrimary


def xml_to_line_number_restart_mode(value: str) -> LineNumberRestartMode:
    if value == "continuous":
        return LineNumberRestartMode.Continuous
    if value in ("newPage", "new-page"):
        return LineNumberRestartMode.RestartPage
    if value in ("newSection", "new-section"):
        return LineNumberRestartMode.RestartSection
    return LineNumberRestartMode.RestartPage


def xml_to_note_numbering_rule(value: str) -> FootnoteNumberingRule:
    if value == "continuous":
        return FootnoteNumberingRule.Continuous
    if value in ("eachSect", "each-sect"):
        return FootnoteNumberingRule.RestartSection
    if value in ("eachPage", "each-page"):
        return FootnoteNumberingRule.RestartPage
    return FootnoteNumberingRule.Default


def xml_to_orientation(value: str) -> Orientation:
    if value == "landscape":
        return Orientation.Landscape
    if value == "portrait":
        return Orientation.Portrait
    return Orientation.Portrait


def xml_to_page_border_applies_to(value: str) -> PageBorderAppliesTo:
    if value in ("allPages", "all-pages"):
        return PageBorderAppliesTo.AllPages
    if value in ("firstPage", "first-page"):
        return PageBorderAppliesTo.FirstPage
    if value in ("notFirstPage", "not-first-page"):
        return PageBorderAppliesTo.OtherPages
    return PageBorderAppliesTo.AllPages


def xml_to_page_border_distance_from(value: str) -> PageBorderDistanceFrom:
    if value == "page":
        return PageBorderDistanceFrom.PageEdge
    if value == "text":
        return PageBorderDistanceFrom.Text
    return PageBorderDistanceFrom.PageEdge


def xml_to_page_vertical_alignment(value: str) -> PageVerticalAlignment:
    if value == "top":
        return PageVerticalAlignment.Top
    if value == "center":
        return PageVerticalAlignment.Center
    if value == "both":
        return PageVerticalAlignment.Justify
    if value == "bottom":
        return PageVerticalAlignment.Bottom
    return PageVerticalAlignment.Top


def xml_to_section_start(value: str) -> SectionStart:
    if value == "continuous":
        return SectionStart.Continuous
    if value in ("evenPage", "even-page"):
        return SectionStart.EvenPage
    if value in ("nextColumn", "next-column"):
        return SectionStart.NewColumn
    if value in ("nextPage", "next-page"):
        return SectionStart.NewPage
    if value in ("oddPage", "odd-page"):
        return SectionStart.OddPage
    return SectionStart.NewPage