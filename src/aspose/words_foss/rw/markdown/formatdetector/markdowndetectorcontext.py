from __future__ import annotations

import unicodedata
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common.customtextreader import CustomTextReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
    from dotnet.encoding import streams
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType
    from aspose.words_foss.rw.txt.reader.txtformatdetector import TxtFormatDetector
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    MarkdownFeatureType = _lazy_import(globals(), 'MarkdownFeatureType', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype', 'MarkdownFeatureType')
    TxtFormatDetector = _lazy_import(globals(), 'TxtFormatDetector', 'aspose.words_foss.rw.txt.reader.txtformatdetector', 'TxtFormatDetector')


class MarkdownDetectorContext:
    __max_chars_to_read: int = 1024
    __max_sentence_length: int = 160

    def __init__(self, reader: CustomTextReader) -> None:
        self.__reader: CustomTextReader = reader
        self.__prev_line: str = None
        self.__line: str = None
        self.__cur_line_detected_features: HashSetGeneric[MarkdownFeatureType] = None
        self.__prev_line_detected_features: HashSetGeneric[MarkdownFeatureType] = None
        self.__non_printable_chars_count: int = 0
        self.__cur_sentence_length: int = 0
        self.__sentences_with_exceeded_length_total_length: int = 0

    @overload
    @staticmethod
    def can_break_paragraph(featureTypes: HashSetGeneric[MarkdownFeatureType], /) -> bool: ...
    @overload
    @staticmethod
    def can_break_paragraph(type: MarkdownFeatureType, /) -> bool: ...
    @staticmethod
    def can_break_paragraph(featureTypes: HashSetGeneric[MarkdownFeatureType] | MarkdownFeatureType, /) -> bool:
        if isinstance(featureTypes, MarkdownFeatureType):
            return featureTypes == MarkdownFeatureType.Heading or featureTypes == MarkdownFeatureType.HorizontalRule
        for feature_type in featureTypes:
            if MarkdownDetectorContext.can_break_paragraph(feature_type):
                return True
        return False

    @property
    def can_read(self) -> bool:
        if self.__reader.total_chars_read >= self.__max_chars_to_read:
            return False

        if not self.__reader.has_chars:
            # The reader has no more characters: either the stream has no more bytes,
            # or the read limit is reached. Reset the read limit and try again.
            self.__reader.reset_read_limit()
            if not self.__reader.has_chars:
                return False

        return True

    @property
    def cur_line_detected_features(self) -> HashSetGeneric[MarkdownFeatureType]:
        return self.__cur_line_detected_features

    @property
    def encoding(self) -> Encoding:
        return self.__reader.encoding

    @property
    def end_of_file(self) -> bool:
        return not self.__reader.has_chars

    @property
    def is_end_of_sentence(self) -> bool:
        cur_char = self.__reader.cur_char
        if cur_char != '.' and cur_char != '!' and cur_char != '?':
            return False

        next_char = self.__reader.next_char
        if next_char == '\0' and self.can_read:
            next_char = self.__reader.read_char()
            self.__reader.step_back()

        # char.IsWhiteSpace: U+0009-U+000D, U+0085, and the Zs, Zl and Zp categories.
        return (
            next_char == '\0'
            or next_char in '\t\n\x0b\x0c\r\x85'
            or unicodedata.category(next_char) in ('Zs', 'Zl', 'Zp')
        )

    @property
    def is_prev_line_blank(self) -> bool:
        return stringutil.contains_only_whitespaces(self.__prev_line)

    @property
    def is_prev_para_broken(self) -> bool:
        return self.is_prev_line_blank or self.can_break_paragraph(self.__prev_line_detected_features)

    @property
    def length(self) -> int:
        # WORDSNET-18865 Limit total length with maximum allowed number of characters to read.
        return min(streams.length(self.__reader.stream), self.__max_chars_to_read)

    @property
    def line(self) -> str:
        return self.__line

    @property
    def long_sentences_total_length(self) -> int:
        sentences_with_exceeded_length_total_length = self.__sentences_with_exceeded_length_total_length
        if self.__cur_sentence_length > self.__max_sentence_length:
            sentences_with_exceeded_length_total_length += self.__cur_sentence_length

        return sentences_with_exceeded_length_total_length

    @property
    def non_printable_chars_count(self) -> int:
        return self.__non_printable_chars_count

    @property
    def prev_line_detected_features(self) -> HashSetGeneric[MarkdownFeatureType]:
        return self.__prev_line_detected_features

    def read(self, c: str) -> None:
        if self.can_read:
            cur_char = self.__reader.read_char()
            if c != cur_char:
                self.__reader.step_back()

    def read_line(self) -> bool:
        self.__prev_line = self.__line
        self.__prev_line_detected_features = self.__cur_line_detected_features
        self.__cur_line_detected_features = HashSetGeneric()

        sb = StringBuilder()

        while self.can_read:
            c = self.__reader.read_char()

            # WORDSNET-28614 Account sentences length.
            if self.is_end_of_sentence:
                if self.__cur_sentence_length > self.__max_sentence_length:
                    self.__sentences_with_exceeded_length_total_length += self.__cur_sentence_length
                self.__cur_sentence_length = 0
            else:
                self.__cur_sentence_length += 1

            if TxtFormatDetector.is_control_char(c) and not TxtFormatDetector.is_allowed_control_char(c, self.encoding.code_page):
                self.__non_printable_chars_count += 1

            if c == controlchar.ParagraphBreakChar:
                # Normalize input - use \n for end of line instead of \r\n.
                sb.append(controlchar.LineFeedChar)
                # Skip \n that follows just after \r.
                self.read(controlchar.LineFeedChar)

                self.__line = sb.to_string()
                return True
            elif c == controlchar.LineFeedChar:
                sb.append(controlchar.LineFeedChar)
                self.__line = sb.to_string()
                return True
            elif c == controlchar.TabChar:
                # Expand tabs to detect markdown blocks, such as InlineCode.
                sb.append(' ' * markdownutil.TabSize)
            else:
                sb.append(c)

        self.__line = sb.to_string()

        return len(self.__line) > 0

    def to_string(self) -> str:
        return self.line

    def __str__(self) -> str:
        return self.to_string()