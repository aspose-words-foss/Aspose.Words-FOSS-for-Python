# generated from process group presettexturecore
from __future__ import annotations
from enum import IntEnum

class PresetTextureCore(IntEnum):

    BlueTissuePaper = 16
    Bouquet = 19
    BrownMarble = 10
    Canvas = 1
    Cork = 20
    Denim = 2
    FishFossil = 6
    Granite = 11
    GreenMarble = 8
    MediumWood = 23
    Newsprint = 12
    Oak = 22
    PaperBag = 5
    Papyrus = 0
    Parchment = 14
    PinkTissuePaper = 17
    PurpleMesh = 18
    RecycledPaper = 13
    Sand = 7
    Stationery = 15
    Walnut = 21
    WaterDroplets = 4
    WhiteMarble = 9
    WovenMat = 3
    Percent5 = 196
    Percent10 = 204
    Percent20 = 212
    Percent25 = 220
    Percent30 = 228
    Percent40 = 236
    Percent50 = 197
    Percent60 = 205
    Percent70 = 213
    Percent75 = 221
    Percent80 = 229
    Percent90 = 237
    LightDownwardDiagonal = 198
    LightUpwardDiagonal = 206
    DarkDownwardDiagonal = 214
    DarkUpwardDiagonal = 222
    WideDownwardDiagonal = 230
    WideUpwardDiagonal = 238
    LightVertical = 199
    LightHorizontal = 207
    NarrowVertical = 215
    NarrowHorizontal = 223
    DarkVertical = 231
    DarkHorizontal = 239
    DashedDownwardDiagonal = 200
    DashedUpwardDiagonal = 208
    DashedHorizontal = 216
    DashedVertical = 224
    SmallConfetti = 232
    LargeConfetti = 240
    ZigZag = 201
    Wave = 209
    DiagonalBrick = 217
    HorizontalBrick = 225
    Weave = 233
    Plaid = 241
    Divot = 202
    DottedGrid = 210
    DottedDiamond = 218
    Shingle = 226
    Trellis = 234
    Sphere = 242
    SmallGrid = 203
    LargeGrid = 211
    SmallCheckerBoard = 219
    LargeCheckerBoard = 227
    OutlinedDiamond = 235
    SolidDiamond = 243
    Custom = 255

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
