# generated from process group diagramnodekind
from __future__ import annotations
from enum import IntEnum

class DiagramNodeKind(IntEnum):

    Node = 0
    Root = 1
    Assistant = 2
    CoWorker = 3
    Subordinate = 4
    Auxiliary = 5
    Default = 6
    Undocumented65535 = 65535

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
