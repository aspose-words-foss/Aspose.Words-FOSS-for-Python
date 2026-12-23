from __future__ import annotations
from aspose.foundation.bidi.bidialgorithm_partial_part_1 import BidiAlgorithm_partial_part_1
from aspose.foundation.bidi.bidialgorithm_partial_part_2 import BidiAlgorithm_partial_part_2
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi import bidicharactermirrorresolver
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi.bidilevel import BidiLevel
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
    from aspose.foundation.bidi.bidisourcerun import BidiSourceRun
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    bidicharactermirrorresolver = _lazy_import(globals(), 'bidicharactermirrorresolver', 'aspose.foundation.bidi', 'bidicharactermirrorresolver')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    BidiLevel = _lazy_import(globals(), 'BidiLevel', 'aspose.foundation.bidi.bidilevel', 'BidiLevel')
    BidiLevelList = _lazy_import(globals(), 'BidiLevelList', 'aspose.foundation.bidi.bidilevellist', 'BidiLevelList')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def _utf16_units(text: str) -> list[int]:
    raw = text.encode("utf-16-le", "surrogatepass")
    return [raw[k] | (raw[k + 1] << 8) for k in range(0, len(raw), 2)]


class BidiAlgorithm(BidiAlgorithm_partial_part_1, BidiAlgorithm_partial_part_2):
    __field_masks: list[int]
    __field_shifts: list[int]
    __char_field_index: int = 0
    __requires_hebrew_locale_field_index: int = 1
    __bidi_type_field_index: int = 2
    __embedding_level_field_index: int = 3
    __use_hebrew_separators_field_index: int = 4
    __source_run_index_field_index: int = 5

    @classmethod
    def _static_init(cls) -> None:
        field_count = 6
        field_offsets_and_lengths = [[0, 16], [16, 1], [17, 7], [24, 8], [32, 1], [33, 31]]

        cls.__field_masks = [0] * field_count
        cls.__field_shifts = [0] * field_count

        free_block_offset = 0
        for field_index in range(field_count):
            field_offset = field_offsets_and_lengths[field_index][0]
            field_length = field_offsets_and_lengths[field_index][1]


            shift = 64 - (field_offset + field_length)
            mask = (((1 << field_length) - 1) << shift) & 0xFFFFFFFFFFFFFFFF
            if mask >= (1 << 63):
                mask -= 1 << 64

            cls.__field_masks[field_index] = mask
            cls.__field_shifts[field_index] = shift

            free_block_offset = field_offset + field_length

    def __init__(self, sourceRuns: list[BidiSourceRun], isRtlParagraph: bool, isVisuallyOrdered: bool, convertToMsWordOrder: bool) -> None:
        self.__data: list[int] = []
        self.__algorithm_is_applied = False
        self.__has_nsm = False
        self.__has_arabic = False

        self.__convert_visual_to_logical_order = isVisuallyOrdered
        self.__convert_to_ms_word_order = convertToMsWordOrder
        self.__is_rtl_paragraph = isRtlParagraph

        self.__paragraph_embedding_level = 1 if (isRtlParagraph or self.__convert_visual_to_logical_order) else 0

        reverse_run_order = self.__convert_visual_to_logical_order and isRtlParagraph

        self.initialize(sourceRuns, reverse_run_order)

    def convert_visual_to_logical_order(self) -> None:
        n = len(self.__data)
        converted_data = [0] * n

        run_start_index = 0
        run_length = 0
        run_embedding_level = -1
        for i in range(n + 1):
            current_embedding_level = self.get_embedding_level(i) if i < n else -1

            if current_embedding_level != run_embedding_level:
                if run_length > 0:
                    is_rtl_run = (run_embedding_level % 2) == 1
                    if is_rtl_run:
                        self.__data[run_start_index:run_start_index + run_length] = \
                            self.__data[run_start_index:run_start_index + run_length][::-1]

                        for j in range(run_start_index, run_start_index + run_length):
                            original_char = self.get_char(j)
                            mirrored_char = bidicharactermirrorresolver.get_bidi_character_mirror(original_char)
                            if mirrored_char != original_char:
                                self.set_char(j, mirrored_char)

                    destination_index = n - i
                    for k in range(run_length):
                        converted_data[destination_index + k] = self.__data[run_start_index + k]

                run_embedding_level = current_embedding_level
                run_start_index = i
                run_length = 0

            run_length += 1

        self.__data = converted_data

    def get_bidi_type(self, index: int) -> BidiCharacterType:
        return BidiCharacterType(self.get_field_value(index, self.__bidi_type_field_index))

    def get_char(self, index: int) -> str:
        return chr(self.get_field_value(index, self.__char_field_index))

    def get_embedding_level(self, index: int) -> int:
        return int(self.get_field_value(index, self.__embedding_level_field_index))

    def get_field_value(self, index: int, fieldIndex: int) -> int:
        mask = BidiAlgorithm.__field_masks[fieldIndex] & 0xFFFFFFFFFFFFFFFF
        shift = BidiAlgorithm.__field_shifts[fieldIndex]
        return (self.__data[index] & mask) >> shift

    @staticmethod
    def get_opening_control_char(level: BidiLevel) -> str:
        if level == BidiLevel.EmbedLtr:
            return bidichars.LRE
        elif level == BidiLevel.EmbedRtl:
            return bidichars.RLE
        else:
            raise ArgumentOutOfRangeException("level")

    def get_requires_hebrew_locale(self, index: int) -> bool:
        return self.get_field_value(index, self.__requires_hebrew_locale_field_index) != 0

    def get_source_run_index(self, index: int) -> int:
        return int(self.get_field_value(index, self.__source_run_index_field_index))

    @staticmethod
    def get_trailing_control_characters(levels: BidiLevelList) -> list[str]:
        return BidiAlgorithm.get_transition_control_characters(levels, BidiLevelList())

    @staticmethod
    def get_transition_control_characters(fromLevels: BidiLevelList, toLevels: BidiLevelList) -> list[str]:

        match_count = 0
        while ((match_count < fromLevels.length) and
               (match_count < toLevels.length) and
               (fromLevels[match_count] == toLevels[match_count])):
            match_count += 1

        result_length = (fromLevels.length - match_count) + (toLevels.length - match_count)
        result = ['\0'] * result_length
        result_index = 0

        for j in range(match_count, fromLevels.length):
            result[result_index] = bidichars.PDF
            result_index += 1

        for j in range(match_count, toLevels.length):
            result[result_index] = BidiAlgorithm.get_opening_control_char(toLevels[j])
            result_index += 1

        return result

    def get_use_hebrew_separators(self, index: int) -> bool:
        return self.get_field_value(index, self.__use_hebrew_separators_field_index) != 0

    def initialize(self, sourceRuns: list[BidiSourceRun], reverseRunOrder: bool) -> None:

        active_levels = BidiLevelList()
        text_length = 0
        for i in range(len(sourceRuns)):
            run = sourceRuns[i]
            text_length += len(_utf16_units(run.text))
            text_length += len(BidiAlgorithm.get_transition_control_characters(active_levels, run.levels))
            active_levels = run.levels
        text_length += len(BidiAlgorithm.get_trailing_control_characters(active_levels))

        self.__data = [0] * text_length

        active_levels = BidiLevelList()
        char_index = 0
        for i in range(len(sourceRuns)):
            run_index = (len(sourceRuns) - i - 1) if reverseRunOrder else i
            run = sourceRuns[run_index]

            for control_char in BidiAlgorithm.get_transition_control_characters(active_levels, run.levels):
                self.initialize_char(char_index, control_char, run_index)
                char_index += 1
            active_levels = run.levels

            units = _utf16_units(run.text)
            for j in range(len(units)):
                self.initialize_char(char_index, chr(units[j]), run_index,
                                     run.use_hebrew_number_separators, run.ignore_bidi_type_et)
                char_index += 1

        for control_char in BidiAlgorithm.get_trailing_control_characters(active_levels):
            self.initialize_char(char_index, control_char, len(sourceRuns) - 1)
            char_index += 1

    @overload
    def initialize_char(self, index: int, c: str, sourceRunIndex: int, /) -> None: ...
    @overload
    def initialize_char(self, index: int, c: str, sourceRunIndex: int, useHebrewSeparators: bool, ignoreBidiTypeET: bool, /) -> None: ...
    def initialize_char(self, index: int, c: str, sourceRunIndex: int, useHebrewSeparators: bool = ..., ignoreBidiTypeET: bool = ..., /) -> None:
        if useHebrewSeparators is ...:
            useHebrewSeparators = True
        if ignoreBidiTypeET is ...:
            ignoreBidiTypeET = False

        self.set_char(index, c)

        bidi_type = unicodecharacterdataresolver.get_bidi_character_type(c)

        if self.__is_rtl_paragraph and bidi_type == BidiCharacterType.ET and ignoreBidiTypeET:
            bidi_type = BidiCharacterType.ON

        self.set_bidi_type(index, bidi_type)
        self.set_embedding_level(index, 0)
        self.set_source_run_index(index, sourceRunIndex)
        self.set_use_hebrew_separators(index, useHebrewSeparators)

        if (bidi_type == BidiCharacterType.AL) or (bidi_type == BidiCharacterType.AN):
            self.__has_arabic = True
        if bidi_type == BidiCharacterType.NSM:
            self.__has_nsm = True

    @staticmethod
    def is_control_char(c: str) -> bool:
        return ((c == bidichars.LRE) or
                (c == bidichars.RLE) or
                (c == bidichars.LRO) or
                (c == bidichars.RLO) or
                (c == bidichars.PDF))

    class Sequence:
        def __init__(self, start: int, limit: int, startOfSequence: BidiCharacterType, endOfSequence: BidiCharacterType, embeddingLevel: int) -> None:

            self.__start: int = start
            self.__limit: int = limit
            self.__start_of_sequence: BidiCharacterType = startOfSequence
            self.__end_of_sequence: BidiCharacterType = endOfSequence
            self.__embedding_level: int = embeddingLevel

        @property
        def embedding_level(self) -> int:
            return self.__embedding_level

        @property
        def end_of_sequence(self) -> BidiCharacterType:
            return self.__end_of_sequence

        @property
        def limit(self) -> int:
            return self.__limit

        @property
        def start(self) -> int:
            return self.__start

        @property
        def start_of_sequence(self) -> BidiCharacterType:
            return self.__start_of_sequence

    def set_bidi_type(self, index: int, bidiCharacterType: BidiCharacterType) -> None:
        self.set_field_value(index, self.__bidi_type_field_index, int(bidiCharacterType))

    def set_char(self, index: int, c: str) -> None:
        self.set_field_value(index, self.__char_field_index, ord(c))

    def set_embedding_level(self, index: int, embeddingLevel: int) -> None:
        self.set_field_value(index, self.__embedding_level_field_index, int(embeddingLevel))

    def set_field_value(self, index: int, fieldIndex: int, value: int) -> None:
        mask_signed = BidiAlgorithm.__field_masks[fieldIndex]
        shift = BidiAlgorithm.__field_shifts[fieldIndex]


        mask = mask_signed & 0xFFFFFFFFFFFFFFFF
        old_value = self.__data[index]
        new_field_value = ((value << shift) & 0xFFFFFFFFFFFFFFFF) & mask
        self.__data[index] = old_value ^ ((old_value ^ new_field_value) & mask)

    def set_requires_hebrew_locale(self, index: int, value: bool) -> None:
        self.set_field_value(index, self.__requires_hebrew_locale_field_index, 1 if value else 0)

    def set_source_run_index(self, index: int, sourceRunIndex: int) -> None:
        self.set_field_value(index, self.__source_run_index_field_index, int(sourceRunIndex))

    def set_use_hebrew_separators(self, index: int, value: bool) -> None:
        self.set_field_value(index, self.__use_hebrew_separators_field_index, 1 if value else 0)


BidiAlgorithm._static_init()