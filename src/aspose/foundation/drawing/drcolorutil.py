import math
import struct

from aspose.foundation.base import mathutil

ColorDifferenceThreshold: int = 10


def _single(value: float) -> float:
    # Rounds to IEEE single precision, as C# float arithmetic does.
    return struct.unpack("<f", struct.pack("<f", value))[0]


def _int32(value: int) -> int:
    # C# int arithmetic wraps around at 32 bits.
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _int_remainder(dividend: int, divisor: int) -> int:
    # C# % takes the sign of the dividend, Python's % the sign of the divisor.
    magnitude = abs(dividend) % abs(divisor)
    return -magnitude if dividend < 0 else magnitude


def _math_abs(value: int) -> int:
    # Math.Abs(int) throws for int.MinValue.
    if value == -0x80000000:
        raise OverflowError(
            "Negating the minimum value of a twos complement number is invalid."
        )
    return -value if value < 0 else value


def _to_byte(value: float) -> int:
    # (byte) of a float truncates toward zero and saturates; NaN gives 0.
    if math.isnan(value) or value <= 0.0:
        return 0
    if value >= 255.0:
        return 255
    return int(value)


def convert_to_cmyk(redComponent: int, greenComponent: int, blueComponent: int) -> list[int]:
    cmykBytes = [0, 0, 0, 0]
    maxColorValue = 255.0

    red = _single(redComponent / maxColorValue)
    green = _single(greenComponent / maxColorValue)
    blue = _single(blueComponent / maxColorValue)

    black = mathutil.min(
        _single(1.0 - red), _single(1.0 - green), _single(1.0 - blue)
    )
    if black == 1:
        cyan = magenta = yellow = 0.0
    else:
        oneMinusBlack = _single(1.0 - black)
        cyan = _single(_single(_single(1.0 - red) - black) / oneMinusBlack)
        magenta = _single(_single(_single(1.0 - green) - black) / oneMinusBlack)
        yellow = _single(_single(_single(1.0 - blue) - black) / oneMinusBlack)

    cmykBytes[0] = _to_byte(_single(cyan * maxColorValue))
    cmykBytes[1] = _to_byte(_single(magenta * maxColorValue))
    cmykBytes[2] = _to_byte(_single(yellow * maxColorValue))
    cmykBytes[3] = _to_byte(_single(black * maxColorValue))

    return cmykBytes


def get_palette_index(pixelByte: int, colorIndex: int, bitsPerComponent: int) -> int:
    startBitInByte = _int_remainder(_int32(colorIndex * bitsPerComponent), 8)
    mask = (1 << (bitsPerComponent & 31)) - 1
    shift = startBitInByte & 31
    paletteIndex = (pixelByte & _int32(mask << shift)) >> shift

    return paletteIndex


def is_shade_of_gray(r: int, g: int, b: int) -> bool:
    return (
        _math_abs(_int32(r - g)) < ColorDifferenceThreshold
        and _math_abs(_int32(g - b)) < ColorDifferenceThreshold
    )