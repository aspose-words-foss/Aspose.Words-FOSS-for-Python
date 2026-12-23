from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.encoding._text import units_of
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')


def checked(replacement):
    if replacement is None:
        raise ArgumentNullException("replacement")
    units = units_of(replacement)
    i = 0
    while i < len(units):
        u = units[i]
        if 0xD800 <= u <= 0xDBFF:
            if i + 1 < len(units) and 0xDC00 <= units[i + 1] <= 0xDFFF:
                i += 2
                continue
            raise ArgumentException("String contains invalid Unicode code points.", "replacement")
        if 0xDC00 <= u <= 0xDFFF:
            raise ArgumentException("String contains invalid Unicode code points.", "replacement")
        i += 1
    return replacement, units
