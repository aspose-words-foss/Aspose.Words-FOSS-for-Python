# generated from process group patterntype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PatternType(IntEnum):

    NONE = -1
    None_ = NONE
    PERCENT10 = 1
    Percent10 = PERCENT10
    PERCENT20 = 2
    Percent20 = PERCENT20
    PERCENT25 = 3
    Percent25 = PERCENT25
    PERCENT30 = 4
    Percent30 = PERCENT30
    PERCENT40 = 5
    Percent40 = PERCENT40
    PERCENT50 = 6
    Percent50 = PERCENT50
    PERCENT5 = 7
    Percent5 = PERCENT5
    PERCENT60 = 8
    Percent60 = PERCENT60
    PERCENT70 = 9
    Percent70 = PERCENT70
    PERCENT75 = 10
    Percent75 = PERCENT75
    PERCENT80 = 11
    Percent80 = PERCENT80
    PERCENT90 = 12
    Percent90 = PERCENT90
    CROSS = 13
    Cross = CROSS
    DARK_DOWNWARD_DIAGONAL = 14
    DarkDownwardDiagonal = DARK_DOWNWARD_DIAGONAL
    DARK_HORIZONTAL = 15
    DarkHorizontal = DARK_HORIZONTAL
    DARK_UPWARD_DIAGONAL = 16
    DarkUpwardDiagonal = DARK_UPWARD_DIAGONAL
    DARK_VERTICAL = 17
    DarkVertical = DARK_VERTICAL
    DASHED_DOWNWARD_DIAGONAL = 18
    DashedDownwardDiagonal = DASHED_DOWNWARD_DIAGONAL
    DASHED_HORIZONTAL = 19
    DashedHorizontal = DASHED_HORIZONTAL
    DASHED_UPWARD_DIAGONAL = 20
    DashedUpwardDiagonal = DASHED_UPWARD_DIAGONAL
    DASHED_VERTICAL = 21
    DashedVertical = DASHED_VERTICAL
    DIAGONAL_BRICK = 22
    DiagonalBrick = DIAGONAL_BRICK
    DIAGONAL_CROSS = 23
    DiagonalCross = DIAGONAL_CROSS
    DIVOT = 24
    Divot = DIVOT
    DOTTED_DIAMOND = 25
    DottedDiamond = DOTTED_DIAMOND
    DOTTED_GRID = 26
    DottedGrid = DOTTED_GRID
    DOWNWARD_DIAGONAL = 27
    DownwardDiagonal = DOWNWARD_DIAGONAL
    HORIZONTAL = 28
    Horizontal = HORIZONTAL
    HORIZONTAL_BRICK = 29
    HorizontalBrick = HORIZONTAL_BRICK
    LARGE_CHECKER_BOARD = 30
    LargeCheckerBoard = LARGE_CHECKER_BOARD
    LARGE_CONFETTI = 31
    LargeConfetti = LARGE_CONFETTI
    LARGE_GRID = 32
    LargeGrid = LARGE_GRID
    LIGHT_DOWNWARD_DIAGONAL = 33
    LightDownwardDiagonal = LIGHT_DOWNWARD_DIAGONAL
    LIGHT_HORIZONTAL = 34
    LightHorizontal = LIGHT_HORIZONTAL
    LIGHT_UPWARD_DIAGONAL = 36
    LightUpwardDiagonal = LIGHT_UPWARD_DIAGONAL
    LIGHT_VERTICAL = 37
    LightVertical = LIGHT_VERTICAL
    NARROW_HORIZONTAL = 38
    NarrowHorizontal = NARROW_HORIZONTAL
    NARROW_VERTICAL = 39
    NarrowVertical = NARROW_VERTICAL
    OUTLINED_DIAMOND = 40
    OutlinedDiamond = OUTLINED_DIAMOND
    PLAID = 41
    Plaid = PLAID
    SHINGLE = 42
    Shingle = SHINGLE
    SMALL_CHECKER_BOARD = 43
    SmallCheckerBoard = SMALL_CHECKER_BOARD
    SMALL_CONFETTI = 44
    SmallConfetti = SMALL_CONFETTI
    SMALL_GRID = 45
    SmallGrid = SMALL_GRID
    SOLID_DIAMOND = 46
    SolidDiamond = SOLID_DIAMOND
    SPHERE = 47
    Sphere = SPHERE
    TRELLIS = 48
    Trellis = TRELLIS
    UPWARD_DIAGONAL = 49
    UpwardDiagonal = UPWARD_DIAGONAL
    VERTICAL = 50
    Vertical = VERTICAL
    WAVE = 51
    Wave = WAVE
    WEAVE = 52
    Weave = WEAVE
    WIDE_DOWNWARD_DIAGONAL = 53
    WideDownwardDiagonal = WIDE_DOWNWARD_DIAGONAL
    WIDE_UPWARD_DIAGONAL = 54
    WideUpwardDiagonal = WIDE_UPWARD_DIAGONAL
    ZIG_ZAG = 55
    ZigZag = ZIG_ZAG

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PatternType.name = _api.names({'CROSS': 'Cross', 'DARK_DOWNWARD_DIAGONAL': 'DarkDownwardDiagonal', 'DARK_HORIZONTAL': 'DarkHorizontal', 'DARK_UPWARD_DIAGONAL': 'DarkUpwardDiagonal', 'DARK_VERTICAL': 'DarkVertical', 'DASHED_DOWNWARD_DIAGONAL': 'DashedDownwardDiagonal', 'DASHED_HORIZONTAL': 'DashedHorizontal', 'DASHED_UPWARD_DIAGONAL': 'DashedUpwardDiagonal', 'DASHED_VERTICAL': 'DashedVertical', 'DIAGONAL_BRICK': 'DiagonalBrick', 'DIAGONAL_CROSS': 'DiagonalCross', 'DIVOT': 'Divot', 'DOTTED_DIAMOND': 'DottedDiamond', 'DOTTED_GRID': 'DottedGrid', 'DOWNWARD_DIAGONAL': 'DownwardDiagonal', 'HORIZONTAL': 'Horizontal', 'HORIZONTAL_BRICK': 'HorizontalBrick', 'LARGE_CHECKER_BOARD': 'LargeCheckerBoard', 'LARGE_CONFETTI': 'LargeConfetti', 'LARGE_GRID': 'LargeGrid', 'LIGHT_DOWNWARD_DIAGONAL': 'LightDownwardDiagonal', 'LIGHT_HORIZONTAL': 'LightHorizontal', 'LIGHT_UPWARD_DIAGONAL': 'LightUpwardDiagonal', 'LIGHT_VERTICAL': 'LightVertical', 'NARROW_HORIZONTAL': 'NarrowHorizontal', 'NARROW_VERTICAL': 'NarrowVertical', 'NONE': 'None_', 'OUTLINED_DIAMOND': 'OutlinedDiamond', 'PERCENT10': 'Percent10', 'PERCENT20': 'Percent20', 'PERCENT25': 'Percent25', 'PERCENT30': 'Percent30', 'PERCENT40': 'Percent40', 'PERCENT5': 'Percent5', 'PERCENT50': 'Percent50', 'PERCENT60': 'Percent60', 'PERCENT70': 'Percent70', 'PERCENT75': 'Percent75', 'PERCENT80': 'Percent80', 'PERCENT90': 'Percent90', 'PLAID': 'Plaid', 'SHINGLE': 'Shingle', 'SMALL_CHECKER_BOARD': 'SmallCheckerBoard', 'SMALL_CONFETTI': 'SmallConfetti', 'SMALL_GRID': 'SmallGrid', 'SOLID_DIAMOND': 'SolidDiamond', 'SPHERE': 'Sphere', 'TRELLIS': 'Trellis', 'UPWARD_DIAGONAL': 'UpwardDiagonal', 'VERTICAL': 'Vertical', 'WAVE': 'Wave', 'WEAVE': 'Weave', 'WIDE_DOWNWARD_DIAGONAL': 'WideDownwardDiagonal', 'WIDE_UPWARD_DIAGONAL': 'WideUpwardDiagonal', 'ZIG_ZAG': 'ZigZag'})
