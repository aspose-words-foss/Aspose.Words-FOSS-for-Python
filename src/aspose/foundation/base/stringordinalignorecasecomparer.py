from __future__ import annotations

from dotnet.collections import IComparer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class StringOrdinalIgnoreCaseComparer(IComparer):
    Default: StringOrdinalIgnoreCaseComparer

    def __init__(self) -> None:
        super().__init__()

    def compare(self, x: str, y: str) -> int:
        return stringutil.compare_ordinal_ignore_case(x, y)


StringOrdinalIgnoreCaseComparer.Default = StringOrdinalIgnoreCaseComparer()