from __future__ import annotations

from aspose.foundation.base import debug
from aspose.foundation.base.language import Language
from aspose.words_foss.model.text.controlchar import ColumnBreakChar, LineBreakChar, PageBreakChar
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidilevel import BidiLevel
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.bidi.bidisourcerun import BidiSourceRun
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.runpr import RunPr
else:
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    BidiAlgorithm = _lazy_import(globals(), 'BidiAlgorithm', 'aspose.foundation.bidi.bidialgorithm', 'BidiAlgorithm')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiLevel = _lazy_import(globals(), 'BidiLevel', 'aspose.foundation.bidi.bidilevel', 'BidiLevel')
    BidiSourceRun = _lazy_import(globals(), 'BidiSourceRun', 'aspose.foundation.bidi.bidisourcerun', 'BidiSourceRun')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class HtmlBidiTextArranger:
    __left_to_right_mark: str = "\u200e"
    __right_to_left_mark: str = "\u200f"

    def __init__(self, builder: DocumentBuilder, textIsVisuallyOrdered: bool, joinRuns: bool) -> None:
        self.__builder: DocumentBuilder = builder
        self.__text_is_visually_ordered: bool = textIsVisuallyOrdered
        self.__join_runs: bool = joinRuns
        self.__runs: list[HtmlBidiTextArranger.PendingRun] = []
        self.__paragraph: Paragraph | None = None
        self.__dont_collapse_whitespace_after_text: bool = False

    def append(self, text: str, runPr: RunPr, activeBidiLevels: BidiLevelList, dontCollapseLastSpace: bool, bookmark: Bookmark) -> None:

        if (self.__paragraph is not None) and (self.__paragraph is not self.__builder.current_paragraph):
            # We changed the paragraph and forgot to write pending text first.
            self.__runs.clear()

        # Try to join the new run with the last run in the buffer, if formatting of the two runs is equal.
        joined = False
        if self.__join_runs and (len(self.__runs) > 0):
            last_run = self.__runs[len(self.__runs) - 1]
            if ((not last_run.is_direction_mark)
                    and last_run.run_pr.equals(runPr)
                    and last_run.run.levels.equals(activeBidiLevels)
                    and (last_run.bookmark is bookmark)):
                self.__runs[len(self.__runs) - 1] = HtmlBidiTextArranger.PendingRun(
                    BidiSourceRun(last_run.run.text + text, activeBidiLevels),
                    runPr,
                    bookmark)
                joined = True

        if not joined:
            self.__runs.append(HtmlBidiTextArranger.PendingRun(
                BidiSourceRun(text, activeBidiLevels), runPr, bookmark))

        self.__dont_collapse_whitespace_after_text = dontCollapseLastSpace
        self.__paragraph = self.__builder.current_paragraph

    def append_direction_mark(self, activeBidiLevels: BidiLevelList) -> None:
        if activeBidiLevels.length <= 0:
            return

        mark = (self.__left_to_right_mark
                if activeBidiLevels[activeBidiLevels.length - 1] == BidiLevel.EmbedLtr
                else self.__right_to_left_mark)
        self.append(mark, None, activeBidiLevels, False, None)

    def collapse_whitespace_after_text(self) -> bool:
        if self.__dont_collapse_whitespace_after_text:
            return False

        for run_index in range(len(self.__runs) - 1, -1, -1):
            run = self.__runs[run_index]

            # Mark runs are not text, so they are skipped here.
            if run.is_direction_mark:
                continue

            text = run.run.text
            if len(text) == 0:
                continue

            last_char = text[len(text) - 1]
            return ((last_char == " ")
                    or (last_char == LineBreakChar)
                    or (last_char == PageBreakChar)
                    or (last_char == ColumnBreakChar))

        return False

    @staticmethod
    def detect_bidi_locale_id(bidiText: str) -> Language:
        units = StringBuilder(bidiText)
        if units.length > 0:
            first_char = units[0]
            bidi_type = HtmlBidiTextArranger.get_bidi_character_type(first_char)
            if bidi_type == BidiCharacterType.R:
                return Language.HebrewIsrael
            # In some cases Arabic characters may be mixed with Nonspacing Mark.
            # Such strings should have ArabicSaudiArabia language.
            for i in range(units.length):
                bidi_type = HtmlBidiTextArranger.get_bidi_character_type(units[i])
                if bidi_type == BidiCharacterType.AL:
                    return Language.ArabicSaudiArabia
        return Language.LanguageNotSet

    @staticmethod
    def get_bidi_character_type(c: str) -> BidiCharacterType:
        return unicodecharacterdataresolver.get_bidi_character_type(c)

    @staticmethod
    def has_both_arabic_and_hebrew_characters(text: str) -> bool:
        has_rtl_hebrew = False
        has_rtl_arabic = False
        units = StringBuilder(text)
        for i in range(units.length):
            char_type = HtmlBidiTextArranger.get_bidi_character_type(units[i])
            if char_type == BidiCharacterType.R:
                has_rtl_hebrew = True
            elif char_type == BidiCharacterType.AL:
                has_rtl_arabic = True
            if has_rtl_hebrew and has_rtl_arabic:
                return True
        return False

    @property
    def is_empty(self) -> bool:
        return len(self.__runs) == 0

    def rearrange_and_write_text(self) -> None:
        # If there is no pending text, just return.
        if self.is_empty:
            return

        # The pending text must belong to the current paragraph.
        if self.__paragraph is self.__builder.current_paragraph:
            # Copy source runs to array.
            source_runs = [text_run.run for text_run in self.__runs]

            # Reorder source runs using the unicode bidirectional algorithm.
            bidi_runs = BidiAlgorithm.apply(
                source_runs,
                self.__builder.paragraph_format.bidi,
                self.__text_is_visually_ordered,
                True)

            # WORDSNET-13311 All text after STRONG tag contained in PRE tag becomes bold in output documents.
            old_run_pr = self.__builder.get_run_pr_copy()

            # Write reordered runs with corresponding font properties.
            for bidi_run in bidi_runs:
                source_text_run = self.__runs[bidi_run.source_run_index]

                # Mark runs have no textual representation in the source document.
                if source_text_run.is_direction_mark:
                    continue

                self.__builder.set_font(source_text_run.run_pr, True)
                if self.__builder.font.bidi != bidi_run.rtl:
                    self.__builder.font.bidi = bidi_run.rtl

                # WORDSNET-16568 Start a bookmark for inline HTML element with "id" attribute.
                if source_text_run.bookmark is not None:
                    self.__builder.insert_node(source_text_run.bookmark.bookmark_start)

                # WORDSNET-18872 Split bidi text that contains intermixed HebrewIsrael and ArabicSaudiArabia parts.
                text_split_by_locale_id = (
                    HtmlBidiTextArranger.split_bidi_text_by_locale_id(bidi_run.text)
                    if self.__builder.font.bidi
                    else [bidi_run.text])

                self.write_split_text(text_split_by_locale_id, bidi_run)

                # WORDSNET-16568 End a bookmark for inline HTML element with "id" attribute.
                if source_text_run.bookmark is not None:
                    self.__builder.insert_node(source_text_run.bookmark.bookmark_end)

            self.__builder.set_font(old_run_pr, False)
        else:
            # The pending text does not belong to the current paragraph: a severe logical error.
            pass

        self.__runs.clear()
        self.__paragraph = None

    @staticmethod
    def set_locale_id_bi(font: Font, localeId: int) -> None:
        if font.locale_id_bi != localeId:
            font.locale_id_bi = localeId

    @staticmethod
    def split_bidi_text_by_locale_id(bidiText: str) -> list[str]:
        is_mixed_locale_bidi_text = HtmlBidiTextArranger.has_both_arabic_and_hebrew_characters(bidiText)
        if not is_mixed_locale_bidi_text:
            return [bidiText]

        split_bidi_text: list[str] = []

        units = StringBuilder(bidiText)
        current_range_char_type = HtmlBidiTextArranger.get_bidi_character_type(units[0])
        range_text = StringBuilder(units.length)

        # It seems Word separates Hebrew to one range and other character types to another range.
        for i in range(units.length):
            c = units[i]
            current_char_type = HtmlBidiTextArranger.get_bidi_character_type(c)
            if ((current_range_char_type != current_char_type)
                    and ((current_range_char_type == BidiCharacterType.R)
                         or (current_char_type == BidiCharacterType.R))):
                split_bidi_text.append(range_text.to_string())
                range_text.length = 0
                current_range_char_type = current_char_type
            range_text.append(c)

        if range_text.length > 0:
            split_bidi_text.append(range_text.to_string())

        return split_bidi_text

    def write_split_text(self, textSplitByLocaleId: list[str], bidiRun: BidiRun) -> None:
        original_bidi_locale_id = self.__builder.font.locale_id_bi
        for text_part in textSplitByLocaleId:
            # WORDSNET-13787 Set bidi locale to 'he-IL' on RTL runs containing numbers with '+', '-', '/'.
            if bidiRun.requires_hebrew_locale_bi:
                HtmlBidiTextArranger.set_locale_id_bi(self.__builder.font, int(Language.HebrewIsrael))
            else:
                auto_detected_bidi_locale_id = (
                    HtmlBidiTextArranger.detect_bidi_locale_id(text_part)
                    if self.__builder.font.bidi
                    else Language.LanguageNotSet)

                # WORDSNET-18872 Always auto-detect and set bidi locale ID of bidi text.
                if auto_detected_bidi_locale_id != Language.LanguageNotSet:
                    HtmlBidiTextArranger.set_locale_id_bi(
                        self.__builder.font, int(auto_detected_bidi_locale_id))
                else:
                    # Don't change bidi locale ID of other text.
                    HtmlBidiTextArranger.set_locale_id_bi(self.__builder.font, original_bidi_locale_id)

            new_run_node = Run(self.__builder.document, text_part, self.__builder.get_run_pr_copy())
            self.__builder.insert_node(new_run_node)

    class PendingRun:
        def __init__(self, run: BidiSourceRun, runPr: RunPr, bookmark: Bookmark) -> None:
            self.__run: BidiSourceRun = run
            self.__run_pr: RunPr = runPr
            self.__bookmark: Bookmark = bookmark

        @property
        def bookmark(self) -> Bookmark:
            return self.__bookmark

        @property
        def is_direction_mark(self) -> bool:
            return ((self.__run.text == HtmlBidiTextArranger._HtmlBidiTextArranger__left_to_right_mark)
                    or (self.__run.text == HtmlBidiTextArranger._HtmlBidiTextArranger__right_to_left_mark))

        @property
        def run(self) -> BidiSourceRun:
            return self.__run

        @property
        def run_pr(self) -> RunPr:
            return self.__run_pr