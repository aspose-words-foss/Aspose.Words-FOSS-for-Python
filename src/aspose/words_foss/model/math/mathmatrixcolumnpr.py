from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment


class MathMatrixColumnPr:
    def __init__(self) -> None:
        self.__x_align: HorizontalAlignment = HorizontalAlignment.Center

    def clone(self) -> MathMatrixColumnPr:
        return copy.copy(self)

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return self.__x_align

    @horizontal_alignment.setter
    def horizontal_alignment(self, value: HorizontalAlignment) -> None:
        if value in (
            HorizontalAlignment.Left,
            HorizontalAlignment.Right,
            HorizontalAlignment.Center,
        ):
            self.__x_align = value
        else:
            self.__x_align = HorizontalAlignment.Center