from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.txt.reader.paragraphreader import txtnumberingdetector
    from dotnet.encoding import StreamReader
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.progress.loadingprogressprocessor import LoadingProgressProcessor
    from aspose.words_foss.model.loading.txtleadingspacesoptions import TxtLeadingSpacesOptions
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtline import TxtLine
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtlinetype import TxtLineType
    from aspose.words_foss.model.loading.txtloadoptions import TxtLoadOptions
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtnumbering import TxtNumbering
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.txtnumberingstyle import TxtNumberingStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraph import TxtParagraph
    from aspose.words_foss.model.loading.txttrailingspacesoptions import TxtTrailingSpacesOptions
else:
    txtnumberingdetector = _lazy_import(globals(), 'txtnumberingdetector', 'aspose.words_foss.rw.txt.reader.paragraphreader', 'txtnumberingdetector')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    TxtLeadingSpacesOptions = _lazy_import(globals(), 'TxtLeadingSpacesOptions', 'aspose.words_foss.model.loading.txtleadingspacesoptions', 'TxtLeadingSpacesOptions')
    TxtLine = _lazy_import(globals(), 'TxtLine', 'aspose.words_foss.rw.txt.reader.paragraphreader.txtline', 'TxtLine')
    TxtLineType = _lazy_import(globals(), 'TxtLineType', 'aspose.words_foss.rw.txt.reader.paragraphreader.txtlinetype', 'TxtLineType')
    TxtLoadOptions = _lazy_import(globals(), 'TxtLoadOptions', 'aspose.words_foss.model.loading.txtloadoptions', 'TxtLoadOptions')
    TxtParagraph = _lazy_import(globals(), 'TxtParagraph', 'aspose.words_foss.rw.txt.reader.paragraphreader.txtparagraph', 'TxtParagraph')
    TxtTrailingSpacesOptions = _lazy_import(globals(), 'TxtTrailingSpacesOptions', 'aspose.words_foss.model.loading.txttrailingspacesoptions', 'TxtTrailingSpacesOptions')


class TxtParagraphReader:
    __tab_size: int = 4

    @overload
    def __init__(self, streamReader: StreamReader, loadOptions: TxtLoadOptions, /) -> None: ...
    @overload
    def __init__(self, streamReader: StreamReader, /) -> None: ...
    def __init__(self, streamReader: StreamReader, loadOptions: TxtLoadOptions = ..., /) -> None:
        if loadOptions is ...:
            loadOptions = TxtLoadOptions()
        if streamReader is None:
            raise ArgumentNullException("streamReader")
        self.__stream_reader: StreamReader = streamReader
        self.__paragraphs: list[TxtParagraph] = []
        self.__numbered_paragraphs: dict[TxtNumberingStyle, list[TxtParagraph]] = {}
        self.__load_options: TxtLoadOptions = loadOptions

    def __numbered_list(self, style: TxtNumberingStyle) -> list[TxtParagraph] | None:
        # A Dictionary rejects a null key, as TryGetValue and Add do in .NET.
        if style is None:
            raise ArgumentNullException("key")
        return self.__numbered_paragraphs.get(style)

    def create_new_paragraph(self, txtLine: TxtLine) -> None:
        paragraph = TxtParagraph()

        paragraph.first_line_indent = txtLine.left_indent
        paragraph.append_text(txtLine.text)
        paragraph.numbering = txtLine.numbering
        paragraph.is_new_section_requested = txtLine.is_new_section_requested
        self.__paragraphs.append(paragraph)

        # WORDSNET-28110 Keep numbered paragraphs in a Dictionary
        # to provide quick access to its properties.
        if txtLine.numbering is not None:
            style = txtLine.numbering.numbering_style
            numbered_paragraphs = self.__numbered_list(style)
            if numbered_paragraphs is None:
                numbered_paragraphs = []
                self.__numbered_paragraphs[style] = numbered_paragraphs
            numbered_paragraphs.append(paragraph)

    def detect_numbering(self, text: str, leftIndent: int) -> TxtNumbering:
        numbering = txtnumberingdetector.detect(text, self.__load_options)
        if numbering is None:
            return None

        numbering.number_position = leftIndent
        numbering.parent_numbering_paragraph = self.find_parent_numbering_paragraph(numbering)
        numbering.prev_numbering_paragraph = self.find_previous_numbering_paragraph(
            numbering, numbering.parent_numbering_paragraph)
        # A correct numbering should be sibling, first or child.
        if ((numbering.prev_numbering_paragraph is None) and (not numbering.is_start_numbering())
                and (numbering.parent_numbering_paragraph is None)):
            return None

        return numbering

    def find_parent_numbering_paragraph(self, numbering: TxtNumbering) -> TxtParagraph:
        # WORDSNET-28110 Cached numbered paragraphs.
        numbered_paragraphs = self.__numbered_list(numbering.numbering_style)
        if numbered_paragraphs is None:
            return None

        if len(numbered_paragraphs) == 0:
            return None

        last_numbered_paragraph = numbered_paragraphs[len(numbered_paragraphs) - 1]
        if (last_numbered_paragraph is not None) and numbering.is_first_child_for(
                last_numbered_paragraph.numbering):
            return last_numbered_paragraph
        return None

    def find_previous_numbering_paragraph(self, numbering: TxtNumbering,
                                          parentParagraph: TxtParagraph) -> TxtParagraph:
        # WORDSNET-28110 Cached numbered paragraphs.
        numbered_paragraphs = self.__numbered_list(numbering.numbering_style)
        if numbered_paragraphs is None:
            return None

        prev_paragraph = None
        for i in range(len(numbered_paragraphs) - 1, -1, -1):
            p = numbered_paragraphs[i]

            # WORDSNET-10456 Txt to Pdf/Doc/Docx/Txt convesion issue with number text
            # For nested numbering case: there is no need to move higher than parent paragraph
            if parentParagraph is p:
                break

            if (p.numbering is not None) and p.numbering.is_prev_sibling_for(numbering):
                if p.numbering.numbering_style.is_bullet and (
                        p.numbering.number_position == numbering.number_position):
                    return p

                if p.numbering.numbering_style.is_set and (
                        (prev_paragraph is None)
                        or (abs(p.numbering.number_position - numbering.number_position)
                            < abs(prev_paragraph.numbering.number_position - numbering.number_position))):
                    prev_paragraph = p

            # WORDSNET-10456 Txt to Pdf/Doc/Docx/Txt convesion issue with number text
            # For common numbering case: there is no need to move higher than start numbering
            if ((parentParagraph is None) and (p.numbering is not None)
                    and (p.numbering.parent_numbering_paragraph is None)
                    and p.numbering.is_start_numbering()):
                break

        return prev_paragraph

    @staticmethod
    def get_left_indent(line: str) -> int:
        left_indent = 0
        index = 0
        white_char = True
        while white_char and (index < len(line)):
            if line[index] == ' ':
                left_indent += 1
            elif line[index] == '\t':
                left_indent += TxtParagraphReader.__tab_size
            else:
                white_char = False
            index += 1
        return left_indent

    @staticmethod
    def is_delimiter_line(textLine: str) -> bool:
        delimiter_line_min_length = 5

        if not ((len(textLine) >= delimiter_line_min_length)
                and ((textLine[0] == '*') or (textLine[0] == '-')
                     or (textLine[0] == '=') or (textLine[0] == '~'))):
            return False

        for c in textLine:
            if c != textLine[0]:
                return False

        return True

    @staticmethod
    def process_form_feed_character(textLine: str, txtLine: TxtLine) -> None:
        if (len(textLine) != 0) and (textLine[len(textLine) - 1] == '\x0c'):
            txtLine.is_new_section_requested = True

    @overload
    def read(self) -> list[TxtParagraph]: ...
    @overload
    def read(self, progressProcessor: LoadingProgressProcessor, /) -> list[TxtParagraph]: ...
    def read(self, progressProcessor: LoadingProgressProcessor = ..., /) -> list[TxtParagraph]:
        if progressProcessor is ...:
            progressProcessor = None

        self.__paragraphs = []
        txt_line = self.read_line(progressProcessor)
        while txt_line.line_type != TxtLineType.Eof:
            if txt_line.line_type in (TxtLineType.TextLine,
                                      TxtLineType.DelimiterLine,
                                      TxtLineType.EmptyLine,
                                      TxtLineType.NumberingLine):
                self.create_new_paragraph(txt_line)
            else:
                raise ArgumentOutOfRangeException()

            txt_line = self.read_line(progressProcessor)

        paragraphs = list(self.__paragraphs)
        return paragraphs

    def read_line(self, progressProcessor: LoadingProgressProcessor) -> TxtLine:
        trailing_spaces_option = self.__load_options.trailing_spaces_options
        leading_spaces_option = self.__load_options.leading_spaces_options

        text_line = self.__stream_reader.read_line()

        # WORDSNET-22891 Implemented TXT loading progress notification.
        if progressProcessor is not None:
            progressProcessor.execute(self.__stream_reader.base_stream)

        if text_line is None:
            return TxtLine(TxtLineType.Eof)

        if trailing_spaces_option == TxtTrailingSpacesOptions.Trim:
            text_line = text_line.rstrip(' ')

        if leading_spaces_option == TxtLeadingSpacesOptions.Trim:
            text_line = text_line.lstrip(' ')

        text = text_line.strip(' ')
        if text == "":
            new_line = TxtLine(TxtLineType.EmptyLine)
            self.process_form_feed_character(text_line, new_line)
            return new_line

        line_type = TxtLineType.TextLine
        numbering = None
        if self.is_delimiter_line(text):
            line_type = TxtLineType.DelimiterLine
        left_indent = self.get_left_indent(text_line)

        if (leading_spaces_option == TxtLeadingSpacesOptions.Preserve) and (left_indent > 0):
            # In this case we are forced to preserve leading spaces, which will not be converted to
            # LeftIndent, and DetectNumbering will not be performed. Just leave this textLine untouched.
            text = text_line
            left_indent = 0
        else:
            text = text_line.lstrip(' ')
            if line_type != TxtLineType.DelimiterLine:
                numbering = self.detect_numbering(text, left_indent)
                if numbering is not None:
                    line_type = TxtLineType.NumberingLine
                    # remove numbers from text
                    text_pos = len(numbering.text)
                    while (text_pos < len(text)) and (text[text_pos] == ' '):
                        text_pos += 1
                    text = text[text_pos:]
                    left_indent += text_pos

        txt_line = TxtLine(text, left_indent, line_type)
        self.process_form_feed_character(text_line, txt_line)

        txt_line.numbering = numbering
        return txt_line