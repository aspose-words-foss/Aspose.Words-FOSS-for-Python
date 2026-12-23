# generated from process group fixedcommandidentifier
from __future__ import annotations
from enum import IntEnum

class FixedCommandIdentifier(IntEnum):

    None_ = 0
    ApplyStyleName = 101
    ApplyFontName = 356
    ApplyAutoTextName = 529
    Columns = 530
    Condensed = 531
    Expanded = 532
    FontSize = 533
    Lowered = 534
    Raised = 535
    FileOpenFile = 536
    Shading = 546
    Borders = 547
    Color = 548
    Symbol = 555

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
