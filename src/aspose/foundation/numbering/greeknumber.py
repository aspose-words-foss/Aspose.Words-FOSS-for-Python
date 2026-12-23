from dotnet.encoding import StringBuilder
from dotnet.exceptions import ArgumentOutOfRangeException

from aspose.foundation.numbering import groupsplitter

__digits: str = "αβγδε?ζηθ"
__tens: str = "ικλμνξοπϟ"
__hundreds: str = "ρστυφχψωϡ"
__greek_thousand_sign: str = ","
__greek_six: str = "στ"


def get_digit(value: int, exponent: int) -> str:
    # to_greek passes a group value from 1 to 9, so every index below is in range
    if exponent == 3:
        return __greek_thousand_sign + get_digit(value, 0)
    if exponent == 2:
        return __hundreds[value - 1]
    if exponent == 1:
        return __tens[value - 1]
    if exponent == 0:
        return __greek_six if value == 6 else __digits[value - 1]
    raise ArgumentOutOfRangeException(f"Unexpected exponent: '{exponent}'")


def to_greek(value: int) -> str:
    if value < 1:
        return ""

    # Replicate Word's behaviour. After 9999 Word starts numeration from scratch.
    while value > 9999:
        value -= 9999

    groups = groupsplitter.split_to_groups(value, 1)
    sb = StringBuilder()

    for exponent in range(len(groups) - 1, -1, -1):
        group_value = groups[exponent]
        if group_value > 0:
            sb.append(get_digit(group_value, exponent))

    return sb.to_string()