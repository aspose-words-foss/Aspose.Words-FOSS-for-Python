import builtins
import math
import struct
from decimal import Decimal
from typing import overload

from aspose.foundation.base import argumentutil
from dotnet.exceptions import ArgumentException
from dotnet.drawing import Point, PointF, Rectangle, RectangleF


def _int32(v: int) -> int:
    return ((v + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _cs_div(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def _cs_mod(a: int, b: int) -> int:
    return a - _cs_div(a, b) * b


def _sat_cast(v, lo: int, hi: int) -> int:
    if v != v:
        return 0
    if v >= hi:
        return hi
    if v <= lo:
        return lo
    return math.trunc(v)


def _pow10(e: int) -> float:
    try:
        return math.pow(10.0, e)
    except OverflowError:
        return math.inf


__primes_for_hashtable: list[int] = [
    3, 7, 11, 17, 23, 29, 37, 47, 59, 71, 89, 107, 131, 163, 197, 239, 293, 353, 431, 521, 631, 761,
    919, 1103, 1327, 1597, 1931, 2333, 2801, 3371, 4049, 4861, 5839, 7013, 8419, 10103, 12143,
    14591, 17519, 21023, 25229, 30293, 36353, 43627, 52361, 62851, 75431, 90523, 108631, 130363,
    156437, 187751, 225307, 270371, 324449, 389357, 467237, 560689, 672827, 807403, 968897, 1162687,
    1395263, 1674319, 2009191, 2411033, 2893249, 3471899, 4166287, 4999559, 5999471, 7199369,
]


@overload
def are_equal(value1: float, value2: float, /) -> bool: ...
@overload
def are_equal(value1: float, value2: float, tolerance: float, /) -> bool: ...
@overload
def are_equal(point1: PointF, point2: PointF, /) -> bool: ...
@overload
def are_equal(r1: RectangleF, r2: RectangleF, /) -> bool: ...
def are_equal(value1: float | PointF | RectangleF, value2: float | PointF | RectangleF, tolerance: float = ..., /) -> bool:
    if isinstance(value1, PointF):
        return are_equal(value1.x, value2.x) and are_equal(value1.y, value2.y)
    if isinstance(value1, RectangleF):
        return (
            are_equal(value1.x, value2.x)
            and are_equal(value1.y, value2.y)
            and are_equal(value1.width, value2.width)
            and are_equal(value1.height, value2.height)
        )
    if tolerance is Ellipsis:
        tolerance = 1e-10
    return abs(value1 - value2) < abs(tolerance)


def cast_double_to_int(value: float) -> int:
    temp = _sat_cast(value, -9223372036854775808, 9223372036854775807)
    return _int32(temp)


def cast_int_to_short(value: int) -> int:
    r = _cs_mod(value, 65536)
    return -(65536 - r) if r > 32767 else r


def degrees_to_radians(degrees: float) -> float:
    return (math.pi / 180) * degrees


def div_up(value: int, divider: int) -> int:
    result = _cs_div(value, divider)
    if value % divider != 0:
        result += 1
    return _int32(result)


def divide(dividend: int, divisor: int) -> int:
    return mul_div(1, dividend, divisor)


def double_to_int(value: float) -> int:
    if math.isinf(value) or math.isnan(value) or value == 1.7976931348623157e308:
        return -2147483648
    return _sat_cast(round(value), -2147483648, 2147483647)


def double_to_short(value: float) -> int:
    x = value if (math.isnan(value) or math.isinf(value)) else round(value)
    u = _sat_cast(x, -2147483648, 2147483647) & 0xFFFF
    return ((u + 0x8000) & 0xFFFF) - 0x8000


def factorial(n: int) -> int:
    r = 1
    while n > 1:
        r = _int32(r * n)
        n -= 1
    return r


@overload
def fit_to_range(value: float, minValue: float, maxValue: float, /) -> float: ...
@overload
def fit_to_range(value: int, minValue: int, maxValue: int, /) -> int: ...
def fit_to_range(value: float | int, minValue: float | int, maxValue: float | int, /) -> float | int:
    return builtins.min(builtins.max(value, minValue), maxValue)


def get_mean(values: list[float]) -> float:
    result = 0.0
    for v in values:
        result += v
    n = len(values)
    return result / n if n != 0 else math.nan


def get_number_after_point(value: float) -> int:
    exponent = Decimal(f"{value:.15g}").as_tuple().exponent
    return int(builtins.max(0, -exponent))


def get_polyline_y(x: int, function: list[Point]) -> int:
    if x < function[0].x:
        return 0
    length = len(function)

    range_id = 1
    while range_id < length:
        if function[range_id - 1].x >= function[range_id].x:
            raise ArgumentException("The array of points is given incorrectly.")
        if x < function[range_id].x:
            break
        range_id += 1

    if range_id == length:
        range_id -= 1

    if range_id - 1 < 0:
        raise IndexError("Index was outside the bounds of the array.")

    x0 = function[range_id - 1].x
    x1 = function[range_id].x
    y0 = function[range_id - 1].y
    y1 = function[range_id].y

    product = _int32((x - x0) * (y1 - y0))
    return _int32(y0 + _cs_div(product, x1 - x0))


def get_precision(value: float) -> int:
    # Remove integer part of value.
    value -= _sat_cast(value, -2147483648, 2147483647)

    if is_zero(value):
        return 0

    lg = math.log10(value) if value > 0 else math.nan
    lg = lg if (math.isnan(lg) or math.isinf(lg)) else float(round(lg))
    power = double_to_int(lg)
    value *= _pow10(-power)
    value -= _sat_cast(value, -2147483648, 2147483647)

    power -= get_number_after_point(value) + 1
    return power


def get_prime_for_hashtable(min: int) -> int:
    argumentutil.check_non_negative(min, "min")

    for prime in __primes_for_hashtable:
        if prime >= min:
            return prime

    # Outside of our predefined table. Compute the hard way.
    for i in range(min | 1, 2147483647, 2):
        if is_prime(i):
            return i

    return min


def get_standard_deviation(values: list[float]) -> float:
    mean = get_mean(values)
    sum_of_squares = 0.0

    for v in values:
        sum_of_squares += math.pow(v - mean, 2)

    den = len(values) - 1
    variance = sum_of_squares / den if den != 0 else math.nan

    return math.sqrt(variance)


def get_tolerance(value: float) -> float:
    precision = min(-10, get_precision(value))
    return math.pow(10, precision)


def int_bits_to_float(bits: int) -> float:
    sign = 1 if (bits & 0x80000000) == 0 else -1
    exponent = (bits & 0x7F800000) >> 23
    mantissa = bits & 0x007FFFFF

    mantissa |= 0x00800000
    # Calculate the result:
    value = float(sign * mantissa * math.pow(2, exponent - 150))
    try:
        return struct.unpack("f", struct.pack("f", value))[0]
    except OverflowError:
        return math.inf if value > 0 else -math.inf


@overload
def is_greater_or_equal(leftHandOperand: float, rightHandOperand: float, /) -> bool: ...
@overload
def is_greater_or_equal(leftHandOperand: float, rightHandOperand: float, tolerance: float, /) -> bool: ...
def is_greater_or_equal(leftHandOperand: float, rightHandOperand: float, tolerance: float = ..., /) -> bool:
    if tolerance is Ellipsis:
        return (leftHandOperand > rightHandOperand) or are_equal(leftHandOperand, rightHandOperand)
    return (leftHandOperand > rightHandOperand) or are_equal(leftHandOperand, rightHandOperand, tolerance)


def is_in_range(value: int, minValue: int, maxValue: int) -> bool:
    if minValue > maxValue:
        return (value <= minValue) and (value >= maxValue)

    return (value >= minValue) and (value <= maxValue)


@overload
def is_less_or_equal(leftHandOperand: float, rightHandOperand: float, /) -> bool: ...
@overload
def is_less_or_equal(leftHandOperand: float, rightHandOperand: float, tolerance: float, /) -> bool: ...
def is_less_or_equal(leftHandOperand: float, rightHandOperand: float, tolerance: float = ..., /) -> bool:
    if tolerance is Ellipsis:
        return (leftHandOperand < rightHandOperand) or are_equal(leftHandOperand, rightHandOperand)
    return (leftHandOperand < rightHandOperand) or are_equal(leftHandOperand, rightHandOperand, tolerance)


def is_min_value(value: float) -> bool:
    return are_equal(value, -1.7976931348623157e308)


def is_odd(value: int) -> bool:
    return (value & 0x01) != 0


def is_prime(candidate: int) -> bool:
    if (candidate & 1) != 0:
        limit = int(math.sqrt(candidate)) if candidate >= 0 else 0
        for divisor in range(3, limit + 1, 2):
            if candidate % divisor == 0:
                return False

        return True

    return candidate == 2


@overload
def is_zero(value: float, /) -> bool: ...
@overload
def is_zero(value: int, /) -> bool: ...
@overload
def is_zero(*values: float) -> bool: ...
def is_zero(value: float | int | list[float], /) -> bool:
    if isinstance(value, list):
        for v in value:
            if not is_zero(v):
                return False
        return True
    if isinstance(value, int):
        return value == 0
    return abs(value) < 5e-324


def is_zero_angle(angle: float) -> bool:
    return is_zero(normalize_angle(angle))


def matrix_multiply(squareMatrix: list[float], vector: list[float]) -> list[float]:
    length = len(vector)

    result = [0.0] * length
    for i in range(len(squareMatrix)):
        result[i // length] += squareMatrix[i] * vector[i % length]
    return result


def max(list: list[int] | list[float], /) -> int | float:

    result = list[0]
    for i in range(1, len(list)):
        result = builtins.max(result, list[i])

    return result


def min(*list: float) -> float:
    result = 3.4028234663852886e38
    for v in list:
        result = builtins.min(result, v)

    return result


def mul_div(p1: int, p2: int, divisor: int) -> int:
    product = p1 * p2
    result = _int32(_cs_div(product, divisor))

    remainder = _int32(_cs_mod(product, divisor))
    min_round_up_remainder = _cs_div(divisor, 2) + _cs_mod(divisor, 2)
    if remainder >= min_round_up_remainder and remainder != 0:
        result = _int32(result + 1)

    return result


def normalize_angle(angle: float) -> float:
    if abs(angle) >= 360:
        angle = math.nan if math.isinf(angle) else math.fmod(angle, 360)

    if angle < 0:
        angle += 360

    return angle


def normalize_angle_radians(angle: float) -> float:
    return degrees_to_radians(normalize_angle(radians_to_degrees(angle)))


@overload
def normalize_rectangle(rectangle: RectangleF, /) -> RectangleF: ...
@overload
def normalize_rectangle(rectangle: Rectangle, /) -> Rectangle: ...
def normalize_rectangle(rectangle: RectangleF | Rectangle, /) -> RectangleF | Rectangle:
    cls = Rectangle if isinstance(rectangle, Rectangle) else RectangleF
    result = rectangle
    if result.width < 0:
        result = cls(result.x + result.width, result.y, -result.width, result.height)
    if result.height < 0:
        result = cls(result.x, result.y + result.height, result.width, -result.height)
    return result


def normalize_zero(value: float) -> float:
    # According to IEEE 754, -0 and +0 compare as equal.
    return 0.0 if value == 0.0 else value


def radians_to_degrees(radians: float) -> float:
    return (180 / math.pi) * radians


def round_up(value: int, divider: int) -> int:
    return _int32(div_up(value, divider) * divider)


def sqr(f: float) -> float:
    return f * f


def truncate(value: float) -> int:
    return _sat_cast(value, -2147483648, 2147483647)