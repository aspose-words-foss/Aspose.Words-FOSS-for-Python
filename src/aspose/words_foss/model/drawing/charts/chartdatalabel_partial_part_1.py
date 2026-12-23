from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
else:
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartManualLayout = _lazy_import(globals(), 'DmlChartManualLayout', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout', 'DmlChartManualLayout')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class ChartDataLabel_partial_part_1:
    def clone(self) -> ChartDataLabel:
        lhs = copy.copy(self)
        if self._ChartDataLabel__label_pr is not None:
            lhs._ChartDataLabel__label_pr = self._ChartDataLabel__label_pr.clone()

        if self._ChartDataLabel__tx is not None:
            lhs._ChartDataLabel__tx = self._ChartDataLabel__tx.clone()

        return lhs

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    def get_actual_layout(self) -> DmlChartManualLayout:
        label_pr = self._ChartDataLabel__label_pr
        ext_manual = label_pr.get_extension_property(DmlChartDataLabelAttrs.Layout)
        direct_layout = label_pr.get_direct_property(DmlChartDataLabelAttrs.Layout)

        # WORDSNET-16640 The X and Y values from the direct layout have a higher priority than the values
        # from the extension layout, but the width and the height must be taken from the extension layout.
        if ext_manual is not None and direct_layout is not None:
            actual_layout = ext_manual.clone()
            actual_layout.top = direct_layout.top
            actual_layout.left = direct_layout.left
        else:
            actual_layout = label_pr.get_property(DmlChartDataLabelAttrs.Layout)

        return actual_layout

    @property
    def has_layout(self) -> bool:
        return self.layout is not None

    @property
    def is_format_defined(self) -> bool:
        return (
            self._ChartDataLabel__label_pr.is_property_specified(DmlChartDataLabelAttrs.SpPr)
            and not self.sp_pr.is_empty
        )

    @property
    def is_parent_run_pr_used(self) -> bool:
        label_pr = self._ChartDataLabel__label_pr
        return (
            not label_pr.is_property_specified(DmlChartDataLabelAttrs.SpPr)
            or self.sp_pr.is_empty
            or not label_pr.is_property_specified(DmlChartDataLabelAttrs.Tx)
            or self.tx.str_ref is not None
        )

    @property
    def is_size_changed(self) -> bool:
        return self.has_layout and (self.layout.is_width_set or self.layout.is_height_set)

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.SpPr)

    @property
    def item_tx(self) -> DmlChartTx:
        return self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.Tx)

    @property
    def layout(self) -> DmlChartManualLayout:
        if self._ChartDataLabel__layout is None:
            self._ChartDataLabel__layout = self.get_actual_layout()

        return self._ChartDataLabel__layout

    @layout.setter
    def layout(self, value: DmlChartManualLayout) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.Layout, value)

    @property
    def layout_safe(self) -> DmlChartManualLayout:
        if self.layout is None:
            self._ChartDataLabel__layout = DmlChartManualLayout()
            self._ChartDataLabel__label_pr.set_property(
                DmlChartDataLabelAttrs.Layout, self._ChartDataLabel__layout
            )

        return self._ChartDataLabel__layout

    @property
    def leader_lines(self) -> DmlChartSpPr:
        label_pr = self._ChartDataLabel__label_pr
        if label_pr.get_property(DmlChartDataLabelAttrs.LeaderLines) is None:
            label_pr.set_property(DmlChartDataLabelAttrs.LeaderLines, DmlChartSpPr())

        return label_pr.get_property(DmlChartDataLabelAttrs.LeaderLines)

    def materialize_sp_pr(self) -> None:
        # This un-links data label SpPr from parent SpPr. Do it only on changing properties, not on reading, for
        # the behavior to not depend on a fact whether a customer has read ChartFormat properties or hasn't.
        label_pr = self._ChartDataLabel__label_pr
        if label_pr.is_property_specified(DmlChartDataLabelAttrs.SpPr):
            return

        # Copy formatting of the parent collection.
        parent_sp_pr = label_pr.get_property(DmlChartDataLabelAttrs.SpPr)
        sp_pr = parent_sp_pr.clone() if parent_sp_pr is not None else self.sp_pr
        label_pr.set_property(DmlChartDataLabelAttrs.SpPr, sp_pr)

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        sp_pr = self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.SpPr)
        if sp_pr is not None:
            return sp_pr

        if self._ChartDataLabel__sp_pr is None:
            self._ChartDataLabel__sp_pr = DmlChartSpPr()

        return self._ChartDataLabel__sp_pr

    @property
    def tx(self) -> DmlChartTx:
        # WORDSNET-12553 Do not use label property to store generated tx used for rendering.
        # Instead store it in private field.
        if self._ChartDataLabel__tx is None:
            self._ChartDataLabel__tx = self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.Tx)

        return self._ChartDataLabel__tx

    @property
    def x_for_save(self) -> bool:
        x_for_save = self._ChartDataLabel__label_pr.get_extension_property(DmlChartDataLabelAttrs.XForSave)
        return isinstance(x_for_save, bool) and bool(x_for_save)