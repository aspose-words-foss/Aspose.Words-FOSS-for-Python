from __future__ import annotations
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class ColorBlend:
    def __init__(self, positions: list[float], colors: list[Color]) -> None:
        if positions is None:
            raise ArgumentNullException("Fractions array cannot be null")

        if colors is None:
            raise ArgumentNullException("Colors array cannot be null")

        if len(positions) != len(colors):
            raise ArgumentException("Colors and positions must have equal size")

        if len(colors) < 2:
            raise ArgumentException("User must specify at least 2 colors")

        # check that values are in the proper range and progress
        # in increasing order from 0 to 1
        for current_fraction in positions:
            if current_fraction < 0.0 or current_fraction > 1.0:
                raise ArgumentException(
                    "Fraction values must be in the range 0 to 1: " + str(current_fraction)
                )

        # We have to deal with the cases where the first gradient stop is not
        # equal to 0 and/or the last gradient stop is not equal to 1.
        # In both cases, create a new point and replicate the previous
        # extreme point's color.
        fix_first = False
        fix_last = False
        length = len(positions)
        off = 0

        if positions[0] != 0.0:
            # first stop is not equal to zero, fix this condition
            fix_first = True
            length += 1
            off += 1
        if positions[len(positions) - 1] != 1.0:
            # last stop is not equal to one, fix this condition
            fix_last = True
            length += 1

        self.__positions: list[float] = [0.0] * length
        self.__positions[off:off + len(positions)] = positions
        self.__colors: list[Color] = [Color.empty] * length
        self.__colors[off:off + len(colors)] = colors

        if fix_first:
            self.__positions[0] = 0.0
            self.__colors[0] = colors[0]
        if fix_last:
            self.__positions[length - 1] = 1.0
            self.__colors[length - 1] = colors[len(colors) - 1]

    @property
    def android_colors(self) -> list[int]:
        result: list[int] = [0] * len(self.colors)
        for i in range(len(result)):
            result[i] = self.colors[i].to_argb()
        return result

    @property
    def colors(self) -> list[Color]:
        return self.__colors

    @property
    def positions(self) -> list[float]:
        return self.__positions