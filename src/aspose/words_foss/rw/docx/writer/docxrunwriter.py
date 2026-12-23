from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text.controlchar import AnnotationRefChar, ColumnBreakChar, FootnoteContinuationChar, FootnoteRefChar, FootnoteSeparatorChar, LeftToRightEmbedding, LeftToRightOverride, LineBreakChar, NonBreakingHyphenChar, OptionalHyphenChar, PageBreakChar, ParagraphBreakChar, PictureChar, PopDirectionalFormatting, RightToLeftEmbedding, RightToLeftOverride, SpaceChar, TabChar
from aspose.words_foss.model.formatting.fontattr import RsidR, RsidRPr, Ruby
from aspose.words_foss.rw.nrx.writer.nrxrunwriter import NrxRunWriter
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import bidicontrolcharutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.rw.docx.writer.docxrunprwriter import DocxRunPrWriter
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.model.nrx import nrxrunenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    bidicontrolcharutil = _lazy_import(globals(), 'bidicontrolcharutil', 'aspose.foundation.bidi', 'bidicontrolcharutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DocxRunPrWriter = _lazy_import(globals(), 'DocxRunPrWriter', 'aspose.words_foss.rw.docx.writer.docxrunprwriter', 'DocxRunPrWriter')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    LineBreakClear = _lazy_import(globals(), 'LineBreakClear', 'aspose.words_foss.model.text.linebreakclear', 'LineBreakClear')
    nrxrunenum = _lazy_import(globals(), 'nrxrunenum', 'aspose.words_foss.model.nrx', 'nrxrunenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')


def _utf16_units(text: str) -> str:
    """The text as UTF-16 code units, one unit per character, as C# indexes a string."""
    if not text:
        return ""
    data = text.encode("utf-16-le", "surrogatepass")
    return "".join(chr(data[k] | (data[k + 1] << 8)) for k in range(0, len(data), 2))


def _utf16_text(units: str) -> str:
    """The inverse of _utf16_units: a run of code units back to text, surrogate pairs joined."""
    return units.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "surrogatepass")


class DocxRunWriter(NrxRunWriter):
    def __init__(self, writer: DocxDocumentWriterBase) -> None:
        super().__init__()
        self.__writer: DocxDocumentWriterBase = writer
        self.__current_footnote_type: FootnoteType = FootnoteType.Footnote
        self.__run_started_count: int = 0

    @property
    def current_footnote_type(self) -> FootnoteType:
        return self.__current_footnote_type

    @current_footnote_type.setter
    def current_footnote_type(self, value: FootnoteType) -> None:
        self.__current_footnote_type = value

    @property
    def is_run_started(self) -> bool:
        return self.__run_started_count > 0

    def write_bidi_control_char(self, bidiControlChar: str, curParagraph: Paragraph) -> None:
        bidi_control_char_type = f"w:{bidicontrolcharutil.to_type_string(bidiControlChar)}"
        bidi_control_char_direction = bidicontrolcharutil.to_direction_string(bidiControlChar)

        self.__writer.current_builder.write_element_with_attributes_start(
            bidi_control_char_type, "w:val", bidi_control_char_direction)

        # Word closes 'w:dir' and 'w:bdo' elements at the end of paragraph,
        # so we collect it here to use at the end of the current paragraph.
        bidi_control_chars = self.__writer.get_or_create_bi_di_control_char_stack(curParagraph)
        bidi_control_chars.append(bidi_control_char_type)

    def write_br(self, br: str, lineBreakClear: LineBreakClear) -> None:
        clear = None

        # WORDSNET-28089 MS Word writes the 'clear' attribute for each break type: do the same in Aspose.Words.
        if lineBreakClear != LineBreakClear.None_:
            clear = nrxrunenum.line_break_clear_to_xml(lineBreakClear)

        if br == LineBreakChar and lineBreakClear == LineBreakClear.None_:
            self.__writer.current_builder.write_empty_element("w:br")
        else:
            self.__writer.current_builder.write_element_with_attributes(
                "w:br",
                "w:type", nrxrunenum.break_to_xml(br, True),
                "w:clear", clear)

    def write_footnote_ref(self) -> None:
        elem_name = ("w:footnoteRef"
                     if self.__current_footnote_type == FootnoteType.Footnote
                     else "w:endnoteRef")
        self.__writer.current_builder.write_empty_element(elem_name)

    def write_inline(self, inline: Inline) -> None:
        text = _utf16_units(inline.get_text())

        if inline.run_pr.contains(Ruby):
            self.write_ruby(self.__writer, inline)
            return

        # We are not writing runs which do not have text, even if they exist in the model.
        # That is to be consistent with the our reader, which does not read runs with no text to the model.
        if not stringutil.has_chars(text):
            return

        # TestFormFieldOldFormat2.doc contains runs with \x0001 character as text.
        # MS Word writes this runs as the runs with no text, so such runs are skipped here.
        if text[0] == PictureChar:
            return

        # Symbol characters are written each in a separate run with 'w:sym' element.
        if inline.is_write_as_symbol:
            for i in range(len(text)):
                self.write_run_start(inline)
                builder = self.__writer.current_builder

                # WORDSNET-5876 Use NameOther for symbols.
                font_name = inline.run_pr.complex_name_other.resolve(
                    self.__writer.document.get_theme_internal())

                builder.write_element_with_attributes(
                    "w:sym",
                    "w:font", font_name,
                    "w:char", formatterpal.int_to_str_x_4(ord(text[i])))

                self.write_run_end(inline.run_pr)
        else:
            # BiDi control char should be written outside of 'w:r' elements.
            initial_run_started_count = self.__run_started_count
            if not bidicontrolcharutil.is_bidi_control_char_start(text[0]):
                self.write_run_start(inline)

            self.write_run_content(inline)

            # Write the end only when a run was actually started.
            if self.__run_started_count > initial_run_started_count:
                self.write_run_end(inline.run_pr)

    def write_run_content(self, inline: Inline) -> None:
        text = _utf16_units(inline.get_text())
        is_delete_revision = inline.is_delete_revision
        text_start = 0
        builder = self.__writer.current_builder

        for i in range(len(text)):
            ch = text[i]
            if ch == FootnoteRefChar:
                self.write_text(text, text_start, i, is_delete_revision)
                self.write_footnote_ref()
            elif ch == FootnoteSeparatorChar:
                self.write_text(text, text_start, i, is_delete_revision)
                builder.write_empty_element("w:separator")
            elif ch == FootnoteContinuationChar:
                self.write_text(text, text_start, i, is_delete_revision)
                builder.write_empty_element("w:continuationSeparator")
            elif ch == AnnotationRefChar:
                self.write_text(text, text_start, i, is_delete_revision)
                builder.write_empty_element("w:annotationRef")
            elif ch == TabChar:
                self.write_text(text, text_start, i, is_delete_revision)
                self.write_tab()
            elif ch == ParagraphBreakChar:
                self.write_text(text, text_start, i, is_delete_revision)
                builder.write_empty_element("w:cr")
            elif ch in (PageBreakChar, LineBreakChar, ColumnBreakChar):
                self.write_text(text, text_start, i, is_delete_revision)
                self.write_br(ch, inline.run_pr.line_break_clear)
            elif ch == NonBreakingHyphenChar:
                # If the hyphen is not the first char in the run, MS Word breaks the run's text
                # and writes the hyphen in a new 'w:r' element. Do the same.
                self.write_text_and_start_new_run(text, text_start, i, inline)
                builder.write_empty_element("w:noBreakHyphen")
            elif ch == OptionalHyphenChar:
                # Same as above for the soft hyphen.
                self.write_text_and_start_new_run(text, text_start, i, inline)
                builder.write_empty_element("w:softHyphen")
            elif ch in (LeftToRightEmbedding, RightToLeftEmbedding,
                        LeftToRightOverride, RightToLeftOverride):
                self.write_text(text, text_start, i, is_delete_revision)

                # BiDi control chars are written as 'w:dir' or 'w:bdo' outside of any 'w:r' element.
                if i > 0:
                    self.write_run_end(inline.run_pr)

                self.write_bidi_control_char(ch, inline.parent_paragraph)

                # Start new 'w:r' for the rest of the text, if next char is not BiDi again.
                next_index = i + 1
                if (next_index < len(text)
                        and not bidicontrolcharutil.is_bidi_control_char_start(text[next_index])):
                    self.write_run_start(inline)
            elif ch == PopDirectionalFormatting:
                self.write_text_and_start_new_run(text, text_start, i, inline)
                # Write BiDi 'PDF' control char into a separate run as Unicode character.
                self.write_text_and_start_new_run(text, i, i + 1, inline)
            else:
                # Usual text. Continue to skip setting text_start.
                continue

            text_start = i + 1

        # Write rest of the text.
        self.write_text(text, text_start, len(text), is_delete_revision)

    def write_run_end(self, runPr: RunPr) -> None:
        if not self.is_run_started:
            return

        builder = self.__writer.current_builder

        builder.end_element()  # w:r

        if runPr.has_delete_revision:
            builder.write_revision_end()

        if runPr.has_insert_revision:
            builder.write_revision_end()

        if runPr.has_move_from_revision:
            builder.write_revision_end()

        if runPr.has_move_to_revision:
            builder.write_revision_end()

        self.__run_started_count -= 1

    @overload
    def write_run_start(self, inline: Inline, /) -> None: ...
    @overload
    def write_run_start(self, runPr: RunPr, attrSource: IRunAttrSource, isWriteRsid: bool, /) -> None: ...
    def write_run_start(self, inline: Inline | RunPr, attrSource: IRunAttrSource = ..., isWriteRsid: bool = ..., /) -> None:
        if attrSource is ...:
            # WriteRunStart(Inline inline) is WriteRunStart(inline.RunPr, inline, true).
            run_pr = inline.run_pr
            attr_source = inline
            is_write_rsid = True
        else:
            run_pr = inline
            attr_source = attrSource
            is_write_rsid = isWriteRsid

        self.__run_started_count += 1

        builder = self.__writer.current_builder

        if run_pr.has_insert_revision:
            builder.write_revision_start(run_pr.insert_revision, self.__writer.get_next_annotation_id())

        if run_pr.has_delete_revision:
            builder.write_revision_start(run_pr.delete_revision, self.__writer.get_next_annotation_id())

        if run_pr.has_move_from_revision:
            builder.write_revision_start(run_pr.move_from_revision, self.__writer.get_next_annotation_id())

        if run_pr.has_move_to_revision:
            builder.write_revision_start(run_pr.move_to_revision, self.__writer.get_next_annotation_id())

        builder.start_element("m:r" if builder.is_in_math else "w:r")

        if is_write_rsid:
            builder.write_attribute(
                "w:rsidRPr", nrxxmlutil.int_to_hex(run_pr.get_direct_attr(RsidRPr)))

            if run_pr.contains_key(RsidR):
                rsid_r = nrxxmlutil.int_to_hex(run_pr.get_direct_attr(RsidR))

                # Actually, we must compare with parent paragraph's rsidRDefault here.
                # But I have not found rsidRDefault among paragraph attributes.
                if rsid_r != builder.rsid_r:
                    builder.write_attribute("w:rsidR", rsid_r)

        DocxRunPrWriter.instance().write_for_nodes(run_pr, attr_source, False, self.__writer)

    def write_tab(self) -> None:
        # Example:
        #   <w:tab wx:wTab="1080" wx:tlc="none" wx:cTlc="17" />
        self.__writer.current_builder.write_empty_element("w:tab")

    def write_text(self, text: str, fromIndex: int, toIndex: int, isDeletion: bool) -> None:
        if fromIndex >= toIndex:
            return

        builder = self.__writer.current_builder

        # Check if this text is actually a field code text.
        if self.__writer.is_inside_field_code:
            element_name = "w:delInstrText" if isDeletion else "w:instrText"
        else:
            if isDeletion and not builder.is_in_math:  # MS Word does not write w:delText for deleted math runs
                element_name = "w:delText"
            else:
                element_name = "m:t" if builder.is_in_math else "w:t"

        builder.start_element(element_name)

        if text[fromIndex] == SpaceChar or text[toIndex - 1] == SpaceChar:
            builder.write_attribute_string("xml:space", "preserve")

        builder.write_string(_utf16_text(text[fromIndex:toIndex]))

        builder.end_element()

    def write_text_and_start_new_run(self, text: str, fromIndex: int, toIndex: int, inline: Inline) -> None:
        # Flush text.
        self.write_text(text, fromIndex, toIndex, inline.is_delete_revision)

        # If we at the start of run already or at the end of text, it is not necessary to start new run.
        if toIndex == 0 or toIndex >= len(text):
            return

        self.write_run_end(inline.run_pr)
        self.write_run_start(inline)