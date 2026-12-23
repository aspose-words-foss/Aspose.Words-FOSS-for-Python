from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.charts.core.chartcollectiondmlrunpropertiessource import ChartCollectionDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ChartCollectionDmlRunPropertiesSource = _lazy_import(globals(), 'ChartCollectionDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartcollectiondmlrunpropertiessource', 'ChartCollectionDmlRunPropertiesSource')
    ChartNumberFormat = _lazy_import(globals(), 'ChartNumberFormat', 'aspose.words_foss.model.drawing.charts.chartnumberformat', 'ChartNumberFormat')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')


class ChartDataLabelCollection_partial_part_1:
    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def font(self) -> Font:
        if self._ChartDataLabelCollection__font is None:
            attr_source = ChartCollectionDmlRunPropertiesSource(self.tx_pr, self.chart.chart_space)
            self._ChartDataLabelCollection__font = Font.make_font(attr_source, self.chart.document)
        return self._ChartDataLabelCollection__font

    @property
    def is_format_defined(self) -> bool:
        label_pr = self._ChartDataLabelCollection__label_pr
        return label_pr.is_property_specified(DmlChartDataLabelAttrs.SpPr) and not self.sp_pr.is_empty

    @property
    def num_fmt(self) -> DmlChartNumFormat:
        label_pr = self._ChartDataLabelCollection__label_pr
        return label_pr.get_property(DmlChartDataLabelAttrs.NumFmt)

    @num_fmt.setter
    def num_fmt(self, value: DmlChartNumFormat) -> None:
        self.set_property(DmlChartDataLabelAttrs.NumFmt, value)

    @property
    def num_fmt_i_number_format_provider(self) -> DmlChartNumFormat:
        return self.num_fmt

    @num_fmt_i_number_format_provider.setter
    def num_fmt_i_number_format_provider(self, value: DmlChartNumFormat) -> None:
        self.num_fmt = value

    @property
    def number_format(self) -> ChartNumberFormat:
        if self._ChartDataLabelCollection__number_format is None:
            self._ChartDataLabelCollection__number_format = ChartNumberFormat(
                self, self._ChartDataLabelCollection__chart)
        return self._ChartDataLabelCollection__number_format

    @property
    def orientation(self) -> ShapeTextOrientation:
        return self.tx_pr.body_pr.text_orientation

    @orientation.setter
    def orientation(self, value: ShapeTextOrientation) -> None:
        self.tx_pr.ensure_body_pr_exists()
        self.tx_pr.body_pr.text_orientation = value

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def rotation(self) -> int:
        degrees = self.tx_pr.body_pr.rotation.value_in_degrees
        if math.isnan(degrees):
            return 0
        return round(min(max(degrees, -2147483648.0), 2147483647.0))

    @rotation.setter
    def rotation(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, -180, 180, "value")
        self.tx_pr.ensure_body_pr_exists()
        self.tx_pr.body_pr.rotation = DmlAngle.from_degrees(value)

    @property
    def separator(self) -> str:
        label_pr = self._ChartDataLabelCollection__label_pr
        return label_pr.get_separator(self.chart.is_pie_chart)

    @separator.setter
    def separator(self, value: str) -> None:
        self.set_property(DmlChartDataLabelAttrs.Separator, value)

    @property
    def show_leader_lines(self) -> bool:
        label_pr = self._ChartDataLabelCollection__label_pr
        return bool(label_pr.get_property(DmlChartDataLabelAttrs.ShowLeaderLines))

    @show_leader_lines.setter
    def show_leader_lines(self, value: bool) -> None:
        self.set_property(DmlChartDataLabelAttrs.ShowLeaderLines, value)

    @property
    def sp_pr(self) -> DmlChartSpPr:
        label_pr = self._ChartDataLabelCollection__label_pr
        if self._ChartDataLabelCollection__sp_pr is None:
            self._ChartDataLabelCollection__sp_pr = label_pr.get_property(DmlChartDataLabelAttrs.SpPr)
            if self._ChartDataLabelCollection__sp_pr is None:
                self._ChartDataLabelCollection__sp_pr = DmlChartSpPr()
                label_pr.set_property(DmlChartDataLabelAttrs.SpPr, self._ChartDataLabelCollection__sp_pr)
        return self._ChartDataLabelCollection__sp_pr

    @property
    def theme_provider(self) -> IThemeProvider:
        return self._ChartDataLabelCollection__chart.document.get_theme_internal()

    @property
    def tx_pr(self) -> DmlChartTxPr:
        label_pr = self._ChartDataLabelCollection__label_pr
        txpr = label_pr.get_property(DmlChartDataLabelAttrs.TxPr)
        if txpr is None:
            txpr = DmlChartTxPr()
            label_pr.set_property(DmlChartDataLabelAttrs.TxPr, txpr)
        return txpr