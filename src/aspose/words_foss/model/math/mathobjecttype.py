# generated from process group mathobjecttype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MathObjectType(IntEnum):

    O_MATH = 0
    OMath = O_MATH
    O_MATH_PARA = 1
    OMathPara = O_MATH_PARA
    ACCENT = 2
    Accent = ACCENT
    BAR = 3
    Bar = BAR
    BORDER_BOX = 4
    BorderBox = BORDER_BOX
    BOX = 5
    Box = BOX
    DELIMITER = 6
    Delimiter = DELIMITER
    DEGREE = 7
    Degree = DEGREE
    ARGUMENT = 8
    Argument = ARGUMENT
    ARRAY = 9
    Array = ARRAY
    FRACTION = 10
    Fraction = FRACTION
    DENOMINATOR = 11
    Denominator = DENOMINATOR
    NUMERATOR = 12
    Numerator = NUMERATOR
    FUNCTION = 13
    Function = FUNCTION
    FUNCTION_NAME = 14
    FunctionName = FUNCTION_NAME
    GROUP_CHARACTER = 15
    GroupCharacter = GROUP_CHARACTER
    LIMIT = 16
    Limit = LIMIT
    LOWER_LIMIT = 17
    LowerLimit = LOWER_LIMIT
    UPPER_LIMIT = 18
    UpperLimit = UPPER_LIMIT
    MATRIX = 19
    Matrix = MATRIX
    MATRIX_ROW = 20
    MatrixRow = MATRIX_ROW
    N_ARY = 21
    NAry = N_ARY
    PHANTOM = 22
    Phantom = PHANTOM
    RADICAL = 23
    Radical = RADICAL
    SUBSCRIPT_PART = 24
    SubscriptPart = SUBSCRIPT_PART
    SUPERSCRIPT_PART = 25
    SuperscriptPart = SUPERSCRIPT_PART
    PRE_SUB_SUPERSCRIPT = 26
    PreSubSuperscript = PRE_SUB_SUPERSCRIPT
    SUBSCRIPT = 27
    Subscript = SUBSCRIPT
    SUB_SUPERSCRIPT = 28
    SubSuperscript = SUB_SUPERSCRIPT
    SUPERSCRIPT = 29
    Superscript = SUPERSCRIPT
    NONE = 30
    None_ = NONE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MathObjectType.name = _api.names({'ACCENT': 'Accent', 'ARGUMENT': 'Argument', 'ARRAY': 'Array', 'BAR': 'Bar', 'BORDER_BOX': 'BorderBox', 'BOX': 'Box', 'DEGREE': 'Degree', 'DELIMITER': 'Delimiter', 'DENOMINATOR': 'Denominator', 'FRACTION': 'Fraction', 'FUNCTION': 'Function', 'FUNCTION_NAME': 'FunctionName', 'GROUP_CHARACTER': 'GroupCharacter', 'LIMIT': 'Limit', 'LOWER_LIMIT': 'LowerLimit', 'MATRIX': 'Matrix', 'MATRIX_ROW': 'MatrixRow', 'N_ARY': 'NAry', 'NONE': 'None_', 'NUMERATOR': 'Numerator', 'O_MATH': 'OMath', 'O_MATH_PARA': 'OMathPara', 'PHANTOM': 'Phantom', 'PRE_SUB_SUPERSCRIPT': 'PreSubSuperscript', 'RADICAL': 'Radical', 'SUB_SUPERSCRIPT': 'SubSuperscript', 'SUBSCRIPT': 'Subscript', 'SUBSCRIPT_PART': 'SubscriptPart', 'SUPERSCRIPT': 'Superscript', 'SUPERSCRIPT_PART': 'SuperscriptPart', 'UPPER_LIMIT': 'UpperLimit'})
