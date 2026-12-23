# generated from process group warningsourcecore
from __future__ import annotations
from enum import IntEnum

class WarningSourceCore(IntEnum):

    Unknown = 0
    Shapes = 1
    DrawingML = 2
    Metafile = 3
    Xps = 4
    Pdf = 5
    Image = 6
    Svg = 7
    HtmlFixed = 8
    PostScript = 9
    Pict = 10
    Svm = 11
    Font = 12
    Pcl = 13

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
