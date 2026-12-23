

def divisor_by_digit_number(value: int) -> int:
    if value == 1:
        return 10
    if value == 3:
        return 1000
    if value == 4:
        return 10000
    if value == 5:
        return 100000
    return 0


def split_to_groups(value: int, digitsInGroup: int) -> list[int]:
    digits_list: list[int] = []
    divisor = divisor_by_digit_number(digitsInGroup)
    while True:
        # C# division truncates toward zero and % takes the sign of the dividend.
        quotient = abs(value) // abs(divisor)
        if (value < 0) != (divisor < 0):
            quotient = -quotient
        remainder = value - quotient * divisor
        # (int) of a long keeps the low 32 bits.
        digits_list.append(((remainder + 2**31) & 0xFFFFFFFF) - 2**31)
        value = quotient
        if value <= 0:
            break
    return digits_list