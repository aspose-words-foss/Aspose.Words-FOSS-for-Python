from __future__ import annotations

import math
from decimal import Decimal

MAX_FIXED_SCALE = 15
MIN_FIXED_SCALE = -3


def _double(value: float) -> str:
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "-∞" if value < 0 else "∞"
    if value == 0:
        return "-0" if math.copysign(1.0, value) < 0 else "0"
    sign, digits, exponent = Decimal(repr(abs(value))).as_tuple()
    text = "".join(map(str, digits)).rstrip("0") or "0"
    scale = len(digits) + exponent
    head = "-" if value < 0 else ""
    if scale > MAX_FIXED_SCALE or scale < MIN_FIXED_SCALE:
        mantissa = text[0] + ("." + text[1:] if len(text) > 1 else "")
        power = scale - 1
        return f"{head}{mantissa}E{'+' if power >= 0 else '-'}{abs(power):02d}"
    if scale <= 0:
        return f"{head}0.{'0' * -scale}{text}"
    if len(text) <= scale:
        return f"{head}{text}{'0' * (scale - len(text))}"
    return f"{head}{text[:scale]}.{text[scale:]}"


def shown(value: object) -> str:
    if isinstance(value, bool):
        return "True" if value else "False"
    if isinstance(value, float):
        return _double(value)
    return str(value)
