from aspose.foundation.numbering import groupsplitter
from dotnet.encoding import StringBuilder

__hebrew_1_digits: list[list[str]] = [
    ['א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז', 'ח', 'ט'], ['י', 'כ', 'ל', 'מ', 'נ', 'ס', 'ע', 'פ', 'צ'],
    ['ק', 'ר', 'ש'],
]
__hebrew_2_numerals: str = "אבגדהוזחטיכלמנסעפצקרש"
__hebrew_2_divisor: int = 22
__tav_char: str = 'ת'


def process_hebrew_1_special_numbers(digits: list[int], digitPos: int) -> str:
    # Check that exactly two digits remained starting from the specified position.
    if digitPos != 1:
        return None

    # Check number is '15' or '16' and return corresponding string.
    digit = digits[digitPos]
    if digit == 1:
        digit = digits[digitPos - 1]

        # Digits form number '15'.
        if digit == 5:
            return "טו"

        # Digits form number '16'.
        if digit == 6:
            return "טז"

    return None


def to_hebrew_1(value: int) -> str:
    if value == 0:
        return ""

    # numberconvertercore_mod uses this module, so it is imported late.
    from aspose.foundation.numbering import numberconvertercore

    cycled_value = numberconvertercore.get_cycled_value(value)

    digits = groupsplitter.split_to_groups(cycled_value, 1)
    string_builder = StringBuilder()

    for digit_pos in range(len(digits) - 1, -1, -1):
        # If the remainder is 15 or 16, replace them with the special string and stop.
        special_number = process_hebrew_1_special_numbers(digits, digit_pos)
        if special_number is not None:
            string_builder.append(special_number)
            return string_builder.to_string()

        digit = digits[digit_pos]
        if digit != 0:
            row = __hebrew_1_digits[digit_pos]
            # Python counts a negative index from the end; C# raises instead.
            if not (0 <= digit - 1 < len(row)):
                raise IndexError("Index was outside the bounds of the array.")
            string_builder.append(row[digit - 1])

    return string_builder.to_string()


def to_hebrew_2(value: int) -> str:

    # numberconvertercore_mod uses this module, so it is imported late.
    from aspose.foundation.numbering import numberconvertercore

    cycled_value = numberconvertercore.get_cycled_value(value)

    string_builder = StringBuilder()

    # C# division and remainder truncate toward zero, and the remainder keeps the
    # sign of the dividend; Python floors, so divide the magnitude and restore the sign.
    tav_count = abs(cycled_value) // __hebrew_2_divisor
    remainder = abs(cycled_value) % __hebrew_2_divisor
    if cycled_value < 0:
        tav_count = -tav_count
        remainder = -remainder

    if tav_count < 0:
        raise ValueError("Count cannot be less than zero.")
    string_builder.append(__tav_char * tav_count)

    if remainder > 0:
        string_builder.append(__hebrew_2_numerals[remainder - 1])

    return string_builder.to_string()