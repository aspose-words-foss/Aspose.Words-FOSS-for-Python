from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi.arabicshapejoiningtype import ArabicShapeJoiningType
    from dotnet.encoding import StringBuilder
    from aspose.foundation.bidi.letterform import LetterForm
    from aspose.foundation.bidi.unicodearabicshapingresolver import get_arabic_character_by_letter_form
    from aspose.foundation.bidi.unicodearabicshapingresolver import get_arabic_shape_joining_type
else:
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    ArabicShapeJoiningType = _lazy_import(globals(), 'ArabicShapeJoiningType', 'aspose.foundation.bidi.arabicshapejoiningtype', 'ArabicShapeJoiningType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    LetterForm = _lazy_import(globals(), 'LetterForm', 'aspose.foundation.bidi.letterform', 'LetterForm')
    get_arabic_character_by_letter_form = _lazy_import(globals(), 'get_arabic_character_by_letter_form', 'aspose.foundation.bidi.unicodearabicshapingresolver', 'get_arabic_character_by_letter_form')
    get_arabic_shape_joining_type = _lazy_import(globals(), 'get_arabic_shape_joining_type', 'aspose.foundation.bidi.unicodearabicshapingresolver', 'get_arabic_shape_joining_type')


class BidiParagraph_partial_part_1:
    @staticmethod
    def perform_arabic_shaping(text: str) -> str:
        # C# counts and indexes a string in UTF-16 code units: split the text into them.
        units = []
        for code_point in text:
            value = ord(code_point)
            if value > 0xFFFF:
                value -= 0x10000
                units.append(chr(0xD800 + (value >> 10)))
                units.append(chr(0xDC00 + (value & 0x3FF)))
            else:
                units.append(code_point)
        count = len(units)

        letter_forms = [LetterForm.Isolated] * count
        last_jt = ArabicShapeJoiningType.U
        last_form = LetterForm.Isolated
        last_pos = 0

        for curr_pos in range(count):
            ch = units[curr_pos]
            jt = get_arabic_shape_joining_type(ch)
            if (
                jt in (ArabicShapeJoiningType.R, ArabicShapeJoiningType.D, ArabicShapeJoiningType.C)
                and last_jt in (ArabicShapeJoiningType.L, ArabicShapeJoiningType.D, ArabicShapeJoiningType.C)
            ):
                if last_form == LetterForm.Isolated and (
                    last_jt == ArabicShapeJoiningType.D or last_jt == ArabicShapeJoiningType.L
                ):
                    letter_forms[last_pos] = LetterForm.Initial
                elif last_form == LetterForm.Final and last_jt == ArabicShapeJoiningType.D:
                    letter_forms[last_pos] = LetterForm.Medial
                letter_forms[curr_pos] = LetterForm.Final
                last_form = LetterForm.Final
                last_jt = jt
                last_pos = curr_pos
            elif jt != ArabicShapeJoiningType.T:
                letter_forms[curr_pos] = LetterForm.Isolated
                last_form = LetterForm.Isolated
                last_jt = jt
                last_pos = curr_pos
            else:
                letter_forms[curr_pos] = LetterForm.Isolated

        last_char = bidichars.NotAChar
        last_pos = 0
        insert_pos = 0

        sb = StringBuilder()

        for curr_pos in range(count):
            ch = units[curr_pos]
            jt = get_arabic_shape_joining_type(ch)

            if (
                last_char == bidichars.ARABIC_LAM
                and ch != bidichars.ARABIC_ALEF
                and ch != bidichars.ARABIC_ALEF_MADDA_ABOVE
                and ch != bidichars.ARABIC_ALEF_HAMZA_ABOVE
                and ch != bidichars.ARABIC_ALEF_HAMZA_BELOW
                and jt != ArabicShapeJoiningType.T
            ):
                last_char = bidichars.NotAChar
            elif ch == bidichars.ARABIC_LAM:
                last_char = ch
                last_pos = curr_pos
                insert_pos = sb.length

            if last_char == bidichars.ARABIC_LAM:
                if letter_forms[last_pos] == LetterForm.Medial:
                    if ch == bidichars.ARABIC_ALEF:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_FINAL
                        continue
                    if ch == bidichars.ARABIC_ALEF_MADDA_ABOVE:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_MADDA_ABOVE_FINAL
                        continue
                    if ch == bidichars.ARABIC_ALEF_HAMZA_ABOVE:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_HAMZA_ABOVE_FINAL
                        continue
                    if ch == bidichars.ARABIC_ALEF_HAMZA_BELOW:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_HAMZA_BELOW_FINAL
                        continue
                elif letter_forms[last_pos] == LetterForm.Initial:
                    if ch == bidichars.ARABIC_ALEF:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_ISOLATED
                        continue
                    if ch == bidichars.ARABIC_ALEF_MADDA_ABOVE:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_MADDA_ABOVE_ISOLATED
                        continue
                    if ch == bidichars.ARABIC_ALEF_HAMZA_ABOVE:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_HAMZA_ABOVE_ISOLATED
                        continue
                    if ch == bidichars.ARABIC_ALEF_HAMZA_BELOW:
                        sb[insert_pos] = bidichars.ARABIC_LAM_ALEF_HAMZA_BELOW_ISOLATED
                        continue

            sb.append(get_arabic_character_by_letter_form(ch, letter_forms[curr_pos]))

        return sb.to_string()