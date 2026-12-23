from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr


class ShapePrBag_partial_part_5:
    def fill(self, shapepr: ShapePr) -> None:
        count = shapepr.count
        for i in range(count):
            key = shapepr.get_key(i)
            value = shapepr.get_by_index(i)
            if not self.fill_cases_1(key, value) and not self.fill_cases_2(key, value) and not self.fill_cases_3(key, value):
                pass
