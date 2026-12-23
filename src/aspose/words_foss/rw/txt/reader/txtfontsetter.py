from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class TxtFontSetter(DocumentVisitor):
    DefaultFont: str = "Courier New"

    @staticmethod
    def get_char_font(ch: str) -> str:
        default_chinese_font = "Microsoft JhengHei"
        default_korean_font = "Malgun Gothic"
        other_asian_font = "MS Gothic"
        ya_hei_font = "Microsoft YaHei"
        yi_baiti_font = "Microsoft Yi Baiti"

        code = ord(ch)

        # Skip all checks if European language.
        if code < 0x1100:
            return TxtFontSetter.DefaultFont

        if ((0x4E00 <= code <= 0x9FFF) or  # CJK Unified Ideographs. Word uses Microsoft JhengHei and MS Gothic
            (0x2E80 <= code <= 0x2FEF) or  # CJK Radicals Supplement, Kangxi Radicals
            (0x3100 <= code <= 0x312F) or  # Bopomofo
            (0x3190 <= code <= 0x31EF) or  # Kanbun, Bopomofo Extended, CJK Strokes,
            (0xFE30 <= code <= 0xFE4F)):   # CJK Compatibility Forms
            return default_chinese_font

        if ((0x3000 <= code <= 0x30FF) or  # CJK Symbols and Punctuation, Hiragana, Katakana
            (0x31F0 <= code <= 0x31FF) or  # Katakana Phonetic Extensions
            (0x3220 <= code <= 0x325F) or  # Enclosed CJK Letters and Months
            (0x3280 <= code <= 0x32FF) or  # Enclosed CJK Letters and Months
            (0x3300 <= code <= 0x33FF) or  # CJK Compatibility
            (0xFA10 <= code <= 0xFAFF)):   # CJK Compatibility Ideographs
            return other_asian_font

        # Hangul
        if ((0x1100 <= code <= 0x11FF) or  # Hangul Jamo
            (0x3130 <= code <= 0x318F) or  # Hangul Compatibility Jamo
            (0xA960 <= code <= 0xA97F) or  # Hangul Jamo Extended-A
            (0xAC00 <= code <= 0xD7FF)):   # Hangul Syllables, Hangul Jamo Extended-B
            return default_korean_font

        # CJK
        if ((0x3200 <= code <= 0x321F) or  # Enclosed CJK Letters and Months
            (0x3260 <= code <= 0x327F) or  # Enclosed CJK Letters and Months
            (0x3400 <= code <= 0x4DBF) or  # CJK Unified Ideographs Extension A
            (0xF900 <= code <= 0xFA0F)):   # CJK Compatibility Ideographs
            return default_korean_font

        if 0x2FF0 <= code <= 0x2FFF:       # Ideographic Description Characters
            return ya_hei_font

        if 0xA000 <= code <= 0xA4CF:       # Yi Syllables, Yi Radicals
            return yi_baiti_font

        return TxtFontSetter.DefaultFont

    @staticmethod
    def split_run(baseRun: Run, position: int, fontName: str) -> None:
        run = Run(baseRun.document,
                  baseRun.text[0:position],
                  attrcollectionextension.clone(baseRun.run_pr))
        run.font.name = fontName
        baseRun.insert_previous(run)

        baseRun.text = baseRun.text[position:]

    def visit_run(self, run: Run) -> VisitorAction:
        # Indices count code points. A character outside the BMP gets the same
        # font on both of its UTF-16 units, so the split points are the same.
        text = run.text
        if not stringutil.has_chars(text):
            return VisitorAction.Continue

        font_name = TxtFontSetter.get_char_font(text[0])
        text_start = 0
        for i in range(1, len(text)):
            current_font_name = TxtFontSetter.get_char_font(text[i])
            if font_name != current_font_name:
                TxtFontSetter.split_run(run, i - text_start, font_name)

                font_name = current_font_name
                text_start = i

        run.font.name = font_name

        return VisitorAction.Continue