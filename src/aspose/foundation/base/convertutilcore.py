from __future__ import annotations
from aspose.foundation.base.convertutilcore_partial_part_1 import cm_to_emu, cm_to_twip, eights_point_to_point, eights_point_to_twip, emu_to_twip, half_point_to_point, himetric_to_point, inch_to_pixel, inch_to_point, inch_to_twip, line_to_point, mm_to_pixel, mm_to_pixel_int, mm_to_twip, pixel_to_new_dpi, pixel_to_twip, point_to_eights_point, point_to_half_point, point_to_himetric, point_to_himetric_int, point_to_inch, point_to_line, point_to_micron, point_to_micron_int, point_to_pixel, point_to_pixel_int, point_to_pixel_int_ceiling, point_to_pixel_int_truncate, point_to_twip, twip_to_cm, twip_to_emu, twip_to_inch, twip_to_line, twip_to_mm, twip_to_pixel, twip_to_point

import math
import struct
from typing import overload

from aspose.foundation.base import imageconstants
from aspose.foundation.base.convertutilcore_partial_part_1 import point_to_pixel
from dotnet.drawing import Point, PointF, Rectangle, RectangleF, Size, SizeF
from aspose.foundation.base.mathutil import degrees_to_radians, double_to_int, radians_to_degrees


def _f32(value):
    try:
        return struct.unpack("f", struct.pack("f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _to_int32(value):
    if math.isnan(value):
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


def _wrap_int32(value):
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


def _int_div(a, b):
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


MaxFixedValue = 32767.0 + 65535.0 / 65536.0
MinFixedValue = -32768.0 - 65535.0 / 65536.0
MmPerInch = 25.4
CmPerInch = 2.54
PointsPerInch = 72.0
PointsPerHundredthInch = _f32(_f32(PointsPerInch) * _f32(0.01))
PointsPerThousandthInch = _f32(_f32(PointsPerInch) * _f32(0.001))
PixelsPerPointStandardResolution = _f32(imageconstants.StandardResolution / PointsPerInch)
PointsPerPixelStandardResolution = _f32(1.0 / PixelsPerPointStandardResolution)
PointsPerMm = PointsPerInch / MmPerInch
PointsPerTenthMm = _f32(_f32(PointsPerMm) * _f32(0.1))
PointsPerHundredthMm = _f32(_f32(PointsPerMm) * _f32(0.01))
PointsPerThousandthMm = _f32(_f32(PointsPerMm) * _f32(0.001))
PointsPerCm = PointsPerMm * 10
__points_per_line = 12.0
TwipsPerPoint = 20.0
TwipsPerHalfPoint = TwipsPerPoint / 2.0
TwipsPerInch = TwipsPerPoint * PointsPerInch
TwipsPerMm = TwipsPerPoint * PointsPerMm
TwipsPerCm = TwipsPerMm * 10
TwipsPerPicas = TwipsPerPoint * 12
__twips_per_line = TwipsPerPoint * __points_per_line
PointsPerTwip = 1.0 / TwipsPerPoint
EmusPerPoint = 12700.0
__emus_per_inch = EmusPerPoint * PointsPerInch
__emus_per_mm = EmusPerPoint * PointsPerMm
EmusPerTwip = EmusPerPoint * PointsPerTwip
LisPerPoint = 1000
__lis_per_inch = int(LisPerPoint * PointsPerInch)
LisPerTwip = int(LisPerPoint / TwipsPerPoint)
__lis_per_half_point = LisPerPoint // 2
WordLisPerPoint = 0x1000
MaxSizePoint = 1584.0
MaxSizeEmus = 1584 * EmusPerPoint
MinSizePoint = 0.75
MaxSizeTwip = int(MaxSizePoint * TwipsPerPoint)
MinSizeTwip = int(MinSizePoint * TwipsPerPoint)
MaxSizeLis = 1584 * LisPerPoint
DmlAnglesPerDegree = 60000.0


def _pixel_to_point(pixels, resolution):
    return (pixels / resolution) * PointsPerInch


def _pixel_to_emu(pixels, resolution):
    return float(double_to_int(_pixel_to_point(pixels, resolution) * EmusPerPoint))


def ceiling_twips_to_emus(emus: float) -> float:
    return math.ceil(emus / EmusPerTwip) * EmusPerTwip


def cm_to_inch(cm: float) -> float:
    return cm / CmPerInch


def cm_to_point(cm: float) -> float:
    return cm * PointsPerCm


def degrees_to_dml_angles(value: float) -> float:
    return value * DmlAnglesPerDegree


def dml_angles_to_degrees(value: float) -> float:
    return value / DmlAnglesPerDegree


def dml_angles_to_radians(dmlAngle: float) -> float:
    return degrees_to_radians(dmlAngle / DmlAnglesPerDegree)


def double_to_fixed(value: float) -> int:
    if value > MaxFixedValue:
        value = MaxFixedValue
    elif value < MinFixedValue:
        value = MinFixedValue
    return double_to_int(value * 65536.0)


def emu_to_inch(emus: int) -> float:
    return emus / __emus_per_inch


@overload
def emu_to_millimeter(emus: float, /) -> float: ...
@overload
def emu_to_millimeter(emus: int, /) -> float: ...
def emu_to_millimeter(emus: float | int, /) -> float:
    if isinstance(emus, int):
        return emus / __emus_per_mm
    return _f32(_f32(emus) / _f32(__emus_per_mm))


@overload
def emu_to_pixel(emu: int, /) -> float: ...
@overload
def emu_to_pixel(rectInEmu: RectangleF, /) -> RectangleF: ...
def emu_to_pixel(emu: int | RectangleF, /) -> float | RectangleF:
    if isinstance(emu, RectangleF):
        return RectangleF.from_ltrb(
            emu_to_pixel(_to_int32(emu.left)),
            emu_to_pixel(_to_int32(emu.top)),
            emu_to_pixel(_to_int32(emu.right)),
            emu_to_pixel(_to_int32(emu.bottom)),
        )
    return _f32(point_to_pixel(emu / EmusPerPoint))


@overload
def emu_to_point(emus: int, /) -> float: ...
@overload
def emu_to_point(emus: float, /) -> float: ...
@overload
def emu_to_point(rectInEmu: RectangleF, /) -> RectangleF: ...
def emu_to_point(emus: int | float | RectangleF, /) -> float | RectangleF:
    if isinstance(emus, RectangleF):
        return RectangleF(
            _f32(emu_to_point(emus.left)),
            _f32(emu_to_point(emus.top)),
            _f32(emu_to_point(emus.width)),
            _f32(emu_to_point(emus.height)),
        )
    return emus / EmusPerPoint


def fixed_to_double(value: int) -> float:
    return value / 65536.0


def half_point_to_li(halfPoints: float) -> int:
    return double_to_int(halfPoints * __lis_per_half_point)


def half_point_to_twip(halfPoints: int) -> float:
    return halfPoints * TwipsPerHalfPoint


def inch_to_cm(inches: float) -> float:
    return inches * CmPerInch


def li_to_half_point(lis: int) -> float:
    return _f32(_f32(lis) / float(__lis_per_half_point))


def li_to_li_rounded_by_pixels(value: int, resolution: float) -> int:
    pixels = li_to_pixel(value, resolution)
    return pixel_to_li(pixels, resolution)


def li_to_line(lis: int) -> float:
    return _f32(_f32(_f32(lis) / LisPerPoint) / 12.0)


@overload
def li_to_pixel(lis: float, resolution: float, /) -> int: ...
@overload
def li_to_pixel(width: int, /) -> int: ...
def li_to_pixel(lis: float | int, resolution: float = ..., /) -> int:
    if resolution is ...:
        resolution = 96
    return double_to_int(_f32(lis / LisPerPoint) / PointsPerInch * resolution)


@overload
def li_to_point(lis: int, /) -> float: ...
@overload
def li_to_point(li: Rectangle, /) -> RectangleF: ...
@overload
def li_to_point(li: Point, /) -> PointF: ...
def li_to_point(lis: int | Rectangle | Point, /) -> float | RectangleF | PointF:
    if isinstance(lis, Rectangle):
        return RectangleF(
            li_to_point(lis.x),
            li_to_point(lis.y),
            li_to_point(lis.width),
            li_to_point(lis.height),
        )
    if isinstance(lis, Point):
        return PointF(li_to_point(lis.x), li_to_point(lis.y))
    return _f32(_f32(lis) / LisPerPoint)


def li_to_point_from_size(li: Size) -> SizeF:
    return SizeF(li_to_point(li.width), li_to_point(li.height))


def li_to_twip(lis: int) -> int:
    return _int_div(lis, LisPerTwip)


def line_hundredth_to_twip(lineHundredths: int) -> int:
    return double_to_int(lineHundredths * __twips_per_line / 100.0)


def lis_to_twip_rounding_up(lis: int) -> int:
    twips = _int_div(lis, LisPerTwip)
    remainder = lis - twips * LisPerTwip
    rounding = 0 if remainder == 0 else 1
    return twips + rounding


@overload
def mm_to_emu(mm: float, /) -> int: ...
@overload
def mm_to_emu(mm: RectangleF, /) -> RectangleF: ...
def mm_to_emu(mm: float | RectangleF, /) -> int | RectangleF:
    if isinstance(mm, RectangleF):
        return RectangleF.from_ltrb(
            float(mm_to_emu(mm.left)),
            float(mm_to_emu(mm.top)),
            float(mm_to_emu(mm.right)),
            float(mm_to_emu(mm.bottom)),
        )
    return double_to_int(mm * __emus_per_mm)


def mm_to_point(mm: float) -> float:
    return mm * PointsPerMm


@overload
def pixel_to_emu(pixels: int, /) -> float: ...
@overload
def pixel_to_emu(pixels: int, resolution: float, /) -> float: ...
@overload
def pixel_to_emu(rectInPixels: RectangleF, resolution: float, /) -> RectangleF: ...
@overload
def pixel_to_emu(rectInPixels: RectangleF, /) -> RectangleF: ...
def pixel_to_emu(pixels: int | RectangleF, resolution: float = ..., /) -> float | RectangleF:
    if isinstance(pixels, RectangleF):
        if resolution is ...:
            std = imageconstants.StandardResolution
            return RectangleF(
                _f32(_pixel_to_emu(_to_int32(pixels.left), std)),
                _f32(_pixel_to_emu(_to_int32(pixels.top), std)),
                _f32(_pixel_to_emu(_to_int32(pixels.width), std)),
                _f32(_pixel_to_emu(_to_int32(pixels.height), std)),
            )
        return RectangleF.from_ltrb(
            _f32(_pixel_to_emu(_to_int32(pixels.left), resolution)),
            _f32(_pixel_to_emu(_to_int32(pixels.top), resolution)),
            _f32(_pixel_to_emu(_to_int32(pixels.right), resolution)),
            _f32(_pixel_to_emu(_to_int32(pixels.bottom), resolution)),
        )
    if resolution is ...:
        resolution = imageconstants.StandardResolution
    return _pixel_to_emu(pixels, resolution)


def pixel_to_li(pixels: float, resolution: float) -> int:
    return double_to_int((pixels / resolution) * __lis_per_inch)


def pixel_to_micro_meter(pixels: float, resolution: float) -> float:
    return _pixel_to_point(pixels, resolution) / PointsPerThousandthMm


def pixel_to_mm(pixels: float, resolution: float) -> float:
    return _pixel_to_point(pixels, resolution) / PointsPerMm


@overload
def pixel_to_point(pixels: float, /) -> float: ...
@overload
def pixel_to_point(rectInPixel: RectangleF, /) -> RectangleF: ...
@overload
def pixel_to_point(pixels: float, resolution: float, /) -> float: ...
def pixel_to_point(pixels: float | RectangleF, resolution: float = ..., /) -> float | RectangleF:
    if isinstance(pixels, RectangleF):
        return RectangleF.from_ltrb(
            _f32(pixel_to_point(pixels.left)),
            _f32(pixel_to_point(pixels.top)),
            _f32(pixel_to_point(pixels.right)),
            _f32(pixel_to_point(pixels.bottom)),
        )
    if resolution is ...:
        resolution = imageconstants.StandardResolution
    return _pixel_to_point(pixels, resolution)


def point_to_cm(points: float) -> float:
    return (points * CmPerInch) / PointsPerInch


@overload
def point_to_emu(points: int, /) -> int: ...
@overload
def point_to_emu(points: float, /) -> int: ...
@overload
def point_to_emu(rectInPoints: RectangleF, /) -> RectangleF: ...
@overload
def point_to_emu(sizeInPoints: SizeF, /) -> SizeF: ...
def point_to_emu(points: int | float | RectangleF | SizeF, /) -> int | RectangleF | SizeF:
    if isinstance(points, RectangleF):
        return RectangleF.from_ltrb(
            float(point_to_emu(points.left)),
            float(point_to_emu(points.top)),
            float(point_to_emu(points.right)),
            float(point_to_emu(points.bottom)),
        )
    if isinstance(points, SizeF):
        return SizeF(
            float(point_to_emu(points.width)),
            float(point_to_emu(points.height)),
        )
    return double_to_int(points * EmusPerPoint)


@overload
def point_to_li(points: float, /) -> int: ...
@overload
def point_to_li(points: int, /) -> int: ...
@overload
def point_to_li(pt: RectangleF, /) -> Rectangle: ...
@overload
def point_to_li(pt: PointF, /) -> Point: ...
def point_to_li(points: float | int | RectangleF | PointF, /) -> int | Rectangle | Point:
    if isinstance(points, RectangleF):
        return Rectangle(
            point_to_li(points.x),
            point_to_li(points.y),
            point_to_li(points.width),
            point_to_li(points.height),
        )
    if isinstance(points, PointF):
        return Point(point_to_li(points.x), point_to_li(points.y))
    if isinstance(points, int):
        return double_to_int(_wrap_int32(points * LisPerPoint))
    return double_to_int(points * LisPerPoint)


def point_to_mm(points: float) -> float:
    return points / PointsPerMm


def radians_to_dml_angles(value: float) -> float:
    return radians_to_degrees(value) * DmlAnglesPerDegree


def twip_to_li(twips: int) -> int:
    return _wrap_int32(twips * LisPerTwip)


def twip_to_picas(twips: float) -> float:
    return twips / TwipsPerPicas