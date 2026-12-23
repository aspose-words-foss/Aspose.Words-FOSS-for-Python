from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.bidi.bidichars import LRE, LRO, PDF, RLE, RLO
from aspose.foundation.base.stringutil import has_chars
from aspose.foundation.bidi.unicodecharacterdataresolver import get_bidi_character_type
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidicharactermirrorresolver import get_bidi_character_mirror
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidichardata import BidiCharData
    from aspose.foundation.collections.auto.bytelist import ByteList
    from aspose.foundation.bidi.directionaloverridestatus import DirectionalOverrideStatus
    from dotnet.encoding import StringBuilder
    from aspose.foundation.bidi.ibidiparagraphchardatamodifier import IBidiParagraphCharDataModifier
    from aspose.foundation.bidi.ibidiparagraphleveloverride import IBidiParagraphLevelOverride
    from aspose.foundation.collections.auto.intstack import IntStack
else:
    get_bidi_character_mirror = _lazy_import(globals(), 'get_bidi_character_mirror', 'aspose.foundation.bidi.bidicharactermirrorresolver', 'get_bidi_character_mirror')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiCharData = _lazy_import(globals(), 'BidiCharData', 'aspose.foundation.bidi.bidichardata', 'BidiCharData')
    ByteList = _lazy_import(globals(), 'ByteList', 'aspose.foundation.collections.auto.bytelist', 'ByteList')
    DirectionalOverrideStatus = _lazy_import(globals(), 'DirectionalOverrideStatus', 'aspose.foundation.bidi.directionaloverridestatus', 'DirectionalOverrideStatus')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    IntStack = _lazy_import(globals(), 'IntStack', 'aspose.foundation.collections.auto.intstack', 'IntStack')

if TYPE_CHECKING:
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.bidi.bidiparagraph import BidiParagraph


class BidiParagraph_partial_part_2:

    @property
    def bidi_runs(self) -> list[BidiRun]:
        if self._BidiParagraph__bidi_runs is None:
            self.process_text_by_unicode_bidi_algorithm(False, False)
        return self._BidiParagraph__bidi_runs

    @property
    def bidi_text(self) -> str:
        if not has_chars(self._BidiParagraph__bidi_text):
            self.process_text_by_unicode_bidi_algorithm(False, True)
            self.remove_bidi_markers()
        ret = self._BidiParagraph__bidi_text
        if self._BidiParagraph__paragraph_separator != "":
            ret += self._BidiParagraph__paragraph_separator
        return ret

    def fix_mirrored_characters(self) -> None:
        data = self._BidiParagraph__text_data
        for i in range(len(data)):
            if (data[i].emb_level & 1) == 1:
                data[i].char = get_bidi_character_mirror(data[i].char)

    def get_bidi_runs_in_ms_word_order(self, isRtlParagraph: bool) -> list[BidiRun]:
        # Canonical normalization: the text is prepared for output to a document.
        self.process_text_by_unicode_bidi_algorithm(True, False)

        self.mark_numbers()
        self.adjust_level_of_numbers()
        self.join_similar_runs()

        runs = self._BidiParagraph__bidi_runs
        if len(runs) > 1:
            min_level = runs[0].level
            for i in range(1, len(runs)):
                min_level = min(min_level, runs[i].level)

            text_is_rtl = min_level % 2 == 1
            if text_is_rtl != isRtlParagraph:
                self.reverse_runs()

        result_runs = self._BidiParagraph__bidi_runs

        # Clear cached values so the next access reprocesses with compatibility normalization.
        self._BidiParagraph__bidi_text = None
        self._BidiParagraph__bidi_runs = None

        return result_runs

    @property
    def paragraph_separator(self) -> str:
        return self._BidiParagraph__paragraph_separator

    @paragraph_separator.setter
    def paragraph_separator(self, value: str) -> None:
        self._BidiParagraph__paragraph_separator = value

    def process_text_by_unicode_bidi_algorithm(self, canonicalNormalization: bool, convertToRenderingOrder: bool) -> None:
        self.normalize_text(canonicalNormalization)
        self.recalculate_paragraph_embedding_level()
        self.recalculate_characters_embedding_levels(convertToRenderingOrder)

    def recalculate_characters_embedding_levels(self, forVisible: bool) -> None:
        from aspose.foundation.bidi.bidiparagraph import BidiParagraph

        # This method handles the string in logical order, rather than visual order.

        if self._BidiParagraph__has_arabic and forVisible:
            self._BidiParagraph__text = BidiParagraph.perform_arabic_shaping(self._BidiParagraph__text)

        text = self._BidiParagraph__text
        n = len(text)
        self._BidiParagraph__text_data = [None] * n
        data = self._BidiParagraph__text_data

        # X1
        embedding_level = self.embedding_level
        dos = DirectionalOverrideStatus.Neutral
        dos_stack = IntStack()
        el_stack = ByteList()
        for i in range(n):
            c = text[i]
            char_data = BidiCharData()
            char_data.char_type = get_bidi_character_type(c)
            char_data.char = c
            data[i] = char_data

            # X2 - X5
            if c == RLE or c == RLO:
                char_data.emb_level = embedding_level
                if embedding_level < 60:
                    el_stack.add(embedding_level)
                    dos_stack.push(int(dos))

                    embedding_level += 1
                    embedding_level |= 1

                    if c == RLE:
                        dos = DirectionalOverrideStatus.Neutral
                    else:
                        dos = DirectionalOverrideStatus.RTL
            elif c == LRE or c == LRO:
                char_data.emb_level = embedding_level
                if embedding_level < 59:
                    el_stack.add(embedding_level)
                    dos_stack.push(int(dos))

                    embedding_level |= 1
                    embedding_level += 1

                    if c == LRE:
                        dos = DirectionalOverrideStatus.Neutral
                    else:
                        dos = DirectionalOverrideStatus.LTR

            # X6
            elif c != PDF and char_data.char_type != BidiCharacterType.BN:
                char_data.emb_level = embedding_level
                if dos == DirectionalOverrideStatus.LTR:
                    char_data.char_type = BidiCharacterType.L
                elif dos == DirectionalOverrideStatus.RTL:
                    char_data.char_type = BidiCharacterType.R

            # X7
            elif c == PDF:
                char_data.emb_level = embedding_level
                if el_stack.count > 0:
                    embedding_level = el_stack[el_stack.count - 1]
                    el_stack.remove_at(el_stack.count - 1)
                    dos = DirectionalOverrideStatus(dos_stack.pop())

            # X8
            elif char_data.char_type == BidiCharacterType.BN:
                char_data.emb_level = embedding_level

        # X10
        prev_level = self.embedding_level
        start = 0
        while start < n:
            level = data[start].emb_level
            sor = BidiParagraph.type_for_level(max(prev_level, level))

            limit = start + 1
            while limit < n and data[limit].emb_level == level:
                limit += 1

            next_level = data[limit].emb_level if limit < n else self.embedding_level
            eor = BidiParagraph.type_for_level(max(next_level, level))

            self.resolve_weak_types(start, limit, sor, eor)
            self.resolve_neutral_types(start, limit, sor, eor, level)
            self.resolve_implicit_types(start, limit, level)

            prev_level = level
            start = limit

        if not forVisible:
            self.calc_bidi_runs()
            return

        self.reorder_string()

        self.fix_mirrored_characters()

        sb = StringBuilder(len(data))
        for cd in data:
            sb.append(cd.char)
        self._BidiParagraph__bidi_text = sb.to_string()

    def remove_bidi_markers(self) -> None:
        control_chars = "\u200F\u202B\u202E\u200E\u202A\u202D\u202C"

        sb = StringBuilder(self._BidiParagraph__bidi_text)

        i = 0
        while i < sb.length:
            if sb[i] in control_chars:
                sb.remove(i, 1)
            else:
                i += 1

        self._BidiParagraph__bidi_text = sb.to_string()

    def reorder_string(self) -> None:
        data = self._BidiParagraph__text_data
        n = len(data)

        # L1
        l1_start = 0
        for i in range(n):
            if data[i].char_type == BidiCharacterType.S or data[i].char_type == BidiCharacterType.B:
                for j in range(l1_start, i + 1):
                    data[j].emb_level = self.embedding_level

            if data[i].char_type != BidiCharacterType.WS:
                l1_start = i + 1
        for j in range(l1_start, n):
            data[j].emb_level = self.embedding_level

        # L2
        highest = 0
        lowest_odd = 63
        for cd in data:
            if cd.emb_level > highest:
                highest = cd.emb_level
            if (cd.emb_level & 1) == 1 and cd.emb_level < lowest_odd:
                lowest_odd = cd.emb_level

        for el in range(highest, lowest_odd - 1, -1):
            i = 0
            while i < n:
                if data[i].emb_level >= el:
                    l2_start = i
                    limit = i + 1
                    while limit < n and data[limit].emb_level >= el:
                        limit += 1

                    j = l2_start
                    k = limit - 1
                    while j < k:
                        temp_cd = data[j]
                        data[j] = data[k]
                        data[k] = temp_cd
                        j += 1
                        k -= 1

                    i = limit

                i += 1

        # TODO - L3 (combining marks) is not implemented, as in the C# source.

    def resolve_weak_types(self, start: int, limit: int, sor: BidiCharacterType, eor: BidiCharacterType) -> None:
        data = self._BidiParagraph__text_data

        # W1
        if self._BidiParagraph__has_ns_ms:
            preceeding_character_type = sor
            for i in range(start, limit):
                t = data[i].char_type
                if t == BidiCharacterType.NSM:
                    data[i].char_type = preceeding_character_type
                else:
                    preceeding_character_type = t

        # W2
        t_w2 = BidiCharacterType.EN
        for i in range(start, limit):
            if data[i].char_type == BidiCharacterType.L or data[i].char_type == BidiCharacterType.R:
                t_w2 = BidiCharacterType.EN
            elif data[i].char_type == BidiCharacterType.AL:
                t_w2 = BidiCharacterType.AN
            elif data[i].char_type == BidiCharacterType.EN:
                data[i].char_type = t_w2

        # W3
        if self._BidiParagraph__has_arabic:
            for i in range(start, limit):
                if data[i].char_type == BidiCharacterType.AL:
                    data[i].char_type = BidiCharacterType.R

        # W4
        for i in range(start + 1, limit - 1):
            if data[i].char_type == BidiCharacterType.ES or data[i].char_type == BidiCharacterType.CS:
                prev_sep_type = data[i - 1].char_type
                succ_sep_type = data[i + 1].char_type
                if prev_sep_type == BidiCharacterType.EN and succ_sep_type == BidiCharacterType.EN:
                    data[i].char_type = BidiCharacterType.EN
                elif (data[i].char_type == BidiCharacterType.CS
                      and prev_sep_type == BidiCharacterType.AN
                      and succ_sep_type == BidiCharacterType.AN):
                    data[i].char_type = BidiCharacterType.AN

        # W5
        i = start
        while i < limit:
            if data[i].char_type == BidiCharacterType.ET:
                runstart = i
                runlimit = self.find_run_limit(runstart, limit, self._BidiParagraph__valid_et)

                t = sor if runstart == start else data[runstart - 1].char_type

                if t != BidiCharacterType.EN:
                    t = eor if runlimit == limit else data[runlimit].char_type

                if t == BidiCharacterType.EN:
                    self.set_types(runstart, runlimit, BidiCharacterType.EN)

                i = runlimit

            i += 1

        # W6
        for i in range(start, limit):
            t = data[i].char_type
            if t == BidiCharacterType.ES or t == BidiCharacterType.ET or t == BidiCharacterType.CS:
                data[i].char_type = BidiCharacterType.ON

        # W7
        t_w7 = BidiCharacterType.L if sor == BidiCharacterType.L else BidiCharacterType.EN
        for i in range(start, limit):
            if data[i].char_type == BidiCharacterType.R:
                t_w7 = BidiCharacterType.EN
            elif data[i].char_type == BidiCharacterType.L:
                t_w7 = BidiCharacterType.L
            elif data[i].char_type == BidiCharacterType.EN:
                data[i].char_type = t_w7

    def reverse_runs(self) -> None:
        runs = self._BidiParagraph__bidi_runs
        if len(runs) <= 1:
            return

        reversed_runs = []

        range_start = 0
        range_length = 0
        range_is_rtl = runs[0].rtl
        # One run past the end: an imaginary end-of-list run closes the last range.
        for i in range(0, len(runs) + 1):
            run_is_rtl = runs[i].rtl if i < len(runs) else (not range_is_rtl)
            if run_is_rtl != range_is_rtl:
                for range_index in range(range_start + range_length - 1, range_start - 1, -1):
                    reversed_runs.append(runs[range_index])

                range_start = i
                range_length = 1
                range_is_rtl = run_is_rtl
            else:
                range_length += 1

        reversed_runs.reverse()

        self._BidiParagraph__bidi_runs = reversed_runs

    @overload
    @staticmethod
    def split_string_to_paragraphs(logicalString: str, /) -> list[BidiParagraph]: ...
    @overload
    @staticmethod
    def split_string_to_paragraphs(logicalString: str, embeddingLevelOverride: IBidiParagraphLevelOverride, /) -> list[BidiParagraph]: ...
    @overload
    @staticmethod
    def split_string_to_paragraphs(logicalString: str, embeddingLevelOverride: IBidiParagraphLevelOverride, calcRunsCharDataModifier: IBidiParagraphCharDataModifier, /) -> list[BidiParagraph]: ...
    @staticmethod
    def split_string_to_paragraphs(logicalString: str, embeddingLevelOverride: IBidiParagraphLevelOverride = ..., calcRunsCharDataModifier: IBidiParagraphCharDataModifier = ..., /) -> list[BidiParagraph]:
        from aspose.foundation.bidi.bidiparagraph import BidiParagraph

        if embeddingLevelOverride is ...:
            embeddingLevelOverride = None
        if calcRunsCharDataModifier is ...:
            calcRunsCharDataModifier = None

        ret = []
        sb = StringBuilder()
        separator = ""
        i = 0
        while i < len(logicalString):
            c = logicalString[i]
            c_type = get_bidi_character_type(c)
            if c_type == BidiCharacterType.B:
                separator += c
                # Check the \r\n combination of paragraph separator.
                if (i + 1 < len(logicalString)
                        and logicalString[i] == "\r"
                        and logicalString[i + 1] == "\n"):
                    i += 1
                    separator += logicalString[i]
            else:
                sb.append(c)
            if separator != "" or i + 1 == len(logicalString):
                paragraph_text = sb.to_string()
                if embeddingLevelOverride is not None:
                    embedding_level = embeddingLevelOverride.get_embedding_level(ret, paragraph_text)
                else:
                    embedding_level = -1

                p = BidiParagraph(paragraph_text, embedding_level, calcRunsCharDataModifier)
                p.paragraph_separator = separator
                ret.append(p)
                sb.length = 0
                separator = ""

            i += 1

        return ret