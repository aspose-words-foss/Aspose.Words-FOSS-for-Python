from __future__ import annotations
from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')


class ScrollableControlBase(Forms2OleControl):
    def __init__(self, name: str, pr: Forms2Pr | None = None) -> None:
        super().__init__(name, pr)

    @property
    def max(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.Max))

    @max.setter
    def max(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.Max, value)
        # Adjust position accordingly to fit in range of (Min, Max).
        cur_position = self.position
        min_value = self.min
        if not mathutil.is_in_range(cur_position, min_value, value):
            self.position = (
                int(mathutil.fit_to_range(cur_position, min_value, value))
                if min_value < value
                else int(mathutil.fit_to_range(cur_position, value, min_value))
            )

    @property
    def min(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.Min))

    @min.setter
    def min(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.Min, value)
        # Adjust position accordingly to fit in range of (Min, Max).
        cur_position = self.position
        max_value = self.max
        if not mathutil.is_in_range(cur_position, value, max_value):
            self.position = (
                int(mathutil.fit_to_range(cur_position, value, max_value))
                if value < max_value
                else int(mathutil.fit_to_range(cur_position, max_value, value))
            )

    @property
    def position(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.Position))

    @position.setter
    def position(self, value: int) -> None:
        if not mathutil.is_in_range(value, self.min, self.max):
            raise ArgumentOutOfRangeException(
                "value",
                "Could not set the Position property. Invalid property value.",
            )

        self.Pr.set_attr(forms2attr.Position, value)