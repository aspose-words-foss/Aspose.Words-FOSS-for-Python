from __future__ import annotations

import math
from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.common.customtextreader import CustomTextReader
    from dotnet.encoding import Encoding
    from aspose.words_foss.rw.markdown.formatdetector.emphasisdetector import EmphasisDetector
    from aspose.words_foss.rw.markdown.formatdetector.fencedcodedetector import FencedCodeDetector
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.rw.markdown.formatdetector.headingdetector import HeadingDetector
    from aspose.words_foss.rw.markdown.formatdetector.horizontalruledetector import HorizontalRuleDetector
    from aspose.words_foss.rw.markdown.formatdetector.linkdetector import LinkDetector
    from aspose.words_foss.rw.markdown.formatdetector.listdetector import ListDetector
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorbase import MarkdownDetectorBase
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.quotedetector import QuoteDetector
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    EmphasisDetector = _lazy_import(globals(), 'EmphasisDetector', 'aspose.words_foss.rw.markdown.formatdetector.emphasisdetector', 'EmphasisDetector')
    FencedCodeDetector = _lazy_import(globals(), 'FencedCodeDetector', 'aspose.words_foss.rw.markdown.formatdetector.fencedcodedetector', 'FencedCodeDetector')
    FileFormatInfo = _lazy_import(globals(), 'FileFormatInfo', 'aspose.words_foss.model.document.fileformatinfo', 'FileFormatInfo')
    HeadingDetector = _lazy_import(globals(), 'HeadingDetector', 'aspose.words_foss.rw.markdown.formatdetector.headingdetector', 'HeadingDetector')
    HorizontalRuleDetector = _lazy_import(globals(), 'HorizontalRuleDetector', 'aspose.words_foss.rw.markdown.formatdetector.horizontalruledetector', 'HorizontalRuleDetector')
    LinkDetector = _lazy_import(globals(), 'LinkDetector', 'aspose.words_foss.rw.markdown.formatdetector.linkdetector', 'LinkDetector')
    ListDetector = _lazy_import(globals(), 'ListDetector', 'aspose.words_foss.rw.markdown.formatdetector.listdetector', 'ListDetector')
    MarkdownDetectorContext = _lazy_import(globals(), 'MarkdownDetectorContext', 'aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext', 'MarkdownDetectorContext')
    QuoteDetector = _lazy_import(globals(), 'QuoteDetector', 'aspose.words_foss.rw.markdown.formatdetector.quotedetector', 'QuoteDetector')


class MarkdownFormatDetector:
    __non_printable_chars_ratio: float = 0.01
    __long_sentences_ratio: float = 0.9
    __total_features_weight: int = 12
    __total_features_count: int = 2

    def __init__(self, textReader: CustomTextReader) -> None:
        self.__context: MarkdownDetectorContext = MarkdownDetectorContext(textReader)
        # The order of the detectors is important.
        self.__markdown_detectors: list[MarkdownDetectorBase] = [
            QuoteDetector(),
            HeadingDetector(),
            HorizontalRuleDetector(),
            ListDetector(),
            FencedCodeDetector(),
            LinkDetector(),
            EmphasisDetector(),
        ]

    @overload
    @staticmethod
    def detect(textReader: CustomTextReader, /) -> FileFormatInfo: ...
    @overload
    @staticmethod
    def detect(self) -> FileFormatInfo: ...
    @staticmethod
    def detect(textReader: CustomTextReader = ..., /) -> FileFormatInfo:
        file_name = getattr(textReader.stream, "name", None)
        if isinstance(file_name, str) and stringutil.has_chars(file_name):
            extension = MarkdownFormatDetector.__get_extension(file_name)
            if fileformatcore.from_ext(extension) == FileFormat.Markdown:
                return MarkdownFormatDetector.get_markdown_file_format(textReader.encoding)

        return MarkdownFormatDetector(textReader).__detect_instance()

    @staticmethod
    def __get_extension(path: str) -> str:
        # Path.GetExtension: the text from the last dot, unless a separator comes first.
        for index in range(len(path) - 1, -1, -1):
            char = path[index]
            if char == ".":
                return path[index:]
            if char == "/":
                break
        return ""

    @staticmethod
    def __ratio(part: int, whole: int) -> float:
        # C# divides as doubles: a zero whole gives infinity or NaN, not an exception.
        if whole != 0:
            return float(part) / float(whole)
        if part == 0:
            return math.nan
        return math.inf if part > 0 else -math.inf

    def __detect_instance(self) -> FileFormatInfo | None:
        total_weight = 0
        total_count = 0

        while self.__context.read_line():
            length = self.__context.length
            # The Markdown format is a text file, so let's limit a number of allowed non-printable characters in it.
            if self.__ratio(self.__context.non_printable_chars_count, length) > self.__non_printable_chars_ratio:
                return None

            # WORDSNET-28614 Consider lengths of sentences.
            if self.__ratio(self.__context.long_sentences_total_length, length) > self.__long_sentences_ratio:
                return None

            for detector in self.__markdown_detectors:
                if detector.detect_and_update_context(self.__context):
                    total_count += detector.count
                    total_weight += detector.weight

                    if total_weight >= self.__total_features_weight and total_count >= self.__total_features_count:
                        return MarkdownFormatDetector.get_markdown_file_format(self.__context.encoding)

        return None

    @staticmethod
    def get_markdown_file_format(encoding: Encoding) -> FileFormatInfo:
        file_format_info = FileFormatInfo()
        file_format_info.set_load_format(LoadFormat.Markdown)
        file_format_info.set_encoding(encoding)
        return file_format_info