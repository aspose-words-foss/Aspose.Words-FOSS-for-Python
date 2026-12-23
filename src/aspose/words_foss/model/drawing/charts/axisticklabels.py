from __future__ import annotations

import math

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource import ChartItemDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxispr import DmlChartAxisPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.formatting import fontattr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    ChartItemDmlRunPropertiesSource = _lazy_import(globals(), 'ChartItemDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource', 'ChartItemDmlRunPropertiesSource')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')


def _round_to_int32(value: float) -> int:
    if math.isnan(value):
        return 0
    if math.isinf(value):
        return 2147483647 if value > 0 else -2147483648
    rounded = round(value)
    return max(-2147483648, min(2147483647, rounded))


class AxisTickLabels(IChartItemTextProperties):

    def __init__(self, parentAxis: ChartAxis) -> None:
        self.__axis: ChartAxis = parentAxis
        self.__font: Font = None
        self.__font_run_properties_source: ChartItemDmlRunPropertiesSource = None

    @property
    def alignment(self) -> ParagraphAlignment:
        return self.tx_pr.first_paragraph.properties.alignment

    @alignment.setter
    def alignment(self, value: ParagraphAlignment) -> None:
        self.tx_pr.first_paragraph.properties.alignment = value

    @property
    def body_pr(self) -> DmlTextBodyProperties:
        return self.tx_pr.body_pr

    @property
    def body_pr_for_update(self) -> DmlTextBodyProperties:
        self.tx_pr.ensure_body_pr_exists()
        return self.tx_pr.body_pr

    @property
    def chart_axis_pr(self) -> DmlChartAxisPr:
        return self.__axis.chart_axis_pr

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return None

    def fetch_special_default_run_property_value(self, key: int) -> object:
        if key == fontattr.Size:
            return convertutilcore.point_to_half_point(
                self.__axis.get_default_font_size_internal())
        return None

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self.font_run_properties_source, self.__axis.document)
        return self.__font

    @property
    def font_run_properties_source(self) -> ChartItemDmlRunPropertiesSource:
        if self.__font_run_properties_source is None:
            self.__font_run_properties_source = ChartItemDmlRunPropertiesSource(
                self, self.__axis.chart.chart_space)
        return self.__font_run_properties_source

    def generate_item_text(self) -> str:
        return None  # Not used for tick labels.

    def get_relative_property_value(self, key: int, value: object) -> object:
        return value

    @property
    def is_auto_spacing(self) -> bool:
        return bool(self.chart_axis_pr.get_property(DmlChartAxisAttrs.TickLabelSpacingIsAuto))

    @is_auto_spacing.setter
    def is_auto_spacing(self, value: bool) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLabelSpacingIsAuto, value)

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return self.sp_pr

    @property
    def item_tx(self) -> DmlChartTx:
        return None

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self.tx_pr

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self.tx_pr = value

    @property
    def offset(self) -> int:
        return int(self.chart_axis_pr.get_property(DmlChartAxisAttrs.TickLabelOffset))

    @offset.setter
    def offset(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, 0, 1000, "value")
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLabelOffset, value)

    @property
    def orientation(self) -> ShapeTextOrientation:
        return self.body_pr.text_orientation

    @orientation.setter
    def orientation(self, value: ShapeTextOrientation) -> None:
        self.body_pr_for_update.text_orientation = value

    @property
    def position(self) -> AxisTickLabelPosition:
        return AxisTickLabelPosition(
            self.chart_axis_pr.get_property(DmlChartAxisAttrs.TickLblPos))

    @position.setter
    def position(self, value: AxisTickLabelPosition) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLblPos, value)

    @property
    def rotation(self) -> int:
        return _round_to_int32(self.body_pr.rotation.value_in_degrees)

    @rotation.setter
    def rotation(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, -180, 180, "value")
        self.body_pr_for_update.rotation = DmlAngle.from_degrees(value)

    @property
    def sp_pr(self) -> DmlChartSpPr:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.SpPr)

    @property
    def spacing(self) -> int:
        return int(self.chart_axis_pr.get_property(DmlChartAxisAttrs.TickLabelSpacing))

    @spacing.setter
    def spacing(self, value: int) -> None:
        argumentutil.check_positive(value, "value")
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLabelSpacing, value)
        self.is_auto_spacing = False

    @property
    def tx_pr(self) -> DmlChartTxPr:
        return self.chart_axis_pr.get_property(DmlChartAxisAttrs.TxPr)

    @tx_pr.setter
    def tx_pr(self, value: DmlChartTxPr) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.TxPr, value)


from inspect import getattr_static as _static

AxisTickLabels.__init__ = _api.keywords(_static(AxisTickLabels, '__init__'), False, [['parentAxis']])
