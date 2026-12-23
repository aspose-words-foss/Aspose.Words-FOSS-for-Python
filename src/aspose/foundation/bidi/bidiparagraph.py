from __future__ import annotations
from aspose.foundation.bidi.bidiparagraph_partial_part_1 import BidiParagraph_partial_part_1
from aspose.foundation.bidi.bidiparagraph_partial_part_2 import BidiParagraph_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from dotnet.encoding import StringBuilder
    from aspose.foundation.bidi.bidichardata import BidiCharData
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.bidi.ibidiparagraphchardatamodifier import IBidiParagraphCharDataModifier
    from aspose.foundation.bidi.unicodecanonicalclass import UnicodeCanonicalClass
    from aspose.foundation.bidi.unicodedecompositiontype import UnicodeDecompositionType
else:
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiRun = _lazy_import(globals(), 'BidiRun', 'aspose.foundation.bidi.bidirun', 'BidiRun')
    UnicodeCanonicalClass = _lazy_import(globals(), 'UnicodeCanonicalClass', 'aspose.foundation.bidi.unicodecanonicalclass', 'UnicodeCanonicalClass')
    UnicodeDecompositionType = _lazy_import(globals(), 'UnicodeDecompositionType', 'aspose.foundation.bidi.unicodedecompositiontype', 'UnicodeDecompositionType')


class BidiParagraph(BidiParagraph_partial_part_1, BidiParagraph_partial_part_2):

    def __init__(self, text: str, embeddingLevel: int, calcRunsCharDataModifier: IBidiParagraphCharDataModifier) -> None:
        self.__original_text: str = text
        self.__text: str = text
        self.__bidi_text: str = None
        self.__paragraph_separator: str = ""
        self.__embedding_level: int = 0
        self.__embedding_level_to_set: int = embeddingLevel
        self.__calc_runs_char_data_modifier: IBidiParagraphCharDataModifier = calcRunsCharDataModifier
        self.__text_data: list[BidiCharData] = None
        self.__has_arabic: bool = False
        self.__has_ns_ms: bool = False
        self.__bidi_runs: list[BidiRun] = None
        self.__valid_et: list[BidiCharacterType] = [BidiCharacterType.ET]
        self.__valid_bs_ws_on: list[BidiCharacterType] = [
            BidiCharacterType.B,
            BidiCharacterType.S,
            BidiCharacterType.WS,
            BidiCharacterType.ON,
        ]

    def adjust_level_of_numbers(self) -> None:
        runs = self.__bidi_runs

        # Override embedding levels of runs containing numbers.
        for i in range(len(runs)):
            run = runs[i]
            if not run.is_number:
                continue

            # Calculate adjacent run levels.
            leading_level = min(runs[i - 1].level, run.level) if i > 0 else -1
            trailing_level = min(runs[i + 1].level, run.level) if (i + 1) < len(runs) else -1
            adjusted_level = max(leading_level, trailing_level)

            # Correct the embedding level of the current run if it has changed.
            # If there are no adjacent runs, keep the number's embedding level unchanged.
            if adjusted_level >= 0 and adjusted_level != run.level:
                adjusted_run = BidiRun(run.text, adjusted_level)
                adjusted_run.is_number = run.is_number
                adjusted_run.has_hebrew_number_separators = run.has_hebrew_number_separators
                runs[i] = adjusted_run

    def calc_bidi_runs(self) -> None:
        if self.__calc_runs_char_data_modifier is not None:
            self.__calc_runs_char_data_modifier.modify(self, self.__text_data)

        control_chars = "\u200F\u202B\u202E\u200E\u202A\u202D\u202C"
        temp_level = -1
        temp_text = StringBuilder()
        self.__bidi_runs = []
        for i in range(len(self.__text_data)):
            if control_chars.find(self.__text_data[i].char) == -1:
                if (self.__text_data[i].emb_level != temp_level) or (temp_level == -1):
                    if temp_level != -1:
                        self.__bidi_runs.append(BidiRun(temp_text.to_string(), temp_level))
                    temp_text.length = 0
                    temp_level = self.__text_data[i].emb_level
                temp_text.append(self.__text_data[i].char)
        self.__bidi_runs.append(BidiRun(temp_text.to_string(), temp_level))

    @property
    def embedding_level(self) -> int:
        return self.__embedding_level

    def find_run_limit(self, index: int, limit: int, validSet: list[BidiCharacterType]) -> int:
        index -= 1
        while True:
            index += 1
            if not (index < limit):
                break
            t = self.__text_data[index].char_type
            found = False
            i = 0
            while i < len(validSet) and not found:
                if t == validSet[i]:
                    found = True
                i += 1

            if not found:
                return index  # didn't find a match in validSet
        return limit

    @staticmethod
    def get_recursive_decomposition(canonical: bool, ch: str, builder: StringBuilder) -> None:
        decomp = unicodecharacterdataresolver.get_unicode_decomposition_mapping(ch)
        if decomp is not None and not (
            canonical
            and unicodecharacterdataresolver.get_unicode_decomposition_type(ch) != UnicodeDecompositionType.None_
        ):
            for i in range(len(decomp)):
                BidiParagraph.get_recursive_decomposition(canonical, decomp[i], builder)
        else:
            # if no decomp, append
            builder.append(ch)

    @staticmethod
    def internal_compose(decomposedText: list[str]) -> str:
        if len(decomposedText) == 0:
            return ""

        result = [""] * len(decomposedText)

        starter_pos = 0
        result_length = 1
        result[0] = decomposedText[0]
        starter_ch = decomposedText[0]

        last_class = unicodecharacterdataresolver.get_unicode_canonical_class(starter_ch)

        if last_class != UnicodeCanonicalClass.NR:
            last_class = 256  # fix for strings staring with a combining mark

        # Loop on the decomposed characters, combining where possible
        for i in range(1, len(decomposedText)):
            ch = decomposedText[i]
            ch_class = unicodecharacterdataresolver.get_unicode_canonical_class(ch)
            composite = unicodecharacterdataresolver.compose(starter_ch, ch)
            compose_type = unicodecharacterdataresolver.get_unicode_decomposition_type(composite)

            if (
                compose_type == UnicodeDecompositionType.None_
                and composite != bidichars.NotAChar
                and ((last_class < ch_class) or (last_class == UnicodeCanonicalClass.NR))
            ):
                result[starter_pos] = composite
                # we know that we will only be replacing non-supplementaries by non-supplementaries
                # so we don't have to adjust the decompPos
                starter_ch = composite
            else:
                if ch_class == UnicodeCanonicalClass.NR:
                    starter_pos = result_length
                    starter_ch = ch
                last_class = ch_class

                result[result_length] = ch
                result_length += 1

        return "".join(result[:result_length])

    def internal_decompose(self, canonicalDecomposition: bool) -> list[str]:
        target = StringBuilder()
        buffer = StringBuilder()

        self.__has_arabic = False
        self.__has_ns_ms = False

        for i in range(len(self.__text)):
            ct = unicodecharacterdataresolver.get_bidi_character_type(self.__text[i])
            self.__has_arabic = self.__has_arabic or ((ct == BidiCharacterType.AL) or (ct == BidiCharacterType.AN))
            self.__has_ns_ms = self.__has_ns_ms or (ct == BidiCharacterType.NSM)

            buffer.length = 0
            BidiParagraph.get_recursive_decomposition(canonicalDecomposition, self.__text[i], buffer)
            # add all of the characters in the decomposition.
            # (may be just the original character, if there was
            # no decomposition mapping)

            for j in range(buffer.length):
                ch = buffer[j]
                ch_class = unicodecharacterdataresolver.get_unicode_canonical_class(ch)
                k = target.length  # insertion point
                if ch_class != UnicodeCanonicalClass.NR:
                    # bubble-sort combining marks as necessary
                    while k > 0:
                        ch2 = target[k - 1]
                        if unicodecharacterdataresolver.get_unicode_canonical_class(ch2) <= ch_class:
                            break
                        k -= 1

                # Performance optimization. sb.Append(ch) works faster than sb.Insert(sb.Length, ch).
                if target.length == k:
                    target.append(ch)
                else:
                    target.insert(k, ch)
        return list(target.to_string())

    @staticmethod
    def is_multi_paragraph_string(logicalString: str) -> bool:
        for c in logicalString:
            if unicodecharacterdataresolver.get_bidi_character_type(c) == BidiCharacterType.B:
                return True

        return False

    def join_similar_runs(self) -> None:
        runs = self.__bidi_runs

        if len(runs) <= 1:
            # Nothing to join.
            return

        joined_runs: list[BidiRun] = []

        range_start = 0
        range_length = 0
        range_level = runs[0].level
        range_requires_hebrew_locale_bi = runs[0].requires_hebrew_locale_bi

        # Here we scan one run past the run count. An imaginary end-of-list run bounds the last run range and allows
        # to process it inside the main loop thus reducing the code duplication.
        for i in range(len(runs) + 1):
            run_level = runs[i].level if i < len(runs) else -1
            run_requires_hebrew_locale_bi = (i < len(runs)) and runs[i].requires_hebrew_locale_bi

            if (run_level != range_level) or (run_requires_hebrew_locale_bi != range_requires_hebrew_locale_bi):
                if range_length == 1:
                    joined_runs.append(runs[range_start])
                else:
                    joined_text = StringBuilder()
                    for j in range(range_start, range_start + range_length):
                        joined_text.append(runs[j].text)
                    joined_runs.append(BidiRun(joined_text.to_string(), range_level))
                range_start = i
                range_length = 0
                range_level = run_level
                range_requires_hebrew_locale_bi = run_requires_hebrew_locale_bi
            range_length += 1

        self.__bidi_runs = joined_runs

    def mark_numbers(self) -> None:

        for run in self.__bidi_runs:
            has_digits = False
            has_letters = False
            has_hebrew_number_separators = False
            for c in run.text:
                char_type = unicodecharacterdataresolver.get_bidi_character_type(c)

                if (char_type == BidiCharacterType.EN) or (char_type == BidiCharacterType.AN):
                    has_digits = True
                # When common number separators are inside a run with a number, they are treated as a part of that number,
                # not as separate letters.
                #
                # The following characters are number separators from the Unicode point of view. MS Word, however, treat
                # them as such only if run's bidi locale is set to 'he-IL' (see ISO 29500, Annex I, Section I.2,
                # 'lang' element description).
                elif c in ('+', '-', '/'):
                    has_hebrew_number_separators = True
                # Althought Unicode defines more number separator characters (CS and ES characters types),
                # some of them are always treated as neutral direction characters (ON) in MS Word.
                elif c not in (',', '.', ':', '\u060C'):
                    # Here letters are all characters except digits and number separators (all characters that cannot be
                    # a part of a number).
                    has_letters = True

            run.is_number = has_digits and not has_letters
            run.has_hebrew_number_separators = has_hebrew_number_separators

    def normalize_text(self, canonicalNormalization: bool) -> None:
        chars = self.internal_decompose(canonicalNormalization)
        self.__text = BidiParagraph.internal_compose(chars)

    def recalculate_paragraph_embedding_level(self) -> None:
        # HL1.    Override P3, and set the paragraph embedding level explicitly.
        # A higher-level protocol may set any paragraph level.
        # This can be done on the basis of the context, such as on a table cell, paragraph, document, or system level.
        # (P2 may be skipped if P3 is overridden).
        # Note that this does not allow a higher-level protocol to override the limit specified in BD2.
        # A higher-level protocol may apply rules equivalent to P2 and P3
        # but default to level 1 (RTL) rather than 0 (LTR) to match overall RTL context.
        # A higher-level protocol may use an entirely different algorithm that heuristically auto-detects
        # the paragraph embedding level based on the paragraph text and its context.
        # For example, it could base it on whether there are more RTL characters in the text than LTR.
        # As another example, when the paragraph contains no strong characters,
        # its direction could be determined by the levels of the paragraphs before and after.
        if self.__embedding_level_to_set != -1:
            self.__embedding_level = self.__embedding_level_to_set & 0xFF
            return

        for i in range(len(self.__text)):
            c_type = unicodecharacterdataresolver.get_bidi_character_type(self.__text[i])
            if c_type == BidiCharacterType.R or c_type == BidiCharacterType.AL:
                self.__embedding_level = 1
                break
            elif c_type == BidiCharacterType.L:
                break

    def resolve_implicit_types(self, start: int, limit: int, level: int) -> None:
        # I1. For all characters with an even (left-to-right) embedding direction, those of type R go up one level and those of type AN or EN go up two levels.
        # I2. For all characters with an odd (right-to-left) embedding direction, those of type L, EN or AN go up one level.

        if (level & 1) == 0:  # even level
            for i in range(start, limit):
                t = self.__text_data[i].char_type
                # Rule I1.
                if t == BidiCharacterType.R:
                    self.__text_data[i].emb_level = self.__text_data[i].emb_level + 1
                elif t == BidiCharacterType.AN or t == BidiCharacterType.EN:
                    self.__text_data[i].emb_level = self.__text_data[i].emb_level + 2
        else:  # odd level
            for i in range(start, limit):
                t = self.__text_data[i].char_type
                # Rule I2.
                if t == BidiCharacterType.L or t == BidiCharacterType.AN or t == BidiCharacterType.EN:
                    self.__text_data[i].emb_level = self.__text_data[i].emb_level + 1

    def resolve_neutral_types(self, start: int, limit: int, sor: BidiCharacterType, eor: BidiCharacterType, level: int) -> None:
        # N1. A sequence of neutrals takes the direction of the surrounding strong text if the text on both sides has the same direction.
        #     European and Arabic numbers act as if they were R in terms of their influence on neutrals.
        #     Start-of-level-run (sor) and end-of-level-run (eor) are used at level run boundaries.
        # N2. Any remaining neutrals take the embedding direction.

        i = start
        while i < limit:
            t = self.__text_data[i].char_type
            if t == BidiCharacterType.WS or t == BidiCharacterType.ON or t == BidiCharacterType.B or t == BidiCharacterType.S:
                # find bounds of run of neutrals
                runstart = i
                runlimit = self.find_run_limit(runstart, limit, self.__valid_bs_ws_on)

                # determine effective types at ends of run
                if runstart == start:
                    leading_type = sor
                else:
                    leading_type = self.__text_data[runstart - 1].char_type
                    if leading_type == BidiCharacterType.AN or leading_type == BidiCharacterType.EN:
                        leading_type = BidiCharacterType.R

                if runlimit == limit:
                    trailing_type = eor
                else:
                    trailing_type = self.__text_data[runlimit].char_type
                    if trailing_type == BidiCharacterType.AN or trailing_type == BidiCharacterType.EN:
                        trailing_type = BidiCharacterType.R

                if leading_type == trailing_type:
                    # Rule N1.
                    resolved_type = leading_type
                else:
                    # Rule N2.
                    # Notice the embedding level of the run is used, not
                    # the paragraph embedding level.
                    resolved_type = BidiParagraph.type_for_level(level)

                self.set_types(runstart, runlimit, resolved_type)

                # skip over run of (former) neutrals
                i = runlimit

            i += 1

    def set_types(self, start: int, limit: int, newType: BidiCharacterType) -> None:
        for i in range(start, limit):
            self.__text_data[i].char_type = newType

    @property
    def text(self) -> str:
        return self.__original_text

    @staticmethod
    def type_for_level(level: int) -> BidiCharacterType:
        return BidiCharacterType.L if (level & 1) == 0 else BidiCharacterType.R