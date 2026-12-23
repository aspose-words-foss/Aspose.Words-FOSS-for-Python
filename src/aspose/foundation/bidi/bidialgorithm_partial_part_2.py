from __future__ import annotations

from typing import overload

from aspose.foundation.bidi.unicodecharacterdataresolver import get_bidi_character_type
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.bidi.bidisourcerun import BidiSourceRun
    from aspose.foundation.bidi.directionaloverridestatus import DirectionalOverrideStatus
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.intstack import IntStack
else:
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiSourceRun = _lazy_import(globals(), 'BidiSourceRun', 'aspose.foundation.bidi.bidisourcerun', 'BidiSourceRun')
    DirectionalOverrideStatus = _lazy_import(globals(), 'DirectionalOverrideStatus', 'aspose.foundation.bidi.directionaloverridestatus', 'DirectionalOverrideStatus')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    IntStack = _lazy_import(globals(), 'IntStack', 'aspose.foundation.collections.auto.intstack', 'IntStack')


def _apply_algorithm(algorithm) -> None:
    from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm

    if algorithm._BidiAlgorithm__algorithm_is_applied:
        return

    paragraph_level = algorithm._BidiAlgorithm__paragraph_embedding_level
    n = len(algorithm._BidiAlgorithm__data)

    # X1 - X9
    last_char_embedding_level = paragraph_level
    embedding_level = paragraph_level
    dos = DirectionalOverrideStatus.Neutral
    dos_stack = IntStack()
    el_stack = IntList()
    for i in range(n):
        bidi_type = algorithm.get_bidi_type(i)

        # X2 - X5
        if bidi_type == BidiCharacterType.RLE or bidi_type == BidiCharacterType.RLO:
            algorithm.set_embedding_level(i, last_char_embedding_level)
            if embedding_level < 60:
                el_stack.add(embedding_level)
                dos_stack.push(int(dos))
                embedding_level += 1
                embedding_level |= 1
                if bidi_type == BidiCharacterType.RLE:
                    dos = DirectionalOverrideStatus.Neutral
                else:
                    dos = DirectionalOverrideStatus.RTL
        elif bidi_type == BidiCharacterType.LRE or bidi_type == BidiCharacterType.LRO:
            algorithm.set_embedding_level(i, last_char_embedding_level)
            if embedding_level < 59:
                el_stack.add(embedding_level)
                dos_stack.push(int(dos))
                embedding_level |= 1
                embedding_level += 1
                if bidi_type == BidiCharacterType.LRE:
                    dos = DirectionalOverrideStatus.Neutral
                else:
                    dos = DirectionalOverrideStatus.LTR

        # X6
        if bidi_type != BidiCharacterType.B:
            if (not BidiAlgorithm.is_control_char(algorithm.get_char(i))) and bidi_type != BidiCharacterType.BN:
                algorithm.set_embedding_level(i, embedding_level)
                last_char_embedding_level = embedding_level
                if dos == DirectionalOverrideStatus.LTR:
                    algorithm.set_bidi_type(i, BidiCharacterType.L)
                elif dos == DirectionalOverrideStatus.RTL:
                    algorithm.set_bidi_type(i, BidiCharacterType.R)
            else:
                algorithm.set_embedding_level(i, last_char_embedding_level)
                algorithm.set_bidi_type(i, BidiCharacterType.BN)

        # X7
        if bidi_type == BidiCharacterType.PDF and el_stack.count > 0:
            embedding_level = el_stack[el_stack.count - 1]
            el_stack.remove_at(el_stack.count - 1)
            dos = DirectionalOverrideStatus(dos_stack.pop())

        # X8
        if bidi_type == BidiCharacterType.B:
            algorithm.set_embedding_level(i, paragraph_level)
            embedding_level = paragraph_level
            dos = DirectionalOverrideStatus.Neutral
            el_stack.clear()
            dos_stack.clear()

    # X10
    sequences = []
    start = 0
    while start < n:
        level = algorithm.get_embedding_level(start)

        limit = start + 1
        while limit < n and algorithm.get_embedding_level(limit) == level:
            limit += 1

        prev_level = paragraph_level
        for i in range(start - 1, -1, -1):
            if algorithm.get_bidi_type(i) != BidiCharacterType.BN:
                prev_level = algorithm.get_embedding_level(i)
                break

        next_level = paragraph_level
        for i in range(limit, n):
            if algorithm.get_bidi_type(i) != BidiCharacterType.BN:
                next_level = algorithm.get_embedding_level(i)
                break

        sor = algorithm.type_for_level(max(prev_level, level))
        eor = algorithm.type_for_level(max(next_level, level))

        sequences.append(BidiAlgorithm.Sequence(start, limit, sor, eor, level))
        start = limit

    for sequence in sequences:
        algorithm.resolve_weak_types(sequence)
        algorithm.resolve_neutral_types(sequence)

    algorithm.resolve_implicit_types()

    algorithm.resolve_separators()

    if algorithm._BidiAlgorithm__convert_visual_to_logical_order:
        algorithm.convert_visual_to_logical_order()

    if algorithm._BidiAlgorithm__convert_to_ms_word_order:
        algorithm.adjust_level_of_numeric_runs()

    algorithm._BidiAlgorithm__algorithm_is_applied = True


class BidiAlgorithm_partial_part_2:
    @overload
    @staticmethod
    def apply(text: str, isRtlParagraph: bool, /) -> list[BidiRun]: ...
    @overload
    @staticmethod
    def apply(sourceRuns: list[BidiSourceRun], isRtlParagraph: bool, isVisuallyOrdered: bool, convertToMsWordOrder: bool, /) -> list[BidiRun]: ...
    @overload
    @staticmethod
    def apply(self) -> None: ...
    @staticmethod
    def apply(text: str | list[BidiSourceRun] = ..., isRtlParagraph: bool = ..., isVisuallyOrdered: bool = ..., convertToMsWordOrder: bool = ..., /) -> list[BidiRun] | None:
        if text is ...:
            raise TypeError("apply() needs its arguments; the instance form is not reachable from a static call")
        if isinstance(text, str):
            return BidiAlgorithm_partial_part_2.apply([BidiSourceRun(text)], isRtlParagraph, False, False)
        from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm

        algorithm = BidiAlgorithm(text, isRtlParagraph, isVisuallyOrdered, convertToMsWordOrder)
        _apply_algorithm(algorithm)
        return algorithm.get_result()

    @staticmethod
    def is_neutral(bidiType: BidiCharacterType) -> bool:
        return (bidiType == BidiCharacterType.WS or
                bidiType == BidiCharacterType.ON or
                bidiType == BidiCharacterType.B or
                bidiType == BidiCharacterType.S or
                bidiType == BidiCharacterType.BN)

    @staticmethod
    def is_rtl_paragraph(text: str) -> bool:
        # Search for a strong character.
        for c in text:
            bidi_type = get_bidi_character_type(c)
            if bidi_type == BidiCharacterType.R or bidi_type == BidiCharacterType.AL:
                # Found an RTL strong character.
                return True
            elif bidi_type == BidiCharacterType.L:
                # Found an LTR strong character.
                return False
        # No strong characters found.
        return False

    @staticmethod
    def is_separator_or_terminator(bidiType: BidiCharacterType) -> bool:
        return (bidiType == BidiCharacterType.ES or
                bidiType == BidiCharacterType.ET or
                bidiType == BidiCharacterType.CS or
                bidiType == BidiCharacterType.BN)

    def resolve_implicit_types(self) -> None:
        n = len(self._BidiAlgorithm__data)
        for i in range(n):
            bidi_type = self.get_bidi_type(i)
            embedding_level = self.get_embedding_level(i)
            if embedding_level % 2 == 0:
                # Rule I1.
                if bidi_type == BidiCharacterType.R:
                    self.set_embedding_level(i, embedding_level + 1)
                elif bidi_type == BidiCharacterType.AN or bidi_type == BidiCharacterType.EN:
                    self.set_embedding_level(i, embedding_level + 2)
            else:
                # Rule I2.
                if (bidi_type == BidiCharacterType.L or
                        bidi_type == BidiCharacterType.AN or
                        bidi_type == BidiCharacterType.EN):
                    self.set_embedding_level(i, embedding_level + 1)

    def resolve_neutral_types(self, sequence: BidiAlgorithm.Sequence) -> None:
        i = sequence.start
        while i < sequence.limit:
            if self.is_neutral(self.get_bidi_type(i)):
                # find bounds of run of neutrals
                runstart = i
                runlimit = i
                while runlimit < sequence.limit:
                    if not self.is_neutral(self.get_bidi_type(runlimit)):
                        break
                    runlimit += 1

                # determine effective types at ends of run
                if runstart == sequence.start:
                    leading_type = sequence.start_of_sequence
                else:
                    leading_type = self.get_bidi_type(runstart - 1)
                    if leading_type == BidiCharacterType.AN or leading_type == BidiCharacterType.EN:
                        leading_type = BidiCharacterType.R

                if runlimit == sequence.limit:
                    trailing_type = sequence.end_of_sequence
                else:
                    trailing_type = self.get_bidi_type(runlimit)
                    if trailing_type == BidiCharacterType.AN or trailing_type == BidiCharacterType.EN:
                        trailing_type = BidiCharacterType.R

                if leading_type == trailing_type:
                    # Rule N1.
                    resolved_type = leading_type
                else:
                    # Rule N2.
                    resolved_type = self.type_for_level(sequence.embedding_level)

                for j in range(runstart, runlimit):
                    self.set_bidi_type(j, resolved_type)

                # skip over run of (former) neutrals
                i = runlimit

            i += 1

    def resolve_separators(self) -> None:
        from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm

        paragraph_level = self._BidiAlgorithm__paragraph_embedding_level
        n = len(self._BidiAlgorithm__data)

        last_non_whitespace_level = paragraph_level
        for i in range(n):
            original_bidi_type = get_bidi_character_type(self.get_char(i))
            if original_bidi_type == BidiCharacterType.B or original_bidi_type == BidiCharacterType.S:
                # Reset the embedding level of the separator character.
                self.set_embedding_level(i, paragraph_level)

                # Reset the embedding levels of preceding whitespace and control characters.
                for j in range(i - 1, -1, -1):
                    t = get_bidi_character_type(self.get_char(j))
                    if (t == BidiCharacterType.WS or
                            t == BidiCharacterType.BN or
                            BidiAlgorithm.is_control_char(self.get_char(j))):
                        self.set_embedding_level(j, paragraph_level)
                    else:
                        break

            # Resolve bidi control characters and BN to the level of the preceding character.
            if BidiAlgorithm.is_control_char(self.get_char(i)) or original_bidi_type == BidiCharacterType.BN:
                self.set_embedding_level(i, last_non_whitespace_level)
            else:
                last_non_whitespace_level = self.get_embedding_level(i)

        # Reset the embedding level of trailing whitespace and control characters.
        for j in range(n - 1, -1, -1):
            t = get_bidi_character_type(self.get_char(j))
            if (t == BidiCharacterType.WS or
                    t == BidiCharacterType.BN or
                    BidiAlgorithm.is_control_char(self.get_char(j))):
                self.set_embedding_level(j, paragraph_level)
            else:
                break

    def resolve_weak_types(self, sequence: BidiAlgorithm.Sequence) -> None:
        from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm

        # W1
        if self._BidiAlgorithm__has_nsm:
            preceeding_character_type = sequence.start_of_sequence
            for i in range(sequence.start, sequence.limit):
                t = self.get_bidi_type(i)
                if t == BidiCharacterType.NSM:
                    self.set_bidi_type(i, preceeding_character_type)
                elif t != BidiCharacterType.BN:
                    preceeding_character_type = t

        # W2
        t_w2 = BidiCharacterType.EN
        for i in range(sequence.start, sequence.limit):
            bidi_type = self.get_bidi_type(i)
            if bidi_type == BidiCharacterType.L or bidi_type == BidiCharacterType.R:
                t_w2 = BidiCharacterType.EN
            elif bidi_type == BidiCharacterType.AL:
                t_w2 = BidiCharacterType.AN
            elif bidi_type == BidiCharacterType.EN:
                self.set_bidi_type(i, t_w2)

        # W3
        if self._BidiAlgorithm__has_arabic:
            for i in range(sequence.start, sequence.limit):
                if self.get_bidi_type(i) == BidiCharacterType.AL:
                    self.set_bidi_type(i, BidiCharacterType.R)

        # W4
        for i in range(sequence.start + 1, sequence.limit - 1):
            separator_bidi_type = self.get_bidi_type(i)

            if separator_bidi_type != BidiCharacterType.ES and separator_bidi_type != BidiCharacterType.CS:
                continue

            run_start = i - 1
            while run_start >= sequence.start and self.get_bidi_type(run_start) == BidiCharacterType.BN:
                run_start -= 1
            if run_start < sequence.start:
                continue

            number_bidi_type = self.get_bidi_type(run_start)
            if (number_bidi_type != BidiCharacterType.EN and
                    (number_bidi_type != BidiCharacterType.AN or separator_bidi_type != BidiCharacterType.CS)):
                continue

            run_end = i + 1
            while run_end < sequence.limit and self.get_bidi_type(run_end) == BidiCharacterType.BN:
                run_end += 1
            if run_end >= sequence.limit or self.get_bidi_type(run_end) != number_bidi_type:
                continue

            is_blocked_hebrew_separator = False
            if self._BidiAlgorithm__is_rtl_paragraph and BidiAlgorithm.is_hebrew_number_separator(self.get_char(i)):
                for j in range(run_start, run_end + 1):
                    if not self.get_use_hebrew_separators(j):
                        is_blocked_hebrew_separator = True
                        break

            if not is_blocked_hebrew_separator:
                for j in range(run_start + 1, run_end):
                    self.set_bidi_type(j, number_bidi_type)

        # W5
        i = sequence.start
        while i < sequence.limit:
            if self.get_bidi_type(i) == BidiCharacterType.ET or self.get_bidi_type(i) == BidiCharacterType.BN:
                sequence_contains_only_bn = self.get_bidi_type(i) == BidiCharacterType.BN

                runstart = i
                runlimit = i
                while runlimit < sequence.limit and (
                        self.get_bidi_type(runlimit) == BidiCharacterType.ET or
                        self.get_bidi_type(runlimit) == BidiCharacterType.BN):
                    if self.get_bidi_type(runlimit) != BidiCharacterType.BN:
                        sequence_contains_only_bn = False
                    runlimit += 1

                if not sequence_contains_only_bn:
                    if runstart == sequence.start:
                        t = sequence.start_of_sequence
                    else:
                        t = self.get_bidi_type(runstart - 1)

                    if t != BidiCharacterType.EN:
                        if runlimit == sequence.limit:
                            t = sequence.end_of_sequence
                        else:
                            t = self.get_bidi_type(runlimit)

                    if t == BidiCharacterType.EN:
                        for j in range(runstart, runlimit):
                            self.set_bidi_type(j, BidiCharacterType.EN)

                i = runlimit

            i += 1

        # W6
        for i in range(sequence.start, sequence.limit):
            t = self.get_bidi_type(i)
            if self.is_separator_or_terminator(self.get_bidi_type(i)):
                run_contains_only_bn = t == BidiCharacterType.BN

                run_start = i
                run_limit = i + 1
                while run_limit < sequence.limit and self.is_separator_or_terminator(self.get_bidi_type(run_limit)):
                    if self.get_bidi_type(run_limit) != BidiCharacterType.BN:
                        run_contains_only_bn = False
                    run_limit += 1

                if not run_contains_only_bn:
                    for j in range(run_start, run_limit):
                        self.set_bidi_type(j, BidiCharacterType.ON)

        # W7
        if sequence.start_of_sequence == BidiCharacterType.L:
            t_w7 = BidiCharacterType.L
        else:
            t_w7 = BidiCharacterType.EN
        for i in range(sequence.start, sequence.limit):
            bidi_type = self.get_bidi_type(i)
            if bidi_type == BidiCharacterType.R:
                t_w7 = BidiCharacterType.EN
            elif bidi_type == BidiCharacterType.L:
                t_w7 = BidiCharacterType.L
            elif bidi_type == BidiCharacterType.EN:
                self.set_bidi_type(i, t_w7)

    @staticmethod
    def type_for_level(level: int) -> BidiCharacterType:
        if level % 2 == 0:
            return BidiCharacterType.L
        return BidiCharacterType.R