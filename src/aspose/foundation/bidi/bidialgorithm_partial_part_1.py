from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi import bidirun
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from dotnet.encoding import StringBuilder
else:
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    bidirun = _lazy_import(globals(), 'bidirun', 'aspose.foundation.bidi', 'bidirun')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class BidiAlgorithm_partial_part_1:

    def adjust_level_of_numeric_runs(self) -> None:
        # Split the text into runs of same embedding level and examine each run to find numbers.
        range_start = 0
        range_length = 0
        previous_run_embedding_level = -1
        run_embedding_level = -1
        run_contains_digits = False
        run_contains_letters = False
        run_contains_hebrew_number_separators = False
        # Here we scan one character past the text. An imaginary end-of-array character bounds the last run and allows
        # to process it inside the main loop thus reducing the code duplication.
        data = self._BidiAlgorithm__data
        n = len(data)
        for i in range(n + 1):
            if i < n:
                current_char = self.get_char(i)
                current_embedding_level = self.get_embedding_level(i)
            else:
                # Properties of the imaginary end-of-array character.
                current_char = bidichars.NotAChar
                current_embedding_level = -1

            # Control characters are ignored.
            if self.is_control_char(current_char):
                continue

            # The end of current run is reached. Let's process the run.
            if current_embedding_level != run_embedding_level:
                # If the current run contains a number, we need to correct its embedding level.
                if run_contains_digits and (not run_contains_letters):
                    # Calculate adjacent run levels.
                    leading_level = min(run_embedding_level, previous_run_embedding_level)
                    trailing_level = min(run_embedding_level, current_embedding_level)
                    max_adjacent_level = max(leading_level, trailing_level)

                    # Calculate the new level of the numeric run.
                    # If there are no adjacent runs, keep the number's embedding level unchanged.
                    if max_adjacent_level >= 0:
                        adjusted_embedding_level = min(max_adjacent_level, run_embedding_level)
                    else:
                        adjusted_embedding_level = run_embedding_level

                    # Correct the embedding level of the current run if it has changed.
                    if adjusted_embedding_level != run_embedding_level:
                        for j in range(range_length):
                            self.set_embedding_level(range_start + j, adjusted_embedding_level)

                    # If needed, mark run as containing Hebrew number separators.
                    is_rtl_run = (adjusted_embedding_level % 2) == 1
                    if is_rtl_run and run_contains_hebrew_number_separators:
                        for j in range(range_length):
                            self.set_requires_hebrew_locale(range_start + j, True)

                # Start a new run.
                previous_run_embedding_level = run_embedding_level
                run_embedding_level = current_embedding_level
                range_start = i
                range_length = 0
                run_contains_digits = False
                run_contains_letters = False
                run_contains_hebrew_number_separators = False

            # Append the current character to the current run.
            range_length += 1

            # Numeric runs always have left-to-right direction, so we can skip checks for right-to-left runs.
            is_ltr_run = (run_embedding_level % 2) == 0
            if is_ltr_run:
                # The BiDi type of the character might have been changed by the Bidirectional Algorithm,
                # so we get the original type of the character.
                original_bidi_type = unicodecharacterdataresolver.get_bidi_character_type(current_char)
                if (original_bidi_type == BidiCharacterType.EN) or (original_bidi_type == BidiCharacterType.AN):
                    run_contains_digits = True
                # When common number separators are inside a run with a number, they are treated as a part of that
                # number, not as separate letters.
                #
                # The following characters are number separators from the Unicode point of view. MS Word, however,
                # treat them as such only if run's bidi locale is set to 'he-IL' (see ISO 29500, Annex I, Section I.2,
                # 'lang' element description).
                elif self.is_hebrew_number_separator(current_char):
                    run_contains_hebrew_number_separators = True
                # Althought Unicode defines more number separator characters (CS and ES characters types),
                # some of them are always treated as neutral direction characters (ON) in MS Word.
                elif (current_char != ',') and (current_char != '.') and (current_char != ':') and (current_char != '\u060C'):
                    # Here letters are all characters except digits and number separators (all characters that cannot
                    # be a part of a number).
                    run_contains_letters = True

    @staticmethod
    def arrange_in_visual_order(runs: list[BidiRun]) -> None:
        # We use zero paragraph embedding level that corresponds to LTR paragraph direction, because our renderers
        # move from left to right when they populate the APS model with glyphs.
        BidiAlgorithm_partial_part_1.flattern_embedding_levels(runs, 0)

    @staticmethod
    def flattern_embedding_levels(runs: list[BidiRun], paragraphEmbeddingLevel: int) -> None:

        min_embedding_level = 2147483647
        max_embedding_level = -2147483648
        for run in runs:
            min_embedding_level = min(min_embedding_level, run.level)
            max_embedding_level = max(max_embedding_level, run.level)


        # Flattern nested embeddings one level at a time.
        while max_embedding_level > min_embedding_level:
            range_start = 0
            range_length = 0
            # Find ranges of runs whose order should be reversed at this step.
            # An additional imaginary end-of-array run bounds the last range. This allows to process the last range
            # inside the loop and avoid code duplication.
            for i in range(len(runs) + 1):
                # At this step we reorder runs whose level is higher or equal the maximum allowed level.
                reorder_current_run = (i < len(runs)) and (runs[i].level >= max_embedding_level)

                if reorder_current_run:
                    # This run in inside a range that should be reordered.
                    if range_length == 0:
                        range_start = i
                    range_length += 1
                else:
                    # This run should not be reordered. If there is a preceding range of reorderable runs,
                    # we need to reorder them now.
                    BidiAlgorithm_partial_part_1.reverse_runs(runs, range_start, range_length)
                    range_start = i
                    range_length = 0

            # One more level has been flatterned.
            max_embedding_level -= 1

        # Reverse the order of the runs if implicit text direction does not match the paragraph direction.
        text_direction = min_embedding_level % 2
        paragraph_direction = paragraphEmbeddingLevel % 2
        if text_direction != paragraph_direction:
            BidiAlgorithm_partial_part_1.reverse_runs(runs, 0, len(runs))

    def get_result(self) -> list[BidiRun]:
        from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm

        # Before getting the result, the text must be processed by the bidirectional algorithm.
        if not self._BidiAlgorithm__algorithm_is_applied:
            return []

        result_runs = []

        # Create a mask that filters all character properties relevant to run splitting. By using this mask we can get
        # all the properties at once and store them together in order to simplify their comparison and copying.
        field_masks = BidiAlgorithm._BidiAlgorithm__field_masks
        properties_mask = (
            field_masks[BidiAlgorithm._BidiAlgorithm__embedding_level_field_index]
            | field_masks[BidiAlgorithm._BidiAlgorithm__source_run_index_field_index]
            | field_masks[BidiAlgorithm._BidiAlgorithm__requires_hebrew_locale_field_index]
        )

        data = self._BidiAlgorithm__data
        n = len(data)
        range_char_properties = 0
        range_start_index = 0
        range_text = StringBuilder()
        # Here we scan one character past the end of text. The extra end-of-text character closes the last run and
        # allows to process it inside the loop thus reducing the code duplication.
        for i in range(n + 1):
            if i < n:
                current_char = self.get_char(i)
            else:
                # An arbitrary non-control character. It won't be written to the result anyway.
                current_char = bidichars.NotAChar

            # Skip normal control characters.
            # The end-of-text character is guaranteed to be non-control and it is never skipped.
            if self.is_control_char(current_char):
                continue

            # Get all relevant character properties.
            # Make sure properties of the end-of-text character differ from properties of the preceding character
            # in order to close the last run.
            if i >= n:
                current_char_properties = ~range_char_properties
            else:
                current_char_properties = data[i] & properties_mask

            if current_char_properties != range_char_properties:
                if range_text.length > 0:
                    new_run = bidirun.BidiRun(
                        range_text.to_string(),
                        self.get_embedding_level(range_start_index),
                        self.get_source_run_index(range_start_index))

                    new_run.bidi_character_type = self.get_bidi_type(range_start_index)

                    if self.get_requires_hebrew_locale(range_start_index):
                        new_run.is_number = True
                        new_run.has_hebrew_number_separators = True
                    result_runs.append(new_run)
                range_char_properties = current_char_properties
                range_start_index = i
                range_text.length = 0
            range_text.append(current_char)

        result = result_runs
        if self._BidiAlgorithm__convert_to_ms_word_order:
            BidiAlgorithm_partial_part_1.flattern_embedding_levels(
                result, self._BidiAlgorithm__paragraph_embedding_level)
        return result

    @staticmethod
    def is_hebrew_number_separator(c: str) -> bool:
        return (c == '+') or (c == '-') or (c == '/')

    @staticmethod
    def reverse_runs(runs: list[BidiRun], start: int, length: int) -> None:

        if length <= 1:
            # Nothing to reverse.
            return

        # Reorder runs into a temporary array. We cannot just call Array.Reverse(),
        # because we have process adjacent runs having same direction in a special way.
        reordered_runs = [None] * length
        range_start = start
        range_length = 0
        # Meaning of values: 0 - LTR; 1 - RTL; -1 (and any other) - none (not initialized).
        range_direction = -1
        # Here we process an imaginary out-of-array element that bounds the last range.
        # This allows to process the last range inside the cycle and prevent code duplication.
        for i in range(length + 1):
            same_direction = (i < length) and ((runs[start + i].level % 2) == range_direction)
            if same_direction:
                range_length += 1
            else:
                destination_index = len(reordered_runs) - (range_start - start) - range_length
                if range_length == 1:
                    reordered_runs[destination_index] = runs[range_start]
                elif range_length > 1:
                    for k in range(range_length):
                        reordered_runs[destination_index + k] = runs[range_start + k]
                range_start = start + i
                range_length = 1
                if range_start < len(runs):
                    range_direction = runs[range_start].level % 2
                else:
                    range_direction = -1

        # Copy the reordered runs back to the main array.
        for k in range(length):
            runs[start + k] = reordered_runs[k]