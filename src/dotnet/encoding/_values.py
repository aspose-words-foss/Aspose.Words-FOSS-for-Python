from __future__ import annotations
import datetime
import enum
import keyword

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import FormatException
    from dotnet.globalization import DateTimeFormatting
    from dotnet.globalization import NumberFormatting
else:
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

INT32_MIN, INT32_MAX = -(1 << 31), (1 << 31) - 1
INT64_MIN, INT64_MAX = -(1 << 63), (1 << 63) - 1
UINT32_MASK = (1 << 32) - 1
UINT64_MASK = (1 << 64) - 1
ENUM_FORMAT = 'Format string can be only "G", "g", "X", "x", "F", "f", "D" or "d".'
SEPARATOR = ", "


def number(value, format=None, provider=None):
    if INT32_MIN <= value <= INT32_MAX:
        return NumberFormatting.int32(value, format, provider)
    if INT64_MIN <= value <= INT64_MAX:
        return NumberFormatting.int64(value, format, provider)
    return str(value)


def _storage(value):
    return value & (UINT32_MASK if INT32_MIN <= value <= UINT32_MASK else UINT64_MASK)


def _dotnet_name(name):
    return name[:-1] if name.endswith("_") and keyword.iskeyword(name[:-1]) else name


def _constants(cls):
    named = {}
    for member in cls.__members__.values():
        named.setdefault(_storage(int(member.value)), _dotnet_name(member.name))
    pairs = sorted(named.items())
    return [v for v, _ in pairs], [n for _, n in pairs]


def _name(cls, value):
    values, names = _constants(cls)
    stored = _storage(value)
    for v, n in zip(values, names):
        if v == stored:
            return n
    return None


def _flag_names(cls, value):
    values, names = _constants(cls)
    rest = _storage(value)
    if rest == 0:
        return names[0] if values and values[0] == 0 else "0"
    index = len(values) - 1
    while index >= 0:
        if values[index] <= rest:
            if values[index] == rest:
                return names[index]
            break
        index -= 1
    found = []
    while 0 <= index < len(values):
        current = values[index]
        if index == 0 and current == 0:
            break
        if rest & current == current:
            rest &= ~current
            found.append(index)
            if rest == 0:
                break
        index -= 1
    if rest != 0:
        return None
    return SEPARATOR.join(names[i] for i in reversed(found))


def enum_text(value, format=None):
    cls = type(value)
    raw = int(value)
    if not format:
        kind = "g"
    elif len(format) == 1:
        kind = chr(ord(format) | 0x20)
    else:
        raise FormatException(ENUM_FORMAT)
    if kind == "g":
        result = _flag_names(cls, raw) if isinstance(value, enum.Flag) else _name(cls, raw)
        return number(raw) if result is None else result
    if kind == "d":
        return number(raw)
    if kind == "x":
        return f"{raw & UINT32_MASK:08X}" if INT32_MIN <= raw <= UINT32_MASK else f"{raw & UINT64_MASK:016X}"
    if kind == "f":
        result = _flag_names(cls, raw)
        return number(raw) if result is None else result
    raise FormatException(ENUM_FORMAT)


def formatted(value, format=None, provider=None):
    if value is None:
        return ""
    if isinstance(value, enum.Enum):
        return enum_text(value, format)
    if isinstance(value, str):
        return value
    if isinstance(value, bool):
        return "True" if value else "False"
    if isinstance(value, int):
        return number(value, format, provider)
    if isinstance(value, float):
        return NumberFormatting.double(value, format, provider)
    if isinstance(value, datetime.datetime):
        return DateTimeFormatting.format(value, format, provider)
    to_string = getattr(value, "to_string", None)
    if callable(to_string):
        result = to_string()
        return "" if result is None else result
    return str(value)


def text(value):
    return formatted(value)
