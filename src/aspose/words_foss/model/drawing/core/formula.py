from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.operation import Operation
else:
    Operation = _lazy_import(globals(), 'Operation', 'aspose.words_foss.model.drawing.core.operation', 'Operation')


class Formula:
    def __init__(self) -> None:
        self.Operation: Operation = Operation(0)
        self.Flags: int = 0
        self.Param1: int = 0
        self.Param2: int = 0
        self.Param3: int = 0

    @property
    def is_param_1_calculated(self) -> bool:
        return (self.Flags & 0x20) != 0

    @property
    def is_param_2_calculated(self) -> bool:
        return (self.Flags & 0x40) != 0

    @property
    def is_param_3_calculated(self) -> bool:
        return (self.Flags & 0x80) != 0