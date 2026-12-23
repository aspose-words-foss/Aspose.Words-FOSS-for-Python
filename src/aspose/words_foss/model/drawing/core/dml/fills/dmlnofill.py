from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
else:
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')


class DmlNoFill(DmlFill):

    def clone(self) -> DmlFill:
        return DmlNoFill()

    @property
    def dml_color_internal(self) -> DmlColor:
        return None

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        # IN. Word VBA allows to set up color for NoFill and changes the type of the fill to Solid implicitly.
        solid_fill = DmlSolidFill(value)
        self.parent.set_fill(solid_fill)

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.NoFill

    @property
    def on(self) -> bool:
        return False

    @on.setter
    def on(self, value: bool) -> None:
        if value:
            self.parent.set_fill(DmlSolidFill())

    @property
    def opacity(self) -> float:
        return 0.0

    @opacity.setter
    def opacity(self, value: float) -> None:
        # Do nothing
        pass