from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.breaktype import BreakType
    from aspose.words_foss.model.text import controlchar
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.footnotes import footnoteutil
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.document.htmlinsertoptions import HtmlInsertOptions
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.specialchar import SpecialChar
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BreakType = _lazy_import(globals(), 'BreakType', 'aspose.words_foss.model.document.breaktype', 'BreakType')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    footnoteutil = _lazy_import(globals(), 'footnoteutil', 'aspose.words_foss.model.footnotes', 'footnoteutil')
    HtmlInsertOptions = _lazy_import(globals(), 'HtmlInsertOptions', 'aspose.words_foss.model.document.htmlinsertoptions', 'HtmlInsertOptions')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.footnotes.footnote import Footnote


class DocumentBuilder_partial_part_10:
    def fetch_inherited_para_attr(self, key: int) -> object:
        if self.current_paragraph is not None:
            return self.current_paragraph.fetch_inherited_para_attr(key, RevisionsView.Original)
        return self.document.styles.default_para_pr.fetch_attr(key)

    def fetch_para_attr(self, key: int) -> object:
        para_attr_source = self
        value = para_attr_source.get_direct_para_attr(key)
        return value if value is not None else para_attr_source.fetch_inherited_para_attr(key)

    def insert_break(self, breakType: BreakType) -> None:
        self.insert_break_core(breakType, True)

    def insert_break_core(self, breakType: BreakType, throwOnError: bool) -> None:
        if breakType == BreakType.ParagraphBreak:
            self.insert_paragraph()
            return
        if breakType == BreakType.PageBreak:
            if not self.check_can_serious_break(throwOnError):
                return
            in_the_para_start = self.is_at_start_of_paragraph and not self.is_at_end_of_paragraph
            self.insert_run(controlchar.PageBreak)
            # WORDSNET-22834 Add paragraph after the page break depending from the compatibility options.
            compat_options = self.document.compatibility_options
            if in_the_para_start and (not compat_options.split_pg_break_and_para_mark or compat_options.is_word_2013_or_later_compatible):
                self.insert_break_core(BreakType.ParagraphBreak, throwOnError)
            return
        if breakType == BreakType.ColumnBreak:
            if self.check_can_serious_break(throwOnError):
                self.insert_run(controlchar.ColumnBreak)
            return
        if breakType == BreakType.SectionBreakNewColumn:
            if self.check_can_serious_break(throwOnError):
                self.insert_section_core(SectionStart.NewColumn)
            return
        if breakType == BreakType.SectionBreakNewPage:
            if self.check_can_serious_break(throwOnError):
                self.insert_section_core(SectionStart.NewPage)
            return
        if breakType == BreakType.SectionBreakContinuous:
            if self.check_can_serious_break(throwOnError):
                self.insert_section_core(SectionStart.Continuous)
            return
        if breakType == BreakType.SectionBreakEvenPage:
            if self.check_can_serious_break(throwOnError):
                self.insert_section_core(SectionStart.EvenPage)
            return
        if breakType == BreakType.SectionBreakOddPage:
            if self.check_can_serious_break(throwOnError):
                self.insert_section_core(SectionStart.OddPage)
            return
        if breakType == BreakType.LineBreak:
            self.insert_run(controlchar.LineBreak)
            return
        if throwOnError:
            raise InvalidOperationException("Unknown break type.")

    @overload
    def insert_footnote(self, footnoteType: FootnoteType, footnoteText: str, /) -> 'Footnote': ...
    @overload
    def insert_footnote(self, footnoteType: FootnoteType, footnoteText: str, referenceMark: str, /) -> 'Footnote': ...
    def insert_footnote(self, footnoteType: FootnoteType, footnoteText: str, referenceMark: str = ..., /) -> 'Footnote':
        from aspose.words_foss.model.footnotes.footnote import Footnote

        if referenceMark is ...:
            referenceMark = None
        # Create the footnote.
        footnote = Footnote(self._DocumentBuilder__doc, footnoteType, not stringutil.has_chars(referenceMark), referenceMark, self.get_run_pr_copy())
        reference_style = self.document.styles.fetch_by_sti(footnoteutil.get_footnote_reference_style_identifier(footnoteType))
        footnote.run_pr[fontattr.Istd] = reference_style.istd
        self.insert_node(footnote)

        # Create a paragraph that will contain the footnote text.
        footnote_para = Paragraph(self._DocumentBuilder__doc)
        para_style = self.document.styles.fetch_by_sti(footnoteutil.get_footnote_text_style_identifier(footnoteType))
        footnote_para.para_pr[paraattr.Istd] = para_style.istd

        footnote.paragraphs.add(footnote_para)

        if footnote.is_auto:
            footnote_number = SpecialChar(self._DocumentBuilder__doc, controlchar.FootnoteRefChar, RunPr())
        else:
            footnote_number = Run(self._DocumentBuilder__doc, footnote.reference_mark, RunPr())
        footnote_number.run_pr[fontattr.Istd] = reference_style.istd
        footnote_para.append_child(footnote_number)

        if stringutil.has_chars(footnoteText):
            save_cursor = self.cursor
            self.move_to(footnote_para)
            self.write(" ")
            self.write(footnoteText)
            self.cursor = save_cursor

        return footnote

    @overload
    def insert_html(self, html: str, /) -> None: ...
    @overload
    def insert_html(self, html: str, useBuilderFormatting: bool, /) -> None: ...
    @overload
    def insert_html(self, html: str, options: HtmlInsertOptions, /) -> None: ...
    @overload
    def insert_html(self, html: str, options: HtmlInsertOptions, bookmarkNames: 'HashSetGeneric[str]', /) -> None: ...
    def insert_html(self, html: str, useBuilderFormatting: bool | HtmlInsertOptions = ..., bookmarkNames: 'HashSetGeneric[str]' = ..., /) -> None:
        if useBuilderFormatting is ...:
            options = HtmlInsertOptions.None_
        elif isinstance(useBuilderFormatting, bool):
            options = HtmlInsertOptions.UseBuilderFormatting if useBuilderFormatting else HtmlInsertOptions.None_
        else:
            options = useBuilderFormatting
        if bookmarkNames is ...:
            bookmarkNames = None

        self.ensure_current_run_is_split_by_char_offset()

        # WORDSNET-28036 Do not strip formatting in Design mode.
        if self.is_strip_formatting() and not self._DocumentBuilder__document_builder_options.design_mode:
            from aspose.words_foss.model.document.documentbuilder import DocumentBuilder

            builder = DocumentBuilder()
            builder.insert_html(html)
            self.write(DocumentBuilder.strip_control_chars(builder.document.to_string(SaveFormat.Text)))
        else:
            from aspose.words_foss.rw.factories import readerfactory

            html_inserter = readerfactory.create_html_document_inserter(html, options, self, bookmarkNames)
            html_inserter.read()

    def insert_hyperlink(self, displayText: str, urlOrBookmark: str, isBookmark: bool) -> 'Field':
        argumentutil.check_not_null(displayText, "displayText")
        argumentutil.check_not_null(urlOrBookmark, "hrefOrBookmark")

        field = self.start_hyperlink(urlOrBookmark, isBookmark, "", "")
        self.write(displayText)
        field.end = self.end_hyperlink()

        return field.get_field()

    def write(self, text: str) -> None:
        self.write_core(text, False)

    @overload
    def writeln(self, text: str, /) -> None: ...
    @overload
    def writeln(self) -> None: ...
    def writeln(self, text: str = ..., /) -> None:
        if text is ...:
            self.insert_paragraph()
            return
        self.write_core(text, True)


from inspect import getattr_static as _static

DocumentBuilder_partial_part_10.insert_break = _api.keywords(_static(DocumentBuilder_partial_part_10, 'insert_break'), False, [['breakType']])
DocumentBuilder_partial_part_10.insert_footnote = _api.keywords(_static(DocumentBuilder_partial_part_10, 'insert_footnote'), False, [['footnoteType', 'footnoteText'], ['footnoteType', 'footnoteText', 'referenceMark']])
DocumentBuilder_partial_part_10.insert_html = _api.keywords(_static(DocumentBuilder_partial_part_10, 'insert_html'), False, [['html'], ['html', 'useBuilderFormatting'], ['html', 'options'], ['html', 'options', 'bookmarkNames']])
DocumentBuilder_partial_part_10.insert_hyperlink = _api.keywords(_static(DocumentBuilder_partial_part_10, 'insert_hyperlink'), False, [['displayText', 'urlOrBookmark', 'isBookmark']])
DocumentBuilder_partial_part_10.writeln = _api.keywords(_static(DocumentBuilder_partial_part_10, 'writeln'), False, [['text'], []])
