from aspose.foundation.numbering import groupsplitter
from dotnet.encoding import StringBuilder

__ganada_digits: list[str] = ["가", "나", "다", "라", "마", "바", "사", "아", "자", "차", "카", "타", "파", "하"]
__korean_digital_2: list[str] = ["零", "一", "二", "三", "四", "五", "六", "七", "八", "九"]
__chosung_digits: list[str] = ["ㄱ", "ㄴ", "ㄷ", "ㄹ", "ㅁ", "ㅂ", "ㅅ", "ㅇ", "ㅈ", "ㅊ", "ㅋ", "ㅌ", "ㅍ", "ㅎ"]
__korean_legal_digits: list[str] = ["하나", "둘", "셋", "넷", "다섯", "여섯", "일곱", "여덟", "아홉"]
__korean_legal_tens: list[str] = ["열", "스물", "서른", "마흔", "쉰", "예순", "일흔", "여든", "아흔"]
__korean_legal_digits_above_hundred: list[str] = ["일", "이", "삼", "사", "오", "육", "칠", "팔", "구"]
__korean_legal_tens_degree: list[str] = ["십", "백", "천", "만"]
__korean_legal_ten_thousands: str = "만"


def to_chosung(value: int) -> str:
    # Fallback to arabic 0 for illegal values.
    if value < 1:
        return "0"

    # The spec says that for values greater than 14, the text displayed in Chosung shall be
    # repeatedly subtract the size of the set(14) from the value until the result is equal
    # to or less than the size of the set. The remainder determines which character to use
    # from the set above, and that sequence of character is repeated the number of times the
    # size of the set was subtracted from the original value.
    # However, the Word does not repeat the digit, but just displays the single remainder digit.
    index = (value - 1) % 14
    return __chosung_digits[index]


def to_ganada(value: int) -> str:
    # Fallback to arabic 0 for illegal values.
    if value < 1:
        return "0"

    # The spec says that for values greater than 14, the text displayed in Ganada shall be
    # repeatedly subtract the size of the set(14) from the value until the result is equal
    # to or less than the size of the set. The remainder determines which character to use
    # from the set above, and that sequence of character is repeated the number of times the
    # size of the set was subtracted from the original value.
    # However, the Word does not repeat the digit, but just displays the single remainder digit.
    index = (value - 1) % 14
    return __ganada_digits[index]


def to_hangul(value: int) -> str:
    # Fallback to arabic 0 for illegal values less than 1.
    if value < 1:
        return "0"

    # Return an empty string for illegal values greater or equal to 10,000,000.
    if value >= 10000000:
        return ""

    if value < 10:
        return __korean_legal_digits[value - 1]

    sb = StringBuilder()
    if value < 100:
        digits = groupsplitter.split_to_groups(value, 1)
        # Here are values [10; 99], so tens are always non-zero.
        sb.append(__korean_legal_tens[digits[1] - 1])
        if digits[0] > 0:
            sb.append(__korean_legal_digits[digits[0] - 1])

        return sb.to_string()

    # If we here, then value is between 100 and 9,999,999.
    # Word in this case splits number onto two parts (groups): <= 10,000 and > 10,000.
    group_length = 5
    # There can be up to 2 groups.
    groups = groupsplitter.split_to_groups(value, group_length)
    for group_index in range(len(groups) - 1, -1, -1):
        # Split to individual digits within a group.
        digits = groupsplitter.split_to_groups(groups[group_index], 1)

        # Word adds '만' (10,000) after first group (numbers > 10,000), if second group (< 10000) is incomplete.
        if len(groups) > 1 and group_index == 0 and len(digits) < group_length:
            sb.append(__korean_legal_ten_thousands)

        # Process digits within split group.
        for i in range(len(digits) - 1, -1, -1):
            digit = digits[i]

            # There is no zero digit in Korean Legal.
            if digit == 0:
                continue

            # Word does not write digit 1 (일) in some cases.
            if digit != 1:
                sb.append(__korean_legal_digits_above_hundred[digit - 1])
            # Word does not write 1 (일) at very start of number.
            elif sb.length > 0:
                if group_index == 0:
                    # For the second (lower) split group Word writes 1 (일) only for ones and thousands.
                    if i == 0 or i == 3:
                        sb.append(__korean_legal_digits_above_hundred[digit - 1])
                else:
                    # For the first (upper) split group Word writes 1 (일) if it is not at very start of number
                    # that we have checked already above.
                    sb.append(__korean_legal_digits_above_hundred[digit - 1])

            # Append degree of ten (one of the 10, 100, 1000 or 10000).
            # The value depends on digit position. And also it depends
            # on a group index: for upper group it is shifted one degree up.
            if (i - 1) + group_index >= 0:
                sb.append(__korean_legal_tens_degree[(i - 1) + group_index])

    return sb.to_string()


def to_korean_digital_2(value: int) -> str:
    # There is a special symbol (零) for zero number in Word. However, note that
    # zero digit within other numbers Word writes using another symbol (零).
    zero = "零"
    if value < 1:
        return zero

    digits = groupsplitter.split_to_groups(value, 1)

    string_builder = StringBuilder()
    for i in range(len(digits) - 1, -1, -1):
        string_builder.append(__korean_digital_2[digits[i]])

    return string_builder.to_string()