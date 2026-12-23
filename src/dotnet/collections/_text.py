from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import NumberFormatting
else:
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')

_INT32 = range(-0x80000000, 0x80000000)


def text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, bool):
        return "True" if value else "False"
    if isinstance(value, int):
        return NumberFormatting.int32(value) if value in _INT32 else NumberFormatting.int64(value)
    if isinstance(value, float):
        return NumberFormatting.double(value)
    to_string = getattr(value, "to_string", None)
    return to_string() if callable(to_string) else str(value)
