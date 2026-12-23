from __future__ import annotations
from aspose.words_foss.model.formatting.mathattr import HideBottom, HideLeft, HideRight, HideTop, StrikeBLTR, StrikeH, StrikeTLBR, StrikeV
from aspose.words_foss.model.math.mathobject import MathObject
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
else:
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')


class MathObjectBorderBox(MathObject):
    @property
    def hide_bottom_edge(self) -> bool:
        return bool(self.fetch_attr(HideBottom))

    @hide_bottom_edge.setter
    def hide_bottom_edge(self, value: bool) -> None:
        self.set_attr(HideBottom, value, value)

    @property
    def hide_left_edge(self) -> bool:
        return bool(self.fetch_attr(HideLeft))

    @hide_left_edge.setter
    def hide_left_edge(self, value: bool) -> None:
        self.set_attr(HideLeft, value, value)

    @property
    def hide_right_edge(self) -> bool:
        return bool(self.fetch_attr(HideRight))

    @hide_right_edge.setter
    def hide_right_edge(self, value: bool) -> None:
        self.set_attr(HideRight, value, value)

    @property
    def hide_top_edge(self) -> bool:
        return bool(self.fetch_attr(HideTop))

    @hide_top_edge.setter
    def hide_top_edge(self, value: bool) -> None:
        self.set_attr(HideTop, value, value)

    @property
    def math_object_type(self) -> MathObjectType:
        return MathObjectType.BorderBox

    @property
    def strike_bltr(self) -> bool:
        return bool(self.fetch_attr(StrikeBLTR))

    @strike_bltr.setter
    def strike_bltr(self, value: bool) -> None:
        self.set_attr(StrikeBLTR, value, value)

    @property
    def strike_h(self) -> bool:
        return bool(self.fetch_attr(StrikeH))

    @strike_h.setter
    def strike_h(self, value: bool) -> None:
        self.set_attr(StrikeH, value, value)

    @property
    def strike_tlbr(self) -> bool:
        return bool(self.fetch_attr(StrikeTLBR))

    @strike_tlbr.setter
    def strike_tlbr(self, value: bool) -> None:
        self.set_attr(StrikeTLBR, value, value)

    @property
    def strike_v(self) -> bool:
        return bool(self.fetch_attr(StrikeV))

    @strike_v.setter
    def strike_v(self, value: bool) -> None:
        self.set_attr(StrikeV, value, value)