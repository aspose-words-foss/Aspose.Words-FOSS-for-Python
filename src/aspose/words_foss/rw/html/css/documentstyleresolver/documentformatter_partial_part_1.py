from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html.css.documentstyleresolver import htmltableformater
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablestyleoptions import TableStyleOptions
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    htmltableformater = _lazy_import(globals(), 'htmltableformater', 'aspose.words_foss.rw.html.css.documentstyleresolver', 'htmltableformater')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    TableStyleOptions = _lazy_import(globals(), 'TableStyleOptions', 'aspose.words_foss.model.tables.tablestyleoptions', 'TableStyleOptions')


class DocumentFormatter_partial_part_1:
    def apply_font_style_and_formatting(self, font: Font) -> None:
        style = self._DocumentFormatter__style_formatter.get_model_style(StyleType.Character)
        if (style is not None) and (font.style is not style):
            font.style = style

        self._DocumentFormatter__font_formatter.format(font, self._DocumentFormatter__css_style_tracker)

    def apply_paragraph_style_and_formatting(self, pf: ParagraphFormat) -> None:
        style = self._DocumentFormatter__style_formatter.get_model_style(StyleType.Paragraph)
        if (style is not None) and (pf.style is not style):
            pf.style = style

        self._DocumentFormatter__paragraph_formatter.format(pf, self._DocumentFormatter__css_style_tracker)

    @property
    def element_deletion_revision(self) -> EditRevision:
        return self._DocumentFormatter__css_style_tracker.element_deletion_revision

    @property
    def element_insertion_revision(self) -> EditRevision:
        return self._DocumentFormatter__css_style_tracker.element_insertion_revision

    @property
    def style_without_declarations(self) -> Style:
        return self._DocumentFormatter__style_formatter.style_without_declarations

    def to_font(self, font: Font, paragraphStyle: Style) -> None:
        # Also think about font size adjustment here.
        # We should correct size at the very end of collecting style information or even after particular node is parsed.
        # This is unlikely that we get such a style in a style sheet.

        if self._DocumentFormatter__css_style_tracker.is_empty:
            return

        self._DocumentFormatter__css_style_tracker.push_implicit_span()

        if self._DocumentFormatter__remove_duplicate_direct_formatting:
            new_run_pr = RunPr()
            new_font = Font.make_font(new_run_pr, self._DocumentFormatter__document)

            # Needed to make Font.Style work on underlying levels.
            existing_font_style = font.style
            if existing_font_style.style_identifier != StyleIdentifier.DefaultParagraphFont:
                new_font.istd = existing_font_style.istd

            self.apply_font_style_and_formatting(new_font)

            # Apply only formatting that don't duplicate formatting from other levels (styles, document defaults, etc.)

            existing_run_pr = paragraphStyle.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
            new_font.style.expand_run_pr(existing_run_pr, RunPrExpandFlags.Normal)

            for i in range(new_run_pr.count):
                key = new_run_pr.get_key(i)
                existing_value = existing_run_pr.fetch_attr(key)
                new_value = new_run_pr[key]
                # Style istd is always copied here. It's checked for duplicates elsewhere.
                if (key == fontattr.Istd) or (existing_value is None) or (not (new_value == existing_value)):
                    font.parent.set_run_attr(key, new_value)
        else:
            self.apply_font_style_and_formatting(font)

        self._DocumentFormatter__css_style_tracker.pop_implicit_element()

    def to_paragraph_format(self, paragraph: Paragraph) -> None:
        if self._DocumentFormatter__css_style_tracker.is_empty:
            return

        self._DocumentFormatter__css_style_tracker.push_implicit_div()

        self.apply_paragraph_style_and_formatting(paragraph.paragraph_format)

        if self._DocumentFormatter__remove_duplicate_direct_formatting:
            paragraph.remove_duplicate_direct_formatting(RevisionsView.Original)

        self._DocumentFormatter__css_style_tracker.pop_implicit_element()

    def to_table(self, table: Table, topCaptionCount: int, bottomCaptionCount: int, appliedLeftBorder: CssBorder, appliedRightBorder: CssBorder) -> None:
        if self._DocumentFormatter__css_style_tracker.is_empty:
            return

        style = self._DocumentFormatter__style_formatter.get_model_style(StyleType.Table)
        if style is not None:
            for row in table.rows:
                row.table_pr.set_attr(tableattr.Istd, style.istd)

        # WORDSNET-12135 Table Style does not import into output document while using InsertHTML.
        # In this case table uses an already existed document style, so apply this style to the table completely.
        if (style is not None) and not style.built_in:
            table.style_options = (
                TableStyleOptions.FirstRow
                | TableStyleOptions.FirstColumn
                | TableStyleOptions.RowBands
                | TableStyleOptions.LastColumn
                | TableStyleOptions.LastRow
            )

        htmltableformater.to_table(
            table,
            topCaptionCount,
            bottomCaptionCount,
            appliedLeftBorder,
            appliedRightBorder,
            self._DocumentFormatter__css_style_tracker,
        )