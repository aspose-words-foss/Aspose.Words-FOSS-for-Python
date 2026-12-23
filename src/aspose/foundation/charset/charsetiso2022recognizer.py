from __future__ import annotations
from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class CharsetISO2022Recognizer(CharsetRecognizer):
    @staticmethod
    def equal_length_sequences(text: list[int], textLen: int, textPos: int, escapeSequences: list[list[int]]) -> int:
        seqLenght = 0
        for seq in escapeSequences:
            if (textLen - textPos) >= len(seq):
                for j in range(1, len(seq)):
                    pos = textPos + j
                    if not (0 <= pos < len(text)):
                        raise IndexOutOfRangeException()
                    if seq[j] == text[pos]:
                        seqLenght += 1
                    else:
                        seqLenght = 0
                    if seqLenght == len(seq):
                        return seqLenght
            seqLenght = 0
        return seqLenght

    @staticmethod
    def match_(text: list[int], textLen: int, escapeSequences: list[list[int]]) -> int:
        i = 0
        hits = 0
        misses = 0
        shifts = 0

        while i < textLen:
            if not (0 <= i < len(text)):
                raise IndexOutOfRangeException()
            if text[i] == 0x1b:
                seqLenght = CharsetISO2022Recognizer.equal_length_sequences(text, textLen, i, escapeSequences)
                if seqLenght > 0:
                    hits += 1
                    i += seqLenght - 1
                else:
                    misses += 1
            if not (0 <= i < len(text)):
                raise IndexOutOfRangeException()
            if text[i] == 0x0e or text[i] == 0x0f:
                # Shift in/out
                shifts += 1
            i += 1

        if hits == 0:
            return 0

        # Initial quality is based on relative proportion of recognized vs.
        #   unrecognized escape sequences.
        #   All good:  quality = 100;
        #   half or less good: quality = 0;
        #   linear inbetween.
        # C# integer division truncates toward zero; Python // floors.
        dividend = 100 * hits - 100 * misses
        divisor = hits + misses
        quality = abs(dividend) // divisor
        if dividend < 0:
            quality = -quality

        # Back off quality if there were too few escape sequences seen.
        #   Include shifts in this computation, so that KR does not get penalized
        #   for having only a single Escape sequence, but many shifts.
        if hits + shifts < 5:
            quality -= (5 - (hits + shifts)) * 10

        if quality < 0:
            quality = 0

        return quality