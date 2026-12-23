# generated from process group cssdisplaytype
from __future__ import annotations
from enum import IntEnum

class CssDisplayType(IntEnum):

    Inline = 0
    Block = 1
    InlineBlock = 2
    ListItem = 3
    RunIn = 4
    Table = 5
    InlineTable = 6
    TableCaption = 7
    TableHeaderGroup = 8
    TableColumnGroup = 9
    TableColumn = 10
    TableRowGroup = 11
    TableRow = 12
    TableCell = 13
    TableFooterGroup = 14
    None_ = 15

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
