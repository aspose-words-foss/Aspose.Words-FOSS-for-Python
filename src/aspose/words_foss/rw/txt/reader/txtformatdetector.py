from __future__ import annotations
import unicodedata
from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.bidi import characterclassifier
    from aspose.foundation.charset import codepage
    from aspose.foundation.common.customtextreader import CustomTextReader
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    characterclassifier = _lazy_import(globals(), 'characterclassifier', 'aspose.foundation.bidi', 'characterclassifier')
    codepage = _lazy_import(globals(), 'codepage', 'aspose.foundation.charset', 'codepage')
    FileFormatInfo = _lazy_import(globals(), 'FileFormatInfo', 'aspose.words_foss.model.document.fileformatinfo', 'FileFormatInfo')


class TxtFormatDetector:
    __next_line_char: str = "\x85"
    __zero_char: str = "\x00"

    def __init__(self, textReader: CustomTextReader) -> None:
        self.__text_reader: CustomTextReader = textReader

    @overload
    @staticmethod
    def detect(streamReader: CustomTextReader, /) -> FileFormatInfo: ...
    @overload
    @staticmethod
    def detect(self) -> FileFormatInfo: ...
    @staticmethod
    def detect(streamReader: CustomTextReader = ..., /) -> FileFormatInfo:
        detector = TxtFormatDetector(streamReader)
        text_reader = detector.__text_reader

        total_chars_count = 0
        lines_count = 0
        words_count = 0
        words_length = 0
        letter_and_digit_count = 0
        current_word_length = 0
        non_printable_char_count = 0
        max_sequence_zero_count = 0
        current_sequence_zero_count = 0
        has_rtl_script = False

        while text_reader.has_chars:
            ch = text_reader.read_char()
            if characterclassifier.is_rtl_script(ch):
                has_rtl_script = True

            if TxtFormatDetector.is_control_char(ch) and not TxtFormatDetector.is_allowed_control_char(
                ch, text_reader.encoding.code_page
            ):
                non_printable_char_count += 1

            if TxtFormatDetector.is_zero_char(ch):
                current_sequence_zero_count += 1
                if current_sequence_zero_count > max_sequence_zero_count:
                    max_sequence_zero_count = current_sequence_zero_count
            else:
                current_sequence_zero_count = 0

            total_chars_count += 1
            if TxtFormatDetector.is_word_delimeter_char(ch):
                if current_word_length != 0:
                    words_count += 1
                    words_length += current_word_length
                    current_word_length = 0
                if TxtFormatDetector.is_next_line_char(ch):
                    lines_count += 1
            else:
                current_word_length += 1
                if ch.isalpha() or unicodedata.category(ch) == "Nd":
                    letter_and_digit_count += 1

        if current_word_length != 0:
            words_count += 1
            words_length += current_word_length

        txt_confidence = 0

        # checks letters ratio
        letters_ratio_weight = 2
        legal_letters_ratio = 0.3
        if total_chars_count > 0 and (letter_and_digit_count / total_chars_count >= legal_letters_ratio):
            # WORDSNET-7000 UnsupportedFileFormatException occurs when loading a TEXT file into DOM.
            # The problem occurs because of too strong criteria for text files detecting.
            # This criterion is weightier now and all criteria are weaker.
            txt_confidence += letters_ratio_weight

        # checks average line length
        legal_line_max_length = 200
        if lines_count > 0 and (total_chars_count // lines_count < legal_line_max_length):
            txt_confidence += 1

        # the longest English word, that appears in a major dictionary, consist of 45 characters
        # Let's use this criterion and round it to 50.
        legal_word_max_length = 50
        # checks average word size
        if words_count > 0:
            avg_word_length = words_length // words_count
            if avg_word_length < legal_word_max_length:
                txt_confidence += 1
            else:
                # WORDSNET-26228 Decrease confidence on bad words length.
                # WORDSNET-26255 Introduce weight for long strings.
                txt_confidence -= avg_word_length // legal_word_max_length
        else:
            txt_confidence -= 1

        # Maximum number of sequence zero character.
        legal_sequence_zero_count = 2
        if max_sequence_zero_count > legal_sequence_zero_count:
            txt_confidence -= 2

        # WORDSNET-7574 Incorrect encoding is used while loading TXT file.
        # Allow several non-printable characters in a text. (Let's believe that they are erroneous characters).
        # WORDSNET-13777 Wrong detection of text file that contains non-printable characters.
        non_printable_char_max_count = 2
        if non_printable_char_count > non_printable_char_max_count:
            txt_confidence -= (100 * non_printable_char_count) // total_chars_count
        else:
            txt_confidence += 1

        if txt_confidence >= 2:
            file_format_info = FileFormatInfo()
            file_format_info.set_load_format(LoadFormat.Text)
            file_format_info.set_encoding(text_reader.encoding)
            file_format_info.has_rtl_script = has_rtl_script
            return file_format_info

        return None

    @staticmethod
    def is_allowed_control_char(c: str, codePage: int) -> bool:
        if c in (
            TxtFormatDetector.__zero_char,
            controlchar.TabChar,
            controlchar.LineFeedChar,
            controlchar.ParagraphBreakChar,
            TxtFormatDetector.__next_line_char,
            controlchar.PageBreakChar,
            controlchar.CellChar,
            controlchar.LineBreakChar,
        ):
            return True
        # WORDSNET-23607 Allow 0x80 control char for Shift JIS encoding.
        if c == "\x80":
            return codePage == codepage.WindowsJapaneseShiftJis
        return False

    @staticmethod
    def is_control_char(c: str) -> bool:
        return (c <= "\x1f") or (c == "\x7f") or ("\x80" <= c <= "\x9f")

    @staticmethod
    def is_next_line_char(c: str) -> bool:
        return (c == controlchar.LineFeedChar) or (c == TxtFormatDetector.__next_line_char)

    @staticmethod
    def is_word_delimeter_char(ch: str) -> bool:
        # char.IsWhiteSpace: Zs, Zl and Zp, U+0009-U+000D and U+0085.
        # Python's isspace also takes U+001C-U+001F, which .NET does not.
        is_white_space = ch.isspace() and not ("\x1c" <= ch <= "\x1f")
        return (
            is_white_space
            or TxtFormatDetector.is_next_line_char(ch)
            or ch == ","
            or ch == ";"
            or ch == "|"
            or ch == controlchar.PageBreakChar
            or ch == controlchar.CellChar
        )

    @staticmethod
    def is_zero_char(c: str) -> bool:
        return c == TxtFormatDetector.__zero_char