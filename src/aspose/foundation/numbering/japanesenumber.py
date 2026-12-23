from dotnet.encoding import StringBuilder
from aspose.foundation.numbering import groupsplitter

__aiueo_numbers: list[str] = [
    'ン', 'ア', 'イ', 'ウ', 'エ', 'オ', 'カ', 'キ', 'ク', 'ケ', 'コ', 'サ', 'シ', 'ス', 'セ', 'ソ', 'タ', 'チ', 'ツ',
    'テ', 'ト', 'ナ', 'ニ', 'ヌ', 'ネ', 'ノ', 'ハ', 'ヒ', 'フ', 'ヘ', 'ホ', 'マ', 'ミ', 'ム', 'メ', 'モ', 'ヤ', 'ユ',
    'ヨ', 'ラ', 'リ', 'ル', 'レ', 'ロ', 'ワ', 'ヲ',
]
__aiueo_half_width_numbers: list[str] = [
    'ﾝ', 'ｱ', 'ｲ', 'ｳ', 'ｴ', 'ｵ', 'ｶ', 'ｷ', 'ｸ', 'ｹ', 'ｺ', 'ｻ', 'ｼ', 'ｽ', 'ｾ', 'ｿ', 'ﾀ', 'ﾁ', 'ﾂ',
    'ﾃ', 'ﾄ', 'ﾅ', 'ﾆ', 'ﾇ', 'ﾈ', 'ﾉ', 'ﾊ', 'ﾋ', 'ﾌ', 'ﾍ', 'ﾎ', 'ﾏ', 'ﾐ', 'ﾑ', 'ﾒ', 'ﾓ', 'ﾔ', 'ﾕ',
    'ﾖ', 'ﾗ', 'ﾘ', 'ﾙ', 'ﾚ', 'ﾛ', 'ﾜ', 'ｦ',
]
__iroha_numbers: list[str] = [
    'ン', 'イ', 'ロ', 'ハ', 'ニ', 'ホ', 'ヘ', 'ト', 'チ', 'リ', 'ヌ', 'ル', 'ヲ', 'ワ', 'カ', 'ヨ', 'タ', 'レ', 'ソ',
    'ツ', 'ネ', 'ナ', 'ラ', 'ム', 'ウ', 'ヰ', 'ノ', 'オ', 'ク', 'ヤ', 'マ', 'ケ', 'フ', 'コ', 'エ', 'テ', 'ア', 'サ',
    'キ', 'ユ', 'メ', 'ミ', 'シ', 'ヱ', 'ヒ', 'モ', 'セ', 'ス',
]
__kanji_digits: list[str] = ["〇", "一", "二", "三", "四", "五", "六", "七", "八", "九"]
__kanji_order_chars: list[str] = ["", "十", "百", "千"]
__kanji_myriad_chars: list[str] = ["", "万", "億"]


def _csharp_remainder(value: int, divisor: int) -> int:
    # C# '%' takes the sign of the dividend; Python's takes the divisor's.
    remainder = abs(value) % divisor
    return -remainder if value < 0 else remainder


def _element_at(items: list[str], index: int) -> str:
    # C# never counts from the end: a negative index is out of range too.
    if 0 <= index < len(items):
        return items[index]
    # .NET raises IndexOutOfRangeException here; IndexError stands in,
    # since dotnet.exceptions is not imported for it.
    raise IndexError("Index was outside the bounds of the array.")


def to_aiueo(value: int, isHalfWidth: bool) -> str:
    numbers = __aiueo_half_width_numbers if isHalfWidth else __aiueo_numbers
    if value == 0:
        return "0"
    return _element_at(numbers, _csharp_remainder(value, len(numbers)))


def to_iroha(value: int) -> str:
    if value == 0:
        return "0"
    return _element_at(__iroha_numbers, _csharp_remainder(value, len(__iroha_numbers)))


def to_japanese_counting(value: int) -> str:
    if value < 10:
        # C# (int)value keeps the low 32 bits of the long, read as signed.
        index = ((value + 2**31) & 0xFFFFFFFF) - 2**31
        return _element_at(__kanji_digits, index)

    builder = StringBuilder()

    # There is a special treatment of the highest '1' digit if a value >= 10000
    is_highest_digit = value >= 10000

    myriad_groups = groupsplitter.split_to_groups(value, 4)

    for myriad_pos in range(len(myriad_groups) - 1, -1, -1):
        digits = groupsplitter.split_to_groups(myriad_groups[myriad_pos], 1)

        for digit_pos in range(len(digits) - 1, -1, -1):
            digit = digits[digit_pos]

            if digit == 0:
                continue

            # Only digits larger than one are written for KanjiDigit numbering.
            # There are two exceptions when digit is written even if it is '1':
            # 1. The lowest digit.
            # 2. The highest digit, if Number >= 10000.
            if digit > 1 or digit_pos == 0 or is_highest_digit:
                builder.append(_element_at(__kanji_digits, digit))

            # Order character is written after digit or without digit character(if the digit is 1).
            builder.append(_element_at(__kanji_order_chars, digit_pos))

            is_highest_digit = False

        builder.append(_element_at(__kanji_myriad_chars, myriad_pos))

    return builder.to_string()


def to_japanese_digital(value: int, minChars: int) -> str:
    digits = groupsplitter.split_to_groups(value, 1)

    builder = StringBuilder()

    for _ in range(minChars - len(digits)):
        builder.append(__kanji_digits[0])

    for i in range(len(digits) - 1, -1, -1):
        builder.append(_element_at(__kanji_digits, digits[i]))

    return builder.to_string()