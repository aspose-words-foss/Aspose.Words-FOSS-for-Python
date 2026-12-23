from __future__ import annotations
import math
import operator
import struct

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import NumberFormatting
else:
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

_SINGLE = struct.Struct("<f")
_NAN = object()


def single(value) -> float:
    try:
        return _SINGLE.unpack(_SINGLE.pack(float(value)))[0]
    except OverflowError:
        return math.copysign(math.inf, float(value))


def int32(value) -> int:
    return ((operator.index(value) + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def hash_key(*values) -> int:
    return int32(hash(tuple(_NAN if v != v else v for v in values)))


def text_single(value: float) -> str:
    return NumberFormatting.single(value)


def text_int(value: int) -> str:
    return NumberFormatting.int32(value)
