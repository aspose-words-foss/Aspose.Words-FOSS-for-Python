from __future__ import annotations
from aspose.words_foss.model.sections.textflow import TextFlow
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.footnotes.footnoteposition import FootnotePosition
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.sections.sectionlayoutmode import SectionLayoutMode
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    FootnotePosition = _lazy_import(globals(), 'FootnotePosition', 'aspose.words_foss.model.footnotes.footnoteposition', 'FootnotePosition')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    SectionLayoutMode = _lazy_import(globals(), 'SectionLayoutMode', 'aspose.words_foss.model.sections.sectionlayoutmode', 'SectionLayoutMode')


class SectPr_partial_part_1:
    @property
    def bidi(self) -> bool:
        return bool(self.fetch_attr(sectattr.Bidi))

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.set_attr(sectattr.Bidi, value)

    @property
    def bottom_margin(self) -> int:
        return int(self.fetch_attr(sectattr.BottomMargin))

    @bottom_margin.setter
    def bottom_margin(self, value: int) -> None:
        self.set_attr(sectattr.BottomMargin, value)

    @property
    def columns_evenly_spaced(self) -> bool:
        return bool(self.fetch_attr(sectattr.ColumnsEvenlySpaced))

    @columns_evenly_spaced.setter
    def columns_evenly_spaced(self, value: bool) -> None:
        self.set_attr(sectattr.ColumnsEvenlySpaced, value)

    @property
    def columns_spacing(self) -> int:
        return int(self.fetch_attr(sectattr.ColumnsSpacing))

    @columns_spacing.setter
    def columns_spacing(self, value: int) -> None:
        self.set_attr(sectattr.ColumnsSpacing, value)

    @property
    def endnote_number_style(self) -> NumberStyle:
        return NumberStyle(
            self.fetch_attr(sectattr.FootnoteNumberStyle + sectattr.EndnoteKeyDelta)
        )

    @endnote_number_style.setter
    def endnote_number_style(self, value: NumberStyle) -> None:
        self.set_attr(sectattr.FootnoteNumberStyle + sectattr.EndnoteKeyDelta, value)

    @property
    def endnote_numbering_rule(self) -> FootnoteNumberingRule:
        return FootnoteNumberingRule(
            self.fetch_attr(sectattr.FootnoteNumberingRule + sectattr.EndnoteKeyDelta)
        )

    @endnote_numbering_rule.setter
    def endnote_numbering_rule(self, value: FootnoteNumberingRule) -> None:
        self.set_attr(sectattr.FootnoteNumberingRule + sectattr.EndnoteKeyDelta, value)

    @property
    def endnote_position(self) -> EndnotePosition:
        return EndnotePosition(
            self.fetch_attr(sectattr.FootnoteLocation + sectattr.EndnoteKeyDelta)
        )

    @endnote_position.setter
    def endnote_position(self, value: EndnotePosition) -> None:
        self.set_attr(sectattr.FootnoteLocation + sectattr.EndnoteKeyDelta, value)

    @property
    def endnote_start_number(self) -> int:
        return int(
            self.fetch_attr(sectattr.FootnoteStartNumber + sectattr.EndnoteKeyDelta)
        )

    @endnote_start_number.setter
    def endnote_start_number(self, value: int) -> None:
        self.set_attr(sectattr.FootnoteStartNumber + sectattr.EndnoteKeyDelta, value)

    @property
    def footer_distance(self) -> int:
        return int(self.fetch_attr(sectattr.FooterDistance))

    @footer_distance.setter
    def footer_distance(self, value: int) -> None:
        self.set_attr(sectattr.FooterDistance, value)

    @property
    def footnote_columns(self) -> int:
        return int(self.fetch_attr(sectattr.FootnoteColumns))

    @footnote_columns.setter
    def footnote_columns(self, value: int) -> None:
        self.set_attr(sectattr.FootnoteColumns, value)

    @property
    def footnote_number_style(self) -> NumberStyle:
        return NumberStyle(self.fetch_attr(sectattr.FootnoteNumberStyle))

    @footnote_number_style.setter
    def footnote_number_style(self, value: NumberStyle) -> None:
        self.set_attr(sectattr.FootnoteNumberStyle, value)

    @property
    def footnote_numbering_rule(self) -> FootnoteNumberingRule:
        return FootnoteNumberingRule(self.fetch_attr(sectattr.FootnoteNumberingRule))

    @footnote_numbering_rule.setter
    def footnote_numbering_rule(self, value: FootnoteNumberingRule) -> None:
        self.set_attr(sectattr.FootnoteNumberingRule, value)

    @property
    def footnote_position(self) -> FootnotePosition:
        return FootnotePosition(self.fetch_attr(sectattr.FootnoteLocation))

    @footnote_position.setter
    def footnote_position(self, value: FootnotePosition) -> None:
        self.set_attr(sectattr.FootnoteLocation, value)

    @property
    def footnote_start_number(self) -> int:
        return int(self.fetch_attr(sectattr.FootnoteStartNumber))

    @footnote_start_number.setter
    def footnote_start_number(self, value: int) -> None:
        self.set_attr(sectattr.FootnoteStartNumber, value)

    def get_content_width_twips(self, countGutter: bool) -> int:
        gutter = self.gutter if countGutter else 0

        # Width available for columns on the page.
        return self.page_width - self.left_margin - self.right_margin - gutter

    def get_total_evenly_spaced_column_size_twips(self, hasSideGutter: bool) -> int:

        # Width available for columns on the page.
        available_width = self.get_content_width_twips(hasSideGutter)

        # In TestDefect23855 ColumnsCount is 0 for some reason.
        spacing_count = max(self.columns_count - 1, 0)
        available_width -= spacing_count * self.columns_spacing

        return available_width

    @property
    def grid_type(self) -> SectionLayoutMode:
        return SectionLayoutMode(self.fetch_attr(sectattr.GridType))

    @grid_type.setter
    def grid_type(self, value: SectionLayoutMode) -> None:
        self.set_attr(sectattr.GridType, value)

    @property
    def gutter(self) -> int:
        return int(self.fetch_attr(sectattr.Gutter))

    @gutter.setter
    def gutter(self, value: int) -> None:
        self.set_attr(sectattr.Gutter, value)

    @property
    def header_distance(self) -> int:
        return int(self.fetch_attr(sectattr.HeaderDistance))

    @header_distance.setter
    def header_distance(self, value: int) -> None:
        self.set_attr(sectattr.HeaderDistance, value)

    @property
    def left_margin(self) -> int:
        return int(self.fetch_attr(sectattr.LeftMargin))

    @left_margin.setter
    def left_margin(self, value: int) -> None:
        self.set_attr(sectattr.LeftMargin, value)

    @property
    def line_number_distance_from_text(self) -> int:
        return int(self.fetch_attr(sectattr.LineNumberDistanceFromText))

    @line_number_distance_from_text.setter
    def line_number_distance_from_text(self, value: int) -> None:
        self.set_attr(sectattr.LineNumberDistanceFromText, value)

    @property
    def right_margin(self) -> int:
        return int(self.fetch_attr(sectattr.RightMargin))

    @right_margin.setter
    def right_margin(self, value: int) -> None:
        self.set_attr(sectattr.RightMargin, value)

    @property
    def rtl_gutter(self) -> bool:
        return bool(self.fetch_attr(sectattr.RtlGutter))

    @rtl_gutter.setter
    def rtl_gutter(self, value: bool) -> None:
        self.set_attr(sectattr.RtlGutter, value)

    @property
    def text_flow(self) -> TextFlow:
        return TextFlow(self.fetch_attr(sectattr.TextFlow))

    @text_flow.setter
    def text_flow(self, value: TextFlow) -> None:
        self.set_attr(sectattr.TextFlow, value)

    @property
    def top_margin(self) -> int:
        return int(self.fetch_attr(sectattr.TopMargin))

    @top_margin.setter
    def top_margin(self, value: int) -> None:
        self.set_attr(sectattr.TopMargin, value)

    @property
    def unlocked(self) -> bool:
        return bool(self.fetch_attr(sectattr.Unlocked))

    @unlocked.setter
    def unlocked(self, value: bool) -> None:
        self.set_attr(sectattr.Unlocked, value)