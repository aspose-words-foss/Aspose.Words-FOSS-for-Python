from __future__ import annotations
import math
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import imageconstants
    from aspose.foundation.base import mathutil
    from dotnet.drawing import Rectangle
    from dotnet.drawing import RectangleF
    from dotnet.drawing import Size
    from dotnet.drawing import SizeF
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


def cm_to_emu(cmValue: float) -> int:
    return twip_to_emu(cm_to_twip(cmValue))


def cm_to_twip(cm: float) -> int:
    from aspose.foundation.base import convertutilcore
    return mathutil.double_to_int(cm * convertutilcore.TwipsPerCm)


def eights_point_to_point(eightsPoints: int) -> float:
    return eightsPoints / 8.0


def eights_point_to_twip(eightsPoint: int) -> int:
    return mathutil.double_to_int(eightsPoint * 2.5)


def emu_to_twip(emus: int) -> int:
    from aspose.foundation.base import convertutilcore
    return mathutil.double_to_int(emus / convertutilcore.EmusPerTwip)


def half_point_to_point(halfPoints: int) -> float:
    return halfPoints / 2.0


def himetric_to_point(himetrics: float) -> float:
    from aspose.foundation.base import convertutilcore
    return himetrics * convertutilcore.PointsPerHundredthMm


@overload
def inch_to_pixel(inches: float, /) -> float: ...
@overload
def inch_to_pixel(inches: float, resolution: float, /) -> float: ...
def inch_to_pixel(inches: float, resolution: float = ..., /) -> float:
    if resolution is ...:
        resolution = imageconstants.StandardResolution
    return inches * resolution


def inch_to_point(inches: float) -> float:
    from aspose.foundation.base import convertutilcore
    return inches * convertutilcore.PointsPerInch


@overload
def inch_to_twip(inches: float, /) -> int: ...
@overload
def inch_to_twip(x: float, y: float, /) -> Size: ...
def inch_to_twip(inches: float, y: float = ..., /) -> int | Size:
    from aspose.foundation.base import convertutilcore
    if y is ...:
        return mathutil.double_to_int(inches * convertutilcore.TwipsPerInch)
    return Size(inch_to_twip(inches), inch_to_twip(y))


def line_to_point(lines: float) -> float:
    from aspose.foundation.base import convertutilcore
    return lines * convertutilcore.__points_per_line


@overload
def mm_to_pixel(mm: float, /) -> float: ...
@overload
def mm_to_pixel(mm: float, resolution: float, /) -> float: ...
def mm_to_pixel(mm: float, resolution: float = ..., /) -> float:
    from aspose.foundation.base import convertutilcore
    if resolution is ...:
        resolution = imageconstants.StandardResolution
    return mm * resolution / convertutilcore.MmPerInch


def mm_to_pixel_int(mm: float) -> int:
    return mathutil.double_to_int(mm_to_pixel(mm))


@overload
def mm_to_twip(mm: float, /) -> int: ...
@overload
def mm_to_twip(x: float, y: float, /) -> Size: ...
def mm_to_twip(mm: float, y: float = ..., /) -> int | Size:
    from aspose.foundation.base import convertutilcore
    if y is ...:
        return mathutil.double_to_int(mm * convertutilcore.TwipsPerMm)
    return Size(mm_to_twip(mm), mm_to_twip(y))


def pixel_to_new_dpi(pixels: float, oldDpi: float, newDpi: float) -> int:
    return mathutil.double_to_int(pixels * newDpi / oldDpi)


def pixel_to_twip(pixels: float, resolution: float) -> int:
    from aspose.foundation.base import convertutilcore
    return mathutil.double_to_int((pixels / resolution) * convertutilcore.TwipsPerInch)


def point_to_eights_point(points: float) -> int:
    return mathutil.double_to_int(points * 8.0)


def point_to_half_point(points: float) -> int:
    # Rounds to int up, as the C# does (WORDSNET-8388).
    return doublepal.round_to_int_up(points * 2.0)


def point_to_himetric(points: float) -> float:
    from aspose.foundation.base import convertutilcore
    return points / convertutilcore.PointsPerHundredthMm


def point_to_himetric_int(points: float) -> int:
    return mathutil.double_to_int(point_to_himetric(points))


def point_to_inch(points: float) -> float:
    from aspose.foundation.base import convertutilcore
    return points / convertutilcore.PointsPerInch


def point_to_line(points: float) -> float:
    from aspose.foundation.base import convertutilcore
    return points / convertutilcore.__points_per_line


def point_to_micron(points: float) -> float:
    from aspose.foundation.base import convertutilcore
    return points / convertutilcore.PointsPerThousandthMm


def point_to_micron_int(points: float) -> int:
    return mathutil.double_to_int(point_to_micron(points))


@overload
def point_to_pixel(points: float, /) -> float: ...
@overload
def point_to_pixel(points: float, resolution: float, /) -> float: ...
def point_to_pixel(points: float, resolution: float = ..., /) -> float:
    from aspose.foundation.base import convertutilcore
    if resolution is ...:
        resolution = imageconstants.StandardResolution
    return (points / convertutilcore.PointsPerInch) * resolution


@overload
def point_to_pixel_int(points: float, /) -> int: ...
@overload
def point_to_pixel_int(points: float, resolution: float, /) -> int: ...
@overload
def point_to_pixel_int(sizePoints: SizeF, scale: float, horizontalDpi: float, verticalDpi: float, /) -> Size: ...
def point_to_pixel_int(points: float | SizeF, resolution: float = ..., horizontalDpi: float = ..., verticalDpi: float = ..., /) -> int | Size:
    if isinstance(points, SizeF):
        scale = resolution
        if scale <= 0:
            raise ArgumentOutOfRangeException("scale")
        if horizontalDpi <= 0:
            raise ArgumentOutOfRangeException("dpi")
        if verticalDpi <= 0:
            raise ArgumentOutOfRangeException("dpi")
        return Size(
            max(point_to_pixel_int(points.width * scale, horizontalDpi), 1),
            max(point_to_pixel_int(points.height * scale, verticalDpi), 1),
        )
    if resolution is ...:
        return mathutil.double_to_int(point_to_pixel(points))
    return mathutil.double_to_int(point_to_pixel(points, resolution))


@overload
def point_to_pixel_int_ceiling(points: float, resolution: float, /) -> int: ...
@overload
def point_to_pixel_int_ceiling(points: float, /) -> int: ...
@overload
def point_to_pixel_int_ceiling(sizePoints: SizeF, scale: float, horizontalDpi: float, verticalDpi: float, /) -> Size: ...
@overload
def point_to_pixel_int_ceiling(rectanglePoints: RectangleF, scale: float, horizontalDpi: float, verticalDpi: float, /) -> Rectangle: ...
@overload
def point_to_pixel_int_ceiling(points: float, scale: float, dpi: float, /) -> int: ...
@overload
def point_to_pixel_int_ceiling(points: float, scale: float, dpi: float, minValue: int, /) -> int: ...
def point_to_pixel_int_ceiling(points: float | SizeF | RectangleF, resolution: float = ..., horizontalDpi: float = ..., verticalDpi: float | int = ..., /) -> int | Size | Rectangle:
    if isinstance(points, SizeF):
        scale = resolution
        return Size(
            point_to_pixel_int_ceiling(points.width, scale, horizontalDpi),
            point_to_pixel_int_ceiling(points.height, scale, verticalDpi),
        )
    if isinstance(points, RectangleF):
        scale = resolution
        return Rectangle.from_ltrb(
            point_to_pixel_int_ceiling(points.left, scale, horizontalDpi, 0),
            point_to_pixel_int_ceiling(points.top, scale, verticalDpi, 0),
            point_to_pixel_int_ceiling(points.right, scale, horizontalDpi, 0),
            point_to_pixel_int_ceiling(points.bottom, scale, verticalDpi, 0),
        )
    if horizontalDpi is ...:
        if resolution is ...:
            resolution = imageconstants.StandardResolution
        return max(math.ceil(point_to_pixel(points, resolution)), 1)
    scale = resolution
    dpi = horizontalDpi
    min_value = 1 if verticalDpi is ... else verticalDpi
    if scale <= 0:
        raise ArgumentOutOfRangeException("scale")
    if dpi <= 0:
        raise ArgumentOutOfRangeException("dpi")
    return max(math.ceil(point_to_pixel(points * scale, dpi)), min_value)


def point_to_pixel_int_truncate(points: float, resolution: float) -> int:
    return mathutil.truncate(point_to_pixel(points, resolution))


def point_to_twip(points: float) -> int:
    from aspose.foundation.base import convertutilcore
    return mathutil.double_to_int(points * convertutilcore.TwipsPerPoint)


def twip_to_cm(twips: int) -> float:
    from aspose.foundation.base import convertutilcore
    return twips / convertutilcore.TwipsPerCm


def twip_to_emu(twips: int) -> int:
    from aspose.foundation.base import convertutilcore
    return mathutil.double_to_int(twips * convertutilcore.EmusPerTwip)


def twip_to_inch(twips: int) -> float:
    from aspose.foundation.base import convertutilcore
    return twips / convertutilcore.TwipsPerInch


def twip_to_line(twips: int) -> float:
    return twips / 240.0


def twip_to_mm(twips: int) -> float:
    from aspose.foundation.base import convertutilcore
    return twips / convertutilcore.TwipsPerMm


def twip_to_pixel(twips: int) -> int:
    return point_to_pixel_int(twip_to_point(twips))


@overload
def twip_to_point(twips: int, /) -> float: ...
@overload
def twip_to_point(twips: float, /) -> float: ...
def twip_to_point(twips: int | float, /) -> float:
    from aspose.foundation.base import convertutilcore
    return twips / convertutilcore.TwipsPerPoint