from aspose.foundation.common import formatterpal

__ideograph_traditional: list[str] = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
__zodiac_ideograph: list[str] = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戍', '亥']


def to_zodiac_1(value: int) -> str:
    if 0 < value < 11:
        return __ideograph_traditional[int(value) - 1]
    return formatterpal.int_to_str(value)


def to_zodiac_2(value: int) -> str:
    if 0 < value < 13:
        return __zodiac_ideograph[int(value) - 1]
    return formatterpal.int_to_str(value)


def to_zodiac_3(value: int) -> str:
    if value < 1:
        return formatterpal.int_to_str(value)

    # This system uses a set of character pairs to represent numbers 1-60.
    # For values greater than the size of the set it repeatedly subtract the size of the set (60)
    # from the value until the result is equal to or less than the size of the set.
    char_pair = int(value % 60)
    if char_pair == 0:
        char_pair = 60

    # First digit in pair is number from Ideograph Traditional Format.
    first_digit = char_pair % 10
    if first_digit == 0:
        first_digit = 10

    # Second digit in pair is number from Zodiac Ideograph Format.
    second_digit = char_pair % 12
    if second_digit == 0:
        second_digit = 12

    return __ideograph_traditional[first_digit - 1] + __zodiac_ideograph[second_digit - 1]