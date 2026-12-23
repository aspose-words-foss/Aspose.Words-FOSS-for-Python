from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnoteposition import FootnotePosition
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.nrx import nrxsectenum
    from aspose.words_foss.model.formatting import sectattr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnotePosition = _lazy_import(globals(), 'FootnotePosition', 'aspose.words_foss.model.footnotes.footnoteposition', 'FootnotePosition')
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    nrxsectenum = _lazy_import(globals(), 'nrxsectenum', 'aspose.words_foss.rw.nrx', 'nrxsectenum')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')


class NrxFootnotesWriter:
    def __init__(self, footnoteType: FootnoteType, hasFootnotes: bool, writer: INrxWriterContext) -> None:
        self.__pos_key: int = 0
        self.__num_fmt_key: int = 0
        self.__num_start_key: int = 0
        self.__num_restart_key: int = 0
        self.__separator: FootnoteSeparator | None = None
        self.__continuation: FootnoteSeparator | None = None
        self.__continuation_notice: FootnoteSeparator | None = None
        self.__footnote_type: FootnoteType = footnoteType
        self.__has_footnotes: bool = hasFootnotes
        self.__writer: INrxWriterContext = writer

    def get_position_value_for_xml(self, attrs: AttrCollection) -> str:
        if self.is_endnote:
            return nrxsectenum.endnote_position_to_xml(
                EndnotePosition(attrs.get_direct_attr(self.__pos_key)), self.__writer.is_docx)
        return nrxsectenum.footnote_position_to_xml(
            FootnotePosition(attrs.get_direct_attr(self.__pos_key)), self.__writer.is_docx)

    @property
    def has_footnotes(self) -> bool:
        return self.__has_footnotes

    def has_options_to_write(self, attrs: AttrCollection) -> bool:
        return (self.__separator is not None
                or self.__continuation is not None
                or self.__continuation_notice is not None
                or (not attrs.is_default_value(self.__pos_key)
                    and stringutil.has_chars(self.get_position_value_for_xml(attrs)))
                or not attrs.is_default_value(self.__num_fmt_key)
                or not attrs.is_default_value(self.__num_start_key)
                or not attrs.is_default_value(self.__num_restart_key))

    @property
    def is_endnote(self) -> bool:
        return self.__footnote_type == FootnoteType.Endnote

    def number_style_to_xml(self, value: NumberStyle) -> str:
        raise NotImplementedError

    def prepare_option_keys(self) -> None:
        key_delta = sectattr.EndnoteKeyDelta if self.is_endnote else 0
        self.__pos_key = sectattr.FootnoteLocation + key_delta
        self.__num_fmt_key = sectattr.FootnoteNumberStyle + key_delta
        self.__num_start_key = sectattr.FootnoteStartNumber + key_delta
        self.__num_restart_key = sectattr.FootnoteNumberingRule + key_delta

    def prepare_separators(self, writeSeparators: bool) -> None:
        self.__separator = None
        self.__continuation = None
        self.__continuation_notice = None
        if writeSeparators and self.__has_footnotes:
            separators = self.__writer.document.footnote_separators
            self.__separator = separators[
                FootnoteSeparatorType.EndnoteSeparator if self.is_endnote
                else FootnoteSeparatorType.FootnoteSeparator]
            self.__continuation = separators[
                FootnoteSeparatorType.EndnoteContinuationSeparator if self.is_endnote
                else FootnoteSeparatorType.FootnoteContinuationSeparator]
            self.__continuation_notice = separators[
                FootnoteSeparatorType.EndnoteContinuationNotice if self.is_endnote
                else FootnoteSeparatorType.FootnoteContinuationNotice]

    def write_footnote_pr(self, attrs: AttrCollection, writeSeparators: bool) -> None:
        self.prepare_option_keys()
        self.prepare_separators(writeSeparators)

        if self.has_options_to_write(attrs):
            self.write_footnote_pr_element(attrs)

    def write_footnote_pr_element(self, attrs: AttrCollection) -> None:
        # Generate start element
        builder = self.__writer.builder
        builder.start_element("w:endnotePr" if self.is_endnote else "w:footnotePr")

        # Write options if needed
        if not attrs.is_default_value(self.__pos_key):
            builder.write_val("w:pos", self.get_position_value_for_xml(attrs))
        if not attrs.is_default_value(self.__num_fmt_key):
            builder.write_val(
                "w:numFmt",
                self.number_style_to_xml(NumberStyle(attrs.get_direct_attr(self.__num_fmt_key))))
        if not attrs.is_default_value(self.__num_start_key):
            builder.write_val("w:numStart", int(attrs.get_direct_attr(self.__num_start_key)))
        if not attrs.is_default_value(self.__num_restart_key):
            builder.write_val(
                "w:numRestart",
                nrxsectenum.note_numbering_rule_to_xml(
                    FootnoteNumberingRule(attrs.get_direct_attr(self.__num_restart_key)),
                    self.__writer.is_docx))

        # Write separators
        self.write_separator(self.__separator)
        self.write_separator(self.__continuation)
        self.write_separator(self.__continuation_notice)

        # Write end element
        builder.end_element()

    def write_separator(self, separator: FootnoteSeparator) -> None:
        raise NotImplementedError