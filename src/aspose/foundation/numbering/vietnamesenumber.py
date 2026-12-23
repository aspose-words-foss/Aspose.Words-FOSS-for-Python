from aspose.foundation.numbering import groupsplitter

__digits: list[str] = [None, "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
__one_override: str = "mốt"
__five_override: str = "lăm"
__nothing: str = "không"
__ones_prefix: str = "lẻ"
__ten: str = "mười"
__tens: str = "mươi"
__hundreds: str = "trăm"
__thousands: str = "ngàn"
__separator: str = " "


def to_vietnamese_cardinal(value: int) -> str:
    if value < 0:
        return ""

    if value == 0 or value > 1000:
        return __nothing

    if value == 1000:
        return __digits[1] + __separator + __thousands

    digits = groupsplitter.split_to_groups(value, 1)

    ones = digits[0]
    tens = digits[1] if len(digits) > 1 else 0
    hundreds = digits[2] if len(digits) > 2 else 0

    builder: list[str] = []

    if hundreds != 0:
        builder.append(__digits[hundreds])
        builder.append(__hundreds)

    if tens != 0:
        if tens == 1:
            builder.append(__ten)
        else:
            builder.append(__digits[tens])
            builder.append(__tens)

    if ones != 0:
        if hundreds == 1 and tens == 0:
            builder.append(__ones_prefix)

        if ones == 1 and tens > 1:
            builder.append(__one_override)
        elif ones == 5 and tens != 0:
            builder.append(__five_override)
        else:
            builder.append(__digits[ones])

    return __separator.join(builder)