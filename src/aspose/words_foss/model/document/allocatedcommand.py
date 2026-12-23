from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.fixedcommandidentifier import FixedCommandIdentifier
    from aspose.foundation.base import arrayutil
else:
    FixedCommandIdentifier = _lazy_import(globals(), 'FixedCommandIdentifier', 'aspose.words_foss.model.document.fixedcommandidentifier', 'FixedCommandIdentifier')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


class AllocatedCommand:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, fciBasedOn: FixedCommandIdentifier, argValue: list[int], /) -> None: ...
    def __init__(self, fciBasedOn: FixedCommandIdentifier = ..., argValue: list[int] = ..., /) -> None:
        self.FciBasedOn: FixedCommandIdentifier = (
            FixedCommandIdentifier(0) if fciBasedOn is ... else fciBasedOn
        )
        self.ArgValue: list[int] = (
            arrayutil.EmptyByteArray if argValue is ... else argValue
        )