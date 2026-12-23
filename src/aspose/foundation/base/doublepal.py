import math
import struct


def _to_signed_int32(bits: int) -> int:
    bits &= 0xFFFFFFFF
    if bits >= 0x80000000:
        return bits - 0x100000000
    return bits


def _pow10(digits: int) -> float:
    # Math.Pow(10, digits): an overflow is +Infinity, not an error.
    try:
        return math.pow(10.0, digits)
    except OverflowError:
        return math.inf


def _truncate(value: float) -> float:
    # Math.Truncate: keeps NaN and the infinities, and the sign of a zero.
    if math.isnan(value) or math.isinf(value):
        return value
    return math.copysign(float(math.trunc(value)), value)


def _divide(a: float, b: float) -> float:
    # IEEE division: a zero divisor gives NaN or an infinity, not an error.
    if b == 0.0:
        if a == 0.0 or math.isnan(a):
            return math.nan
        return math.copysign(math.inf, a) * math.copysign(1.0, b)
    return a / b


def get_hash_code(value: float) -> int:
    # Double.GetHashCode: the low and high halves of the bits, XORed;
    # every NaN and both zeros hash alike.
    bits = struct.unpack("<q", struct.pack("<d", value))[0]
    if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
        bits &= 0x7FF0000000000000
    low = bits & 0xFFFFFFFF
    high = (bits >> 32) & 0xFFFFFFFF
    return _to_signed_int32(low ^ high)


def round_to_int_up(value: float) -> int:
    # (int)Math.Round(value, MidpointRounding.AwayFromZero): the cast saturates, and NaN gives 0.
    if math.isnan(value):
        return 0
    if math.isinf(value):
        return 2147483647 if value > 0 else -2147483648
    magnitude = abs(value)
    whole = math.floor(magnitude)
    if magnitude - whole >= 0.5:
        whole += 1
    rounded = -whole if value < 0 else whole
    return max(-2147483648, min(2147483647, rounded))


def to_int(value: float) -> int:
    # (int)value: truncates toward zero and saturates; NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


def trim(value: float, digits: int) -> float:
    p = _pow10(digits)
    return _divide(_truncate(value * p), p)