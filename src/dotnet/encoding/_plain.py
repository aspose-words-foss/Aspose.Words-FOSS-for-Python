from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def recursive(units):
    return ArgumentException(f"Recursive fallback not allowed for character \\\\u{units[0]:04X}.", "chars")


def refuse(units, index, fit="?"):
    raise recursive(units)
