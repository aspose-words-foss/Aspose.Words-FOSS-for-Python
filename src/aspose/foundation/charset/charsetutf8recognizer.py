from __future__ import annotations
from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetUTF8Recognizer(CharsetRecognizer):
    def get_name(self) -> str:
        return "UTF-8"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        num_valid = 0
        num_invalid = 0
        confidence = 0

        # WORDSNET-27863 Use specially prepared InputBytes array insted of RawInput bytes.
        input_bytes = det.get_input_bytes()
        # Scan for multibyte sequences.
        # The C# for loop is a while loop here: its body moves i on by hand,
        # and every continue below moves it on first.
        i = 0
        while i < det.get_input_len():
            b = input_bytes[i]
            if (b & 0x80) == 0:
                # ASCII
                i += 1
                continue

            # High bit on char found.  Figure out how long the sequence should be.
            if (b & 0xE0) == 0xC0:
                trail_bytes = 1
            elif (b & 0xF0) == 0xE0:
                trail_bytes = 2
            elif (b & 0xF8) == 0xF0:
                trail_bytes = 3
            else:
                num_invalid += 1
                i += 1
                continue

            # Verify that we've got the right number of trail bytes in the sequence.
            while True:
                i += 1
                if i >= len(input_bytes):
                    break

                b = input_bytes[i]
                if (b & 0xC0) != 0x80:
                    num_invalid += 1
                    break

                trail_bytes -= 1
                if trail_bytes == 0:
                    num_valid += 1
                    break

            i += 1

        raw_input = det.get_raw_input()
        has_bom = (
            (det.get_raw_length() >= 3)
            and (raw_input[0] == 0xEF)
            and (raw_input[1] == 0xBB)
            and (raw_input[2] == 0xBF)
        )

        # Cook up some sort of confidence score, based on presence of a BOM and
        # the existence of valid and/or invalid multibyte sequences.
        if has_bom and num_invalid == 0:
            confidence = 100
        elif has_bom and num_valid > num_invalid * 10:
            confidence = 80
        elif num_valid > 3 and num_invalid == 0:
            confidence = 100
        elif num_valid > 0 and num_invalid == 0:
            confidence = 80
        elif num_valid == 0 and num_invalid == 0:
            # Plain ASCII. Confidence must be > 10, it's more likely than UTF-16, which accepts ASCII with confidence = 10.
            # TODO: add plain ASCII as an explicitly detected type.
            confidence = 15
        elif num_valid > num_invalid * 10:
            # Probably corrupt utf-8 data.  Valid sequences aren't likely by chance.
            confidence = 25

        return None if confidence == 0 else CharsetMatch(self, confidence)