from aspose.foundation.numbering import groupsplitter
from dotnet.encoding import StringBuilder
from dotnet.exceptions import ArgumentOutOfRangeException, IndexOutOfRangeException
from aspose.foundation.numbering.numberstylecore import NumberStyleCore

__ideograph_legal_traditional_digits: list[list[str]] = [
    ['壹', '貳', '參', '肆', '伍', '陸', '柒', '捌', '玖'],
    ['拾', '佰', '仟'],
]
__ideograph_legal_simplified_digits: list[list[str]] = [
    ['壹', '贰', '叁', '肆', '伍', '陆', '柒', '捌', '玖'],
    ['拾', '佰', '仟'],
]
__counting_thousand_digits: list[list[str]] = [
    ['一', '二', '三', '四', '五', '六', '七', '八', '九'],
    ['十', '百', '千'],
]
__taiwanese_counting_thousand_ten_thousand: str = '萬'
__chinese_counting_thousand_ten_thousand: str = '万'
__taiwanese_counting_thousand_zero: str = '零'
__chinese_counting_thousand_zero: str = '〇'
__chinese_counting_zero: str = '○'
__chinese_counting_ten: str = '十'


def digit_to_symbol(digit: int, numberStyle: NumberStyleCore) -> str:
    if digit == 0:
        return zero_to_symbol(numberStyle)
    if numberStyle == NumberStyleCore.TradChinNum2:
        row = __ideograph_legal_traditional_digits[0]
    elif numberStyle == NumberStyleCore.SimpChinNum2:
        row = __ideograph_legal_simplified_digits[0]
    elif numberStyle in (NumberStyleCore.TradChinNum3, NumberStyleCore.SimpChinNum3,
                         NumberStyleCore.TradChinNum1, NumberStyleCore.SimpChinNum1):
        row = __counting_thousand_digits[0]
    else:
        raise ArgumentOutOfRangeException("numberStyle")
    index = digit - 1
    if not (0 <= index < len(row)):
        raise IndexOutOfRangeException()
    return row[index]


def digit_to_symbol_in_thousand_counting_system(digit: int, digitPos: int, originalValue: int, numberStyle: NumberStyleCore) -> str:
    string_builder = StringBuilder()
    # In Thousand Counting Systems for numbers less then 20, we don`t write number of tens (symbol 'one')
    if ((numberStyle != NumberStyleCore.TradChinNum3 and numberStyle != NumberStyleCore.SimpChinNum3)
            or originalValue >= 20 or digitPos != 1):
        string_builder.append(digit_to_symbol(digit, numberStyle))
    # Length of the groups (-1) for Counting System
    group_length = 4
    # Write down the symbol, depending on the current digit position in the group and numbering style.
    pow_pos = digitPos % group_length
    if pow_pos != 0:
        string_builder.append(pow_to_symbol(pow_pos, numberStyle))
    # Write down symbol 'ten thousand', if value >= 100000.
    string_builder.append(ten_thousand_to_symbol(numberStyle), digitPos // group_length)
    return string_builder.to_string()


def pow_to_symbol(power: int, numberStyle: NumberStyleCore) -> str:
    if power == 4:
        return ten_thousand_to_symbol(numberStyle)
    if numberStyle == NumberStyleCore.TradChinNum2:
        row = __ideograph_legal_traditional_digits[1]
    elif numberStyle == NumberStyleCore.SimpChinNum2:
        row = __ideograph_legal_simplified_digits[1]
    elif numberStyle in (NumberStyleCore.TradChinNum3, NumberStyleCore.SimpChinNum3):
        row = __counting_thousand_digits[1]
    else:
        raise ArgumentOutOfRangeException("numberStyle")
    index = power - 1
    if not (0 <= index < len(row)):
        raise IndexOutOfRangeException()
    return row[index]


def ten_thousand_to_symbol(numberStyle: NumberStyleCore) -> str:
    # Ideograph Legal Traditional 'ten thosand' symbol is same as in Taiwanese Counting Thousand System
    if numberStyle in (NumberStyleCore.TradChinNum2, NumberStyleCore.TradChinNum3):
        ten_thousand = __taiwanese_counting_thousand_ten_thousand
    elif numberStyle in (NumberStyleCore.SimpChinNum2, NumberStyleCore.SimpChinNum3):
        ten_thousand = __chinese_counting_thousand_ten_thousand
    else:
        raise ArgumentOutOfRangeException("numberStyle")
    return ten_thousand


def to_chinese_counting(value: int, numberStyle: NumberStyleCore) -> str:
    if value == 0:
        return zero_to_symbol(numberStyle)
    # Single digit. Simply convert it and return.
    if value < 10:
        digit = ((value + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31
        return digit_to_symbol(digit, numberStyle)
    # 'Ten' has special symbol, process it separately.
    if value == 10:
        return __chinese_counting_ten
    digits = groupsplitter.split_to_groups(value, 1)
    string_builder = StringBuilder()
    if value < 20:
        # If (11 <= value <= 19), then we should start from the 'Chinese Ten'
        # and then append last digit.
        string_builder.append(__chinese_counting_ten)
        string_builder.append(digit_to_symbol(digits[0], numberStyle))
    elif value < 100:
        # If (20 <= value <= 99), then we should append number of tens,
        # then append 'Chinese Ten' and then append last digit, if it is not zero.
        string_builder.append(digit_to_symbol(digits[1], numberStyle))
        string_builder.append(__chinese_counting_ten)
        if digits[0] != 0:
            string_builder.append(digit_to_symbol(digits[0], numberStyle))
    else:
        # For all other values we should take each digit,
        # convert it to the corresponding Chinese symbol and append to the resulting string.
        for digit_pos in range(len(digits) - 1, -1, -1):
            string_builder.append(digit_to_symbol(digits[digit_pos], numberStyle))
    return string_builder.to_string()


def to_chinese_counting_system(value: int, numberStyle: NumberStyleCore) -> str:
    if numberStyle in (NumberStyleCore.TradChinNum2, NumberStyleCore.TradChinNum3,
                       NumberStyleCore.SimpChinNum2, NumberStyleCore.SimpChinNum3):
        return to_chinese_counting_thousand(value, numberStyle)
    if numberStyle in (NumberStyleCore.SimpChinNum1, NumberStyleCore.TradChinNum1):
        return to_chinese_counting(value, numberStyle)
    raise ArgumentOutOfRangeException("numberStyle")


def to_chinese_counting_thousand(value: int, numberStyle: NumberStyleCore) -> str:
    if value == 0:
        return ""
    digits = groupsplitter.split_to_groups(value, 1)
    string_builder = StringBuilder()
    is_prev_zero = False
    for digit_pos in range(len(digits) - 1, -1, -1):
        digit = digits[digit_pos]
        # Don`t write any for zero, but writes special symbol later on first non-zero digit
        if digit == 0:
            is_prev_zero = True
            continue
        # Write special symbol, if previous digits was any number of consecutive zeros.
        if is_prev_zero:
            string_builder.append(zero_to_symbol(numberStyle))
            is_prev_zero = False
        # Write down the symbol, depending on current digit position in number.
        string_builder.append(digit_to_symbol_in_thousand_counting_system(digit, digit_pos, value, numberStyle))
    return string_builder.to_string()


def zero_to_symbol(numberStyle: NumberStyleCore) -> str:
    # Ideograph Legal Traditional 'zero' symbol is the same as in
    # Taiwanese Counting Thousand System and Chinese Legal Simplified Format
    if numberStyle in (NumberStyleCore.TradChinNum2, NumberStyleCore.TradChinNum3,
                       NumberStyleCore.SimpChinNum2):
        zero = __taiwanese_counting_thousand_zero
    elif numberStyle == NumberStyleCore.SimpChinNum3:
        zero = __chinese_counting_thousand_zero
    elif numberStyle in (NumberStyleCore.TradChinNum1, NumberStyleCore.SimpChinNum1):
        zero = __chinese_counting_zero
    else:
        raise ArgumentOutOfRangeException("numberStyle")
    return zero