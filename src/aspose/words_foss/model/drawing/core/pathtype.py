# generated from process group pathtype
from __future__ import annotations
from enum import IntEnum

class PathType(IntEnum):

    Unknown = -1
    LineTo = 0
    CurveTo = 1
    MoveTo = 2
    Close = 3
    End = 4
    EscapeBase = 160
    EscapeExtension = 160
    AngleEllipseTo = 161
    AngleEllipse = 162
    ArcTo = 163
    Arc = 164
    ClockwiseArcTo = 165
    ClockwiseArc = 166
    EllipticalQuadrantX = 167
    EllipticalQuadrantY = 168
    QuadraticBezier = 169
    NoFill = 170
    NoLine = 171
    EscapeAutoLine = 172
    EscapeAutoCurve = 173
    EscapeCornerLine = 174
    EscapeCornerCurve = 175
    EscapeSmoothLine = 176
    EscapeSmoothCurve = 177
    EscapeSymmetricLine = 178
    EscapeSymmetricCurve = 179
    EscapeFreeForm = 180
    FillColor = 181
    LineColor = 182

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
