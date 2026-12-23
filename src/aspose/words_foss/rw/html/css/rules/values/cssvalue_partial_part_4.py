from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.foundation.drawing import drknowncolors
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.htmlcommon import htmlutil
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    drknowncolors = _lazy_import(globals(), 'drknowncolors', 'aspose.foundation.drawing', 'drknowncolors')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue


class CssValue_partial_part_4:
    @staticmethod
    def black() -> "CssHashValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue

        if CssValue._CssValue__lazy_black is None:
            CssValue._CssValue__lazy_black = CssHashValue.from_color(DrColor.Black)
        return CssValue._CssValue__lazy_black

    @staticmethod
    def comma() -> "CssCommaValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csscommavalue import CssCommaValue

        if CssValue._CssValue__lazy_comma is None:
            CssValue._CssValue__lazy_comma = CssCommaValue()
        return CssValue._CssValue__lazy_comma

    @staticmethod
    def create_font_family_value(fontName: str) -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
        from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue

        # If all characters of a font name are allowed in CSS identifiers, the font name can be exported without quotes
        # (as an identifier).
        if cssescape.is_valid_identifier(fontName):
            return CssIdentifierValue(fontName)
        return CssStringValue(fontName)

    def do_equals(self, other: "CssValue") -> bool:
        return self._CssValue__value == other._CssValue__value

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: "CssValue", /) -> bool: ...
    def equals(self, obj: "object | CssValue", /) -> bool:
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue

        # Standard comparisons.
        if obj is None:
            return False
        if self is obj:
            return True
        if not isinstance(obj, CssValue):
            return False

        # Invoke the class-specific implementation.
        if self.value_type != obj.value_type:
            return False
        return self.do_equals(obj)

    def equals_any(self, *other: "CssValue") -> bool:
        for other_value in other:
            if self.equals(other_value):
                return True
        return False

    def get_hash_code(self) -> int:
        # unchecked
        result = 0 if self._CssValue__value is None else hash(self._CssValue__value)
        # Java-changed: casting enum to int is analog of GetHashCode().
        result = (result * 397) ^ int(self._CssValue__value_type)
        return ((result + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    @staticmethod
    def gray() -> "CssHashValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue

        if CssValue._CssValue__lazy_gray is None:
            CssValue._CssValue__lazy_gray = CssHashValue.from_color(DrColor.Gray)
        return CssValue._CssValue__lazy_gray

    @staticmethod
    def initial() -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue

        if CssValue._CssValue__lazy_initial is None:
            CssValue._CssValue__lazy_initial = CssIdentifierValue("initial")
        return CssValue._CssValue__lazy_initial

    def is_length(self, allowUnitlessNumbers: bool) -> bool:
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue

        return (
            (self.value_type == CssValueType.Length)
            or (allowUnitlessNumbers and self.value_type == CssValueType.Number)
            or self.equals(CssValue.zero())
        )

    @staticmethod
    def one_px() -> "CssLengthValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue

        if CssValue._CssValue__lazy_one_px is None:
            CssValue._CssValue__lazy_one_px = CssLengthValue(1.0, CssUnit.Px)
        return CssValue._CssValue__lazy_one_px

    def parse_as_color(self) -> DrColor:
        # Most types of CSS values cannot represent a color value.
        return None

    @staticmethod
    def parse_legacy_color(s: str) -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
        from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue

        # 1. Let input be the string being parsed.
        # 2. If input is the empty string, then return an error.
        if not stringutil.has_chars(s):
            return None

        # 3. Strip leading and trailing whitespace from input.
        begin = 0
        while begin < len(s) and htmlutil.is_whitespace(s[begin]):
            begin += 1
        end = len(s) - 1
        while end >= begin and htmlutil.is_whitespace(s[end]):
            end -= 1
        substring_length = end - begin + 1
        if substring_length < len(s):
            s = s[begin:begin + substring_length] if substring_length > 0 else ""

        # 4. If input is an ASCII case-insensitive match for the string "transparent", then return an error.
        if stringutil.equals_ignore_case(s, "transparent"):
            return None

        # 5. If input is an ASCII case-insensitive match for one of the keywords listed in the SVG color keywords section
        # of the CSS3 Color specification, then return the simple color corresponding to that keyword.
        known_color = drknowncolors.from_name(s)
        if known_color != DrColor.Empty:
            return CssIdentifierValue(stringutil.ascii_lower_case(s))

        # 6. If input is four characters long, and the first character in input is a "#" (U+0023) character,
        # and the last three characters of input are all in the range ASCII digits, U+0041 LATIN CAPITAL LETTER A
        # to U+0046 LATIN CAPITAL LETTER F, and U+0061 LATIN SMALL LETTER A to U+0066 LATIN SMALL LETTER F,
        # then run these substeps:
        is_hex_color_code = (
            len(s) == 4
            and stringutil.is_hex_digit(s[1])
            and stringutil.is_hex_digit(s[2])
            and stringutil.is_hex_digit(s[3])
        )
        if is_hex_color_code:
            # 1. Let result be a simple color.
            # 2. Interpret the second character of input as a hexadecimal digit.
            # Let the red component of result be the resulting number multiplied by 17.
            r = stringutil.hex_char_to_digit(s[1]) * 17
            # 3. Interpret the third character of input as a hexadecimal digit.
            # Let the green component of result be the resulting number multiplied by 17.
            g = stringutil.hex_char_to_digit(s[2]) * 17
            # 4. Interpret the fourth character of input as a hexadecimal digit.
            # let the blue component of result be the resulting number multiplied by 17.
            b = stringutil.hex_char_to_digit(s[3]) * 17
            # 5. Return result.
            return CssHashValue.from_color(r, g, b)

        # 7. Replace any characters in input that have a Unicode code point greater than U+FFFF
        # (i.e. any characters that are not in the basic multilingual plane) with the two-character string "00".
        # Characters from supplementary Unicode planes are not supported at the moment.
        # Surrogate characters will be replaced with zero characters at step 10.

        # 8. If input is longer than 128 characters, truncate input, leaving only the first 128 characters.
        sb = StringBuilder(s)
        if sb.length > 128:
            sb.length = 128

        # 9. If the first character in input is a "#" (U+0023) character, remove it.
        if sb.length > 0 and sb[0] == '#':
            sb.remove(0, 1)

        # 10. Replace any character in input that is not in the range ASCII digits,
        # U+0041 LATIN CAPITAL LETTER A to U+0046 LATIN CAPITAL LETTER F,
        # and U+0061 LATIN SMALL LETTER A to U+0066 LATIN SMALL LETTER F with the character "0" (U+0030).
        for i in range(sb.length):
            if not stringutil.is_hex_digit(sb[i]):
                sb[i] = '0'

        # 11. While input's length is zero or not a multiple of three, append a "0" (U+0030) character to input.
        while sb.length == 0 or sb.length % 3 != 0:
            sb.append('0')

        # 12. Split input into three strings of equal length, to obtain three components. Let length be the length
        # of those components (one third the length of input).
        length = sb.length // 3

        # 13. If length is greater than 8, then remove the leading length-8 characters in each component,
        # and let length be 8.
        if length > 8:
            length = 8

        # 14. While length is greater than two and the first character in each component is a "0" (U+0030) character,
        # remove that character and reduce length by one.
        while length > 2:
            first_character_is_zero = True
            for i in range(3):
                offset = sb.length // 3 * (i + 1) - length
                if sb[offset] != '0':
                    first_character_is_zero = False
                    break
            if first_character_is_zero:
                length -= 1
            else:
                break

        # 15. If length is still greater than two, truncate each component, leaving only the first two characters in each.
        # The value 0xFF will be shifted left to the alpha component.
        argb = 0xFF
        for i in range(3):
            # 16. Let result be a simple color.
            # For red, green, and blue component:
            # 17-19. Interpret the component as a hexadecimal number.
            # Let the corresponding component of result be the resulting number.
            offset = sb.length // 3 * (i + 1) - length
            if length == 1:
                # The component consists only of a low-order digit.
                argb <<= 8
                argb |= stringutil.hex_char_to_digit(sb[offset])
            else:
                # Process only two characters in each component (one hexadecimal byte).
                argb <<= 4
                argb |= stringutil.hex_char_to_digit(sb[offset])
                argb <<= 4
                argb |= stringutil.hex_char_to_digit(sb[offset + 1])
        argb = ((argb + 0x80000000) & 0xFFFFFFFF) - 0x80000000

        # 20. Return result.
        return CssHashValue.from_color(argb)

    @staticmethod
    def parse_legacy_dimension(s: str) -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
        from aspose.words_foss.rw.html.css.rules.values.csspercentagevalue import CssPercentageValue

        if s is None:
            return None

        # 1. Let input be the string being parsed.
        # 2. Let position be a pointer into input, initially pointing at the start of the string.
        i = 0

        # 3. Skip whitespace.
        while i < len(s) and htmlutil.is_whitespace(s[i]):
            i += 1

        # 4. If position is past the end of input, return an error.
        if i >= len(s):
            return None

        # 5. If the character indicated by position is a "+" (U+002B) character, advance position to the next character.
        if s[i] == '+':
            i += 1

        # 6. Collect a sequence of characters that are "0" (U+0030) characters, and discard them.
        while i < len(s) and s[i] == '0':
            i += 1

        # 7. If position is past the end of input, return an error.
        if i >= len(s):
            return None

        # 8. If the character indicated by position is not one of "1" (U+0031) to "9" (U+0039), then return an error.
        if not stringutil.is_digit(ord(s[i])):
            return None

        # 9. Collect a sequence of characters in the range ASCII digits, and interpret the resulting sequence
        # as a base-ten integer. Let value be that number.
        value = 0.0
        while i < len(s) and stringutil.is_digit(ord(s[i])):
            value *= 10
            digit = ord(s[i]) - ord('0')
            value += digit
            i += 1

        # 10. If position is past the end of input, return value as a length.
        if i >= len(s):
            return CssLengthValue(value, CssUnit.Px)

        # 11. If the character indicated by position is a "." (U+002E) character:
        if s[i] == '.':
            # 11.1. Advance position to the next character.
            i += 1

            # 11.2. If position is past the end of input, or if the character indicated by position
            # is not one of ASCII digits, then return value as a length.
            if i >= len(s) or not stringutil.is_digit(ord(s[i])):
                return CssLengthValue(value, CssUnit.Px)

            # 11.3. Let divisor have the value 1.
            # Note that the algorithm is slightly modified to reduce the number of divisions.
            # When the number of divisions is high, the result accuracy degrades considerably.
            divisor = 1.0
            fraction = 0.0

            while True:
                # 11.4. Fraction loop: Multiply divisor by ten.
                divisor *= 10
                fraction *= 10

                # 11.5. Add the value of the character indicated by position, interpreted as a base-ten digit (0..9)
                # and divided by divisor, to value.
                digit = ord(s[i]) - ord('0')
                fraction += digit

                # 11.6. Advance position to the next character.
                i += 1

                # 11.7. If position is past the end of input, then return value as a length.
                if i >= len(s):
                    value += fraction / divisor
                    return CssLengthValue(value, CssUnit.Px)

                # 11.8. If the character indicated by position is one of ASCII digits,
                # return to the step labeled fraction loop in these substeps.
                if not stringutil.is_digit(ord(s[i])):
                    break

            value += fraction / divisor

        # 12. If position is past the end of input, return value as a length.
        if i >= len(s):
            return CssLengthValue(value, CssUnit.Px)

        # 13. If the character indicated by position is a "%" (U+0025) character, return value as a percentage.
        if s[i] == '%':
            return CssPercentageValue(value)

        # 14. Return value as a length.
        return CssLengthValue(value, CssUnit.Px)

    @staticmethod
    def parse_legacy_font_size(s: str) -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue

        if s is None:
            return None

        # 1. Let input be the attribute's value.
        # 2. Let position be a pointer into input, initially pointing at the start of the string.
        i = 0

        # 3. Skip whitespace.
        while i < len(s) and htmlutil.is_whitespace(s[i]):
            i += 1

        # 4. If position is past the end of input, there is no presentational hint. Abort these steps.
        if i >= len(s):
            return None

        # 5. If the character at position is a "+" (U+002B) character, then let mode be relative-plus, and advance position
        # to the next character. Otherwise, if the character at position is a "-" (U+002D) character, then let mode
        # be relative-minus, and advance position to the next character. Otherwise, let mode be absolute.
        mode = 0
        if s[i] == '+':
            mode = 1
            i += 1
        elif s[i] == '-':
            mode = -1
            i += 1

        # 6. Collect a sequence of characters in the range ASCII digits, and let the resulting sequence be digits.
        # 8. Interpret digits as a base-ten integer. Let value be the resulting number.
        old_position = i
        value = 0
        while i < len(s) and stringutil.is_digit(ord(s[i])):
            value *= 10
            digit = ord(s[i]) - ord('0')
            value += digit
            i += 1

            # There is no need to read all digits, if the value is already known to be greater than the maximum.
            overflow = value > 10
            if overflow:
                break

        # 7. If digits is the empty string, there is no presentational hint. Abort these steps.
        if i == old_position:
            return None

        # 9. If mode is relative-plus, then increment value by 3.
        # If mode is relative-minus, then let value be the result of subtracting value from 3.
        if mode > 0:
            value += 3
        elif mode < 0:
            value = 3 - value

        # 10. If value is greater than 7, let it be 7.
        if value > 7:
            value = 7

        # 11. If value is less than 1, let it be 1.
        if value < 1:
            value = 1

        # 12. Set 'font-size' to the keyword corresponding to the value of value according to the following table:
        if value == 1:
            return CssValue.x_small()
        if value == 2:
            return CssValue.small()
        if value == 3:
            return CssValue.medium()
        if value == 4:
            return CssValue.large()
        if value == 5:
            return CssValue.x_large()
        if value == 6:
            return CssValue.xx_large()
        if value == 7:
            return CssValue.xxx_large()
        return None

    @staticmethod
    def parse_legacy_pixel_length(s: str) -> "CssValue":
        from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue

        value = htmlutil.parse_non_negative_integer(s)
        return CssLengthValue(float(value), CssUnit.Px) if value >= 0 else None

    @staticmethod
    def solidus() -> "CssSolidusValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csssolidusvalue import CssSolidusValue

        if CssValue._CssValue__lazy_solidus is None:
            CssValue._CssValue__lazy_solidus = CssSolidusValue()
        return CssValue._CssValue__lazy_solidus

    @overload
    def to_css(self) -> str: ...
    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    def to_css(self, sb: StringBuilder = ..., /) -> str | None:
        if sb is ...:
            sb = StringBuilder()
            self.to_css(sb)
            return sb.to_string()
        # ToCss(StringBuilder) is abstract: each value class writes its own.
        raise NotImplementedError

    def to_length(self, allowUnitlessNumbers: bool) -> "CssLengthValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue

        if self.value_type == CssValueType.Length:
            return self
        if self.value_type == CssValueType.Number:
            number_value = self
            if number_value.double_value == 0:
                return CssValue.zero_pt()
            if allowUnitlessNumbers:
                return CssLengthValue(number_value.double_value, CssUnit.Px)
        return None

    @property
    def value(self) -> object:
        return self._CssValue__value

    @property
    def value_type(self) -> CssValueType:
        return self._CssValue__value_type

    @staticmethod
    def zero() -> "CssNumberValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue

        if CssValue._CssValue__lazy_zero is None:
            CssValue._CssValue__lazy_zero = CssNumberValue(0.0)
        return CssValue._CssValue__lazy_zero

    @staticmethod
    def zero_percentage() -> "CssPercentageValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csspercentagevalue import CssPercentageValue

        if CssValue._CssValue__lazy_zero_percentage is None:
            CssValue._CssValue__lazy_zero_percentage = CssPercentageValue(0.0)
        return CssValue._CssValue__lazy_zero_percentage

    @staticmethod
    def zero_pt() -> "CssLengthValue":
        from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
        from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue

        if CssValue._CssValue__lazy_zero_pt is None:
            CssValue._CssValue__lazy_zero_pt = CssLengthValue(0.0, CssUnit.Pt)
        return CssValue._CssValue__lazy_zero_pt