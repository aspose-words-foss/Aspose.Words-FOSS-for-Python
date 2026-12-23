import math
import struct

INTEGER = "integer"
FLOATING_POINT = "floating-point"
LOG10_2 = 0.30102999566398119521373889472449


class NumberBuffer:

    def __init__(self, kind):
        self.kind = kind
        self.digits = []
        self.scale = 0
        self.is_negative = False


class FloatKind:

    def __init__(self, mantissa_bits, exponent_bits, bias, buffer_length, round_trip_digits, custom_precision):
        self.mantissa_bits = mantissa_bits
        self.exponent_mask = (1 << exponent_bits) - 1
        self.sign_shift = mantissa_bits + exponent_bits
        self.bias = bias
        self.buffer_length = buffer_length
        self.round_trip_digits = round_trip_digits
        self.custom_precision = custom_precision


DOUBLE = FloatKind(52, 11, 1023, 767 + 1 + 1, 17, 15)
SINGLE = FloatKind(23, 8, 127, 112 + 1 + 1, 9, 7)


def integer(value):
    number = NumberBuffer(INTEGER)
    number.is_negative = value < 0
    number.digits = list(str(abs(value))) if value else []
    number.scale = len(number.digits)
    return number


def single_bits(value):
    try:
        return struct.unpack("<I", struct.pack("<f", value))[0]
    except OverflowError:
        return 0xFF800000 if value < 0 else 0x7F800000


def single_value(value):
    return struct.unpack("<f", struct.pack("<I", single_bits(value)))[0]


def double_bits(value):
    return struct.unpack("<Q", struct.pack("<d", value))[0]


def _fraction_and_exponent(bits, kind):
    fraction = bits & ((1 << kind.mantissa_bits) - 1)
    exponent = (bits >> kind.mantissa_bits) & kind.exponent_mask
    if exponent != 0:
        return fraction | (1 << kind.mantissa_bits), exponent - (kind.bias + kind.mantissa_bits)
    return fraction, 1 - (kind.bias + kind.mantissa_bits)


def dragon4(bits, kind, cutoff, significant, number):
    mantissa, exponent = _fraction_and_exponent(bits, kind)
    unequal = False
    if mantissa >> kind.mantissa_bits:
        high_bit = kind.mantissa_bits
        unequal = mantissa == 1 << kind.mantissa_bits
    else:
        high_bit = mantissa.bit_length() - 1
    digits, decimal_exponent = _dragon4(mantissa, exponent, high_bit, unequal, cutoff, significant,
                                        kind.buffer_length)
    number.scale = decimal_exponent + 1
    number.digits = digits


def _dragon4(mantissa, exponent, high_bit, unequal, cutoff, significant, buffer_length):
    if unequal:
        if exponent > 0:
            value = (4 * mantissa) << exponent
            scale = 4
            low = 1 << exponent
        else:
            value = 4 * mantissa
            scale = 1 << (-exponent + 2)
            low = 1
    else:
        if exponent > 0:
            value = (2 * mantissa) << exponent
            scale = 2
            low = 1 << exponent
        else:
            value = 2 * mantissa
            scale = 1 << (-exponent + 1)
            low = 1
    high = 2 * low if unequal else low
    digit_exponent = math.ceil((high_bit + exponent) * LOG10_2 - 0.69)
    if digit_exponent > 0:
        scale *= 10 ** digit_exponent
    elif digit_exponent < 0:
        power = 10 ** -digit_exponent
        value *= power
        low *= power
        high = 2 * low if unequal else low
    even = mantissa % 2 == 0
    if cutoff == -1:
        too_low = value + high >= scale if even else value + high > scale
    else:
        too_low = value >= scale
    if too_low:
        digit_exponent += 1
    else:
        value *= 10
        low *= 10
        high = 2 * low if unequal else low
    cutoff_exponent = digit_exponent - buffer_length
    if cutoff != -1:
        desired = digit_exponent - cutoff if significant else -cutoff
        cutoff_exponent = max(cutoff_exponent, desired)
    digit_exponent -= 1
    decimal_exponent = digit_exponent
    out = []
    lo = hi = False
    if cutoff == -1:
        while True:
            digit, value = divmod(value, scale)
            above = value + high
            if even:
                lo, hi = value <= low, above >= scale
            else:
                lo, hi = value < low, above > scale
            if lo or hi or digit_exponent == cutoff_exponent:
                break
            out.append(digit)
            value *= 10
            low *= 10
            high = 2 * low if unequal else low
            digit_exponent -= 1
    elif digit_exponent >= cutoff_exponent:
        while True:
            digit, value = divmod(value, scale)
            if value == 0 or digit_exponent <= cutoff_exponent:
                break
            out.append(digit)
            value *= 10
            digit_exponent -= 1
    else:
        digit, value = divmod(value, scale)
        if digit > 5 or (digit == 5 and value != 0):
            decimal_exponent += 1
            digit = 1
        return [str(digit)], decimal_exponent
    round_down = lo
    if lo == hi:
        value *= 2
        round_down = value < scale
        if value == scale:
            round_down = digit & 1 == 0
    if round_down:
        out.append(digit)
    elif digit == 9:
        while True:
            if not out:
                out.append(1)
                decimal_exponent += 1
                break
            last = out.pop()
            if last != 9:
                out.append(last + 1)
                break
    else:
        out.append(digit + 1)
    return [str(d) for d in out], decimal_exponent
