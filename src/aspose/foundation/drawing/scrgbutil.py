import math

from aspose.foundation.base import mathutil


def de_linearize(component: float) -> float:
    if component < 0.0:
        return 0.0
    elif component <= 0.0031308:
        return component * 12.92
    elif component < 1.0:
        return 1.055 * math.pow(component, (1.0 / 2.4)) - 0.055
    else:
        return 1.0


def linearize(component: float) -> float:
    if component < 0.0:
        return 0.0
    if component <= 0.04045:
        return component / 12.92
    if component <= 1.0:
        return math.pow((component + 0.055) / 1.055, 2.4)
    return 1.0


def rgb_to_sc_rgb(component: int) -> float:
    normalized_component = component / 255.0
    return linearize(normalized_component)


def sc_rgb_to_rgb(component: float) -> int:
    normalized_component = de_linearize(component)
    return mathutil.double_to_int(normalized_component * 255.0)