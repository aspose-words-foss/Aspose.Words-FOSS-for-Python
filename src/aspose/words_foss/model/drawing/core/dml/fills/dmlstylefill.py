from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')


class DmlStyleFill(DmlFill):
    def clone(self) -> DmlFill:
        return DmlStyleFill()

    @property
    def dml_color_internal(self) -> DmlColor:
        from aspose.words_foss.model.drawing.shape import Shape

        shape = self.parent
        if isinstance(shape, Shape):
            shape_pr_source = shape.dml_node
            if shape_pr_source.style is not None:
                return shape_pr_source.style.fill_reference.color

        return None

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        solid_fill = DmlSolidFill(value)
        self.parent.set_fill(solid_fill)

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.StyleFill

    @property
    def on(self) -> bool:
        shape = self.parent
        if isinstance(shape, ShapeBase):
            style = shape.dml_node.style
            if style is None:
                return False
            style_matrix_index = style.fill_reference.style_matrix_index
            return (style_matrix_index != 0) and (style_matrix_index != 1000)

        from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat

        if isinstance(shape, ChartFormat):
            return True

        return False

    @on.setter
    def on(self, value: bool) -> None:
        if isinstance(self.parent, ShapeBase):
            if value:
                if not self.on:
                    self.parent.set_fill(DmlSolidFill(self.dml_color_internal))
            else:
                self.parent.set_fill(DmlNoFill())
        else:
            DmlFill.on.fset(self, value)

    @property
    def opacity(self) -> float:
        return super().opacity

    @opacity.setter
    def opacity(self, value: float) -> None:
        solid_fill = DmlSolidFill(self.dml_color_internal)
        self.parent.set_fill(solid_fill)
        solid_fill.opacity = value