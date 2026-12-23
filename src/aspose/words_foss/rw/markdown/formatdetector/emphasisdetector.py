from __future__ import annotations
from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorbase import MarkdownDetectorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance import MarkdownFeatureSignificance
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType
    from aspose.words_foss.rw.markdown.markdownutil import is_intraword
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MarkdownFeatureSignificance = _lazy_import(globals(), 'MarkdownFeatureSignificance', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance', 'MarkdownFeatureSignificance')
    MarkdownFeatureType = _lazy_import(globals(), 'MarkdownFeatureType', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype', 'MarkdownFeatureType')
    is_intraword = _lazy_import(globals(), 'is_intraword', 'aspose.words_foss.rw.markdown.markdownutil', 'is_intraword')


def _utf16_units(text: str) -> str:
    # C# indexes a string by UTF-16 code units; a character outside the BMP is two of them.
    units: list[str] = []
    for ch in text:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return ''.join(units)


def _is_white_space(ch: str) -> bool:
    # char.IsWhiteSpace: Zs, Zl and Zp, U+0009..U+000D and U+0085.
    # Python's isspace also takes U+001C..U+001F, which .NET does not.
    if '\x1c' <= ch <= '\x1f':
        return False
    return ch.isspace()


class EmphasisDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__is_asterisk: bool = False
        self.__is_underscore: bool = False
        self.__is_backtick: bool = False
        self.__is_strikethrough: bool = False

    def detect(self, context: MarkdownDetectorContext) -> bool:
        if context.is_prev_para_broken:
            self.reset()

        line = _utf16_units(context.line)
        prev_char = '\0'
        for i in range(len(line)):
            cur_char = line[i]
            if cur_char == prev_char:
                continue

            if cur_char == '`':
                # If it was opened already, then now we encounter a closing sequence
                # and should count it as completed code span.
                if self.__is_backtick:
                    self.count += 1
                self.__is_backtick = not self.__is_backtick
            elif cur_char == '~':
                # If it was opened already, then now we encounter a closing sequence
                # and should count it as completed strike-through.
                if self.__is_strikethrough:
                    self.count += 1
                self.__is_strikethrough = not self.__is_strikethrough
            elif cur_char == '*':
                if ((prev_char == '\\') or (prev_char == '/')) and ((i + 1) < len(line)) and (line[i + 1] == '.'):
                    # Exclude emphasis that is more likely is a wildcard in a path.
                    pass
                elif self.__is_asterisk:
                    # WORDSNET-26035 To be a closing sequence of emphasis there at least should not
                    # be any whitespace characters just before this sequence.
                    if not _is_white_space(prev_char):
                        # If length of closing sequence is greater than 2,
                        # then we treat it as two different emphases (bold + italic).
                        end = i
                        while (end < len(line)) and (line[end] == '*'):
                            end += 1
                        emphases_count = 2 if (end - i) > 2 else 1
                        self.count += emphases_count

                        self.__is_asterisk = False
                else:
                    # WORDSNET-26035 To be an opening sequence of emphasis there at least should not
                    # be any whitespace characters just after this sequence.
                    if (i + 1) < len(line):
                        next_char = line[i + 1]
                        if not _is_white_space(next_char):
                            self.__is_asterisk = True
            elif cur_char == '_':
                # A sequence of '_' is not allowed inside words to be emphasis by spec.
                next_char_idx = stringutil.index_of_not_equal_to(line, '_', i + 1)
                next_char = '\0' if next_char_idx == -1 else line[next_char_idx]
                if not is_intraword(prev_char, next_char):
                    # If it was opened already, then now we encounter a closing sequence
                    # and should count it as completed emphasis.
                    if self.__is_underscore:
                        # If length of closing sequence is greater than 2,
                        # then we treat it as two different emphases (bold + italic).
                        if next_char_idx == -1:
                            next_char_idx = len(line)
                        emphases_count = 2 if (next_char_idx - i) > 2 else 1
                        self.count += emphases_count

                    self.__is_underscore = not self.__is_underscore
            # Do nothing by default.

            prev_char = cur_char

        return self.count > 0

    def reset(self) -> None:
        self.__is_asterisk = False
        self.__is_underscore = False
        self.__is_backtick = False
        self.__is_strikethrough = False

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Low

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.Emphasis