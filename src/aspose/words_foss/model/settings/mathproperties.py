from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.math.mathbreakonbinary import MathBreakOnBinary
    from aspose.words_foss.model.math.mathbreakonbinarysubtraction import MathBreakOnBinarySubtraction
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    MathBreakOnBinary = _lazy_import(globals(), 'MathBreakOnBinary', 'aspose.words_foss.model.math.mathbreakonbinary', 'MathBreakOnBinary')
    MathBreakOnBinarySubtraction = _lazy_import(globals(), 'MathBreakOnBinarySubtraction', 'aspose.words_foss.model.math.mathbreakonbinarysubtraction', 'MathBreakOnBinarySubtraction')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')


class MathProperties:
    DefaultWrapIndent: int = 1440

    def __init__(self) -> None:
        self.__brk_bin: MathBreakOnBinary = MathBreakOnBinary.Default
        self.__brk_bin_sub: MathBreakOnBinarySubtraction = MathBreakOnBinarySubtraction.Default
        self.__def_jc: OfficeMathJustification = OfficeMathJustification.Default
        self.__disp_def: bool = True
        self.__int_lim: MathLimitLocation = MathLimitLocation.SubscriptSuperscript
        self.__inter_sp: int = 0
        self.__intra_sp: int = 0
        self.__l_margin: int = 0
        self.__r_margin: int = 0
        self.__math_font: str = ""
        self.__nary_lim: MathLimitLocation = MathLimitLocation.UnderOver
        self.__post_sp: int = 0
        self.__pre_sp: int = 0
        self.__small_frac: bool = False
        self.__wrap_indent: int = MathProperties.DefaultWrapIndent
        self.__wrap_right: bool = False

    @property
    def break_on_binary(self) -> MathBreakOnBinary:
        return self.__brk_bin

    @break_on_binary.setter
    def break_on_binary(self, value: MathBreakOnBinary) -> None:
        self.__brk_bin = value

    @property
    def break_on_binary_subtraction(self) -> MathBreakOnBinarySubtraction:
        return self.__brk_bin_sub

    @break_on_binary_subtraction.setter
    def break_on_binary_subtraction(self, value: MathBreakOnBinarySubtraction) -> None:
        self.__brk_bin_sub = value

    def clone(self) -> MathProperties:
        return copy.copy(self)

    @property
    def default_font(self) -> str:
        return self.__math_font

    @default_font.setter
    def default_font(self, value: str) -> None:
        if stringutil.has_chars(value):
            self.__math_font = value

    @property
    def default_justification(self) -> OfficeMathJustification:
        return self.__def_jc

    @default_justification.setter
    def default_justification(self, value: OfficeMathJustification) -> None:
        self.__def_jc = value

    @property
    def integral_limit_location(self) -> MathLimitLocation:
        return self.__int_lim

    @integral_limit_location.setter
    def integral_limit_location(self, value: MathLimitLocation) -> None:
        if value == MathLimitLocation.Undefined:
            raise ArgumentException("This enum value is not allowed.")
        self.__int_lim = value

    @property
    def inter_equation_spacing(self) -> int:
        return self.__inter_sp

    @inter_equation_spacing.setter
    def inter_equation_spacing(self, value: int) -> None:
        self.__inter_sp = value

    @property
    def intra_equation_spacing(self) -> int:
        return self.__intra_sp

    @intra_equation_spacing.setter
    def intra_equation_spacing(self, value: int) -> None:
        self.__intra_sp = value

    @property
    def is_non_default(self) -> bool:
        return (self.__brk_bin != MathBreakOnBinary.Default
                or self.__brk_bin_sub != MathBreakOnBinarySubtraction.Default
                or self.__def_jc != OfficeMathJustification.Default
                or not self.__disp_def
                or self.__int_lim != MathLimitLocation.SubscriptSuperscript
                or self.__inter_sp != 0
                or self.__intra_sp != 0
                or self.__l_margin != 0
                or self.__r_margin != 0
                or self.__math_font != ""
                or self.__nary_lim != MathLimitLocation.UnderOver
                or self.__post_sp != 0
                or self.__pre_sp != 0
                or self.__small_frac
                or self.__wrap_indent != MathProperties.DefaultWrapIndent
                or self.__wrap_right)

    @property
    def is_small_fraction(self) -> bool:
        return self.__small_frac

    @is_small_fraction.setter
    def is_small_fraction(self, value: bool) -> None:
        self.__small_frac = value

    @property
    def left_margin(self) -> int:
        return self.__l_margin

    @left_margin.setter
    def left_margin(self, value: int) -> None:
        self.__l_margin = value

    @property
    def nary_limit_location(self) -> MathLimitLocation:
        return self.__nary_lim

    @nary_limit_location.setter
    def nary_limit_location(self, value: MathLimitLocation) -> None:
        if value == MathLimitLocation.Undefined:
            raise ArgumentException("This enum value is not allowed.")
        self.__nary_lim = value

    @property
    def post_paragraph_spacing(self) -> int:
        return self.__post_sp

    @post_paragraph_spacing.setter
    def post_paragraph_spacing(self, value: int) -> None:
        self.__post_sp = value

    @property
    def pre_paragraph_spacing(self) -> int:
        return self.__pre_sp

    @pre_paragraph_spacing.setter
    def pre_paragraph_spacing(self, value: int) -> None:
        self.__pre_sp = value

    @property
    def right_margin(self) -> int:
        return self.__r_margin

    @right_margin.setter
    def right_margin(self, value: int) -> None:
        self.__r_margin = value

    @property
    def use_display_math_defaults(self) -> bool:
        return self.__disp_def

    @use_display_math_defaults.setter
    def use_display_math_defaults(self, value: bool) -> None:
        self.__disp_def = value

    @property
    def wrap_indent(self) -> int:
        return self.__wrap_indent

    @wrap_indent.setter
    def wrap_indent(self, value: int) -> None:
        self.__wrap_indent = value

    @property
    def wrap_right(self) -> bool:
        return self.__wrap_right

    @wrap_right.setter
    def wrap_right(self, value: bool) -> None:
        self.__wrap_right = value