from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')


def inch_to_point(inches: float) -> float:
    return convertutilcore.inch_to_point(inches)


def millimeter_to_point(millimeters: float) -> float:
    return convertutilcore.mm_to_point(millimeters)


def pixel_to_new_dpi(pixels: float, oldDpi: float, newDpi: float) -> int:
    return convertutilcore.pixel_to_new_dpi(pixels, oldDpi, newDpi)


@overload
def pixel_to_point(pixels: float, /) -> float: ...


@overload
def pixel_to_point(pixels: float, resolution: float, /) -> float: ...


def pixel_to_point(pixels: float, resolution: float = ..., /) -> float:
    if resolution is ...:
        return convertutilcore.pixel_to_point(pixels)
    return convertutilcore.pixel_to_point(pixels, resolution)


def point_to_inch(points: float) -> float:
    return convertutilcore.point_to_inch(points)


@overload
def point_to_pixel(points: float, /) -> float: ...


@overload
def point_to_pixel(points: float, resolution: float, /) -> float: ...


def point_to_pixel(points: float, resolution: float = ..., /) -> float:
    if resolution is ...:
        return convertutilcore.point_to_pixel(points)
    return convertutilcore.point_to_pixel(points, resolution)


pixel_to_new_dpi = _api.keywords(pixel_to_new_dpi, True, [['pixels', 'oldDpi', 'newDpi']])
pixel_to_point = _api.keywords(pixel_to_point, True, [['pixels'], ['pixels', 'resolution']])
point_to_pixel = _api.keywords(point_to_pixel, True, [['points'], ['points', 'resolution']])
