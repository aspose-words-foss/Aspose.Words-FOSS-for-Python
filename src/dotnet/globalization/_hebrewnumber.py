INVALID_HEBREW_NUMBER = 0
NOT_HEBREW_DIGIT = 1
FOUND_END = 2
CONTINUE = 3

DIGIT400, DIGIT200_300, DIGIT100, DIGIT10, DIGIT1, DIGIT6_7, DIGIT7, DIGIT9, SINGLE_QUOTE, DOUBLE_QUOTE = range(10)
INVALID = -1
VALUES = (
    (DIGIT1, 1), (DIGIT1, 2), (DIGIT1, 3), (DIGIT1, 4), (DIGIT1, 5), (DIGIT6_7, 6), (DIGIT6_7, 7), (DIGIT1, 8),
    (DIGIT9, 9), (DIGIT10, 10), (INVALID, -1), (DIGIT10, 20), (DIGIT10, 30), (INVALID, -1), (DIGIT10, 40),
    (INVALID, -1), (DIGIT10, 50), (DIGIT10, 60), (DIGIT10, 70), (INVALID, -1), (DIGIT10, 80), (INVALID, -1),
    (DIGIT10, 90), (DIGIT100, 100), (DIGIT200_300, 200), (DIGIT200_300, 300), (DIGIT400, 400),
)
FIRST = 0x05D0
TAV = "\u05ea"
HUNDREDS = 0x05E6
TENS = ("", "\u05d9", "\u05db", "\u05dc", "\u05de", "\u05e0", "\u05e1", "\u05e2", "\u05e4", "\u05e6")
YOD, TET, HE, VAV, ZAYIN = "\u05d9", "\u05d8", "\u05d4", "\u05d5", "\u05d6"
TOKENS = 10
ERR, START, END = -1, 0, 100
S400, S400_400, S400_X00, S400_X0, X00_DQ, S400_X00_X0, X0_DQ, X, X0, X00 = range(1, 11)
S400_DQ, S400_400_DQ, S400_400_100, S9, X00_S9, S9_DQ = range(11, 17)
STATES = (
    S400, X00, X00, X0, X, X, X, S9, ERR, ERR,
    S400_400, S400_X00, S400_X00, S400_X0, ERR, ERR, ERR, X00_S9, END, S400_DQ,
    ERR, ERR, S400_400_100, S400_X0, ERR, ERR, ERR, X00_S9, ERR, S400_400_DQ,
    ERR, ERR, ERR, S400_X00_X0, ERR, ERR, ERR, X00_S9, ERR, X00_DQ,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, X0_DQ,
    ERR, ERR, ERR, END, END, END, END, END, ERR, ERR,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, X0_DQ,
    ERR, ERR, ERR, ERR, END, END, END, END, ERR, ERR,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, END, ERR,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, END, X0_DQ,
    ERR, ERR, ERR, S400_X0, ERR, ERR, ERR, X00_S9, END, X00_DQ,
    END, END, END, END, END, END, END, END, ERR, ERR,
    ERR, ERR, END, END, END, END, END, END, ERR, ERR,
    ERR, ERR, ERR, S400_X00_X0, ERR, ERR, ERR, X00_S9, ERR, X00_DQ,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, END, S9_DQ,
    ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, ERR, S9_DQ,
    ERR, ERR, ERR, ERR, ERR, END, END, ERR, ERR, ERR,
)


def text(number):
    if number > 5000:
        number -= 5000
    out = []
    hundreds = number // 100
    if hundreds > 0:
        number -= hundreds * 100
        out.append(TAV * (hundreds // 4))
        if hundreds % 4 > 0:
            out.append(chr(HUNDREDS + hundreds % 4))
    tens = TENS[number // 10]
    number %= 10
    units = chr(FIRST + number - 1) if number > 0 else ""
    if units == HE and tens == YOD:
        units, tens = VAV, TET
    if units == VAV and tens == YOD:
        units, tens = ZAYIN, TET
    result = "".join(out) + tens + units
    if len(result) > 1:
        return result[:-1] + '"' + result[-1]
    return result + "'"


class Context:

    def __init__(self, result=0):
        self.state = START
        self.result = result


def parse_by_char(ch, context):
    if ch == "'":
        token = SINGLE_QUOTE
    elif ch == '"':
        token = DOUBLE_QUOTE
    else:
        index = ord(ch) - FIRST
        if 0 <= index < len(VALUES):
            token, value = VALUES[index]
            if token == INVALID:
                return NOT_HEBREW_DIGIT
            context.result += value
        else:
            return NOT_HEBREW_DIGIT
    context.state = STATES[context.state * TOKENS + token]
    if context.state == ERR:
        return INVALID_HEBREW_NUMBER
    if context.state == END:
        return FOUND_END
    return CONTINUE


def is_digit(ch):
    index = ord(ch) - FIRST
    if 0 <= index < len(VALUES):
        return VALUES[index][1] >= 0
    return ch in "'\""
