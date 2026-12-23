from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.chartdatalabellocationmode import ChartDataLabelLocationMode
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource import ChartItemDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartItemDmlRunPropertiesSource = _lazy_import(globals(), 'ChartItemDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource', 'ChartItemDmlRunPropertiesSource')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartDataLabelPr = _lazy_import(globals(), 'DmlChartDataLabelPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr', 'DmlChartDataLabelPr')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')


class ChartDataLabel_partial_part_3:

    @property
    def body_pr(self) -> DmlTextBodyProperties:
        if self.tx is not None and self.tx.rich_text is not None:
            return self.tx.rich_text.properties
        return self.tx_pr.body_pr

    @property
    def body_pr_for_update(self) -> DmlTextBodyProperties:
        # Tx cannot be inherited from collection: return as is.
        if self.tx is not None and self.tx.rich_text is not None:
            return self.tx.rich_text.properties
        # Materialize TxPr if it is taken from the parent collection.
        if self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.TxPr) is None:
            self._ChartDataLabel__tx_pr = self.tx_pr.clone()
            self._ChartDataLabel__tx_pr.ensure_body_pr_exists()
            self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.TxPr, self._ChartDataLabel__tx_pr)
        return self.tx_pr.body_pr

    @property
    def d_lbl_pos(self) -> ChartDataLabelPosition:
        return ChartDataLabelPosition(self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.DLblPos))

    def fetch_special_default_run_property_value(self, key: int) -> object:
        return None  # No special default values.

    @property
    def font(self) -> Font:
        if self._ChartDataLabel__font is None:
            run_attr_source = ChartItemDmlRunPropertiesSource(self, self.chart.chart_space)
            self._ChartDataLabel__font = Font.make_font(run_attr_source, self.chart.document)
        return self._ChartDataLabel__font

    def get_relative_property_value(self, key: int, value: object) -> object:
        return value

    @property
    def has_non_default_formatting(self) -> bool:
        return self._ChartDataLabel__label_pr.has_non_default_formatting

    @property
    def is_chart_ex(self) -> bool:
        return self._ChartDataLabel__series.chart.chart_space.is_chart_ex

    @property
    def is_hidden(self) -> bool:
        if self.has_non_default_formatting:
            # If properties specified use direct 'Delete' properly since it is not inheritable.
            val = self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.Delete)
            return (val is not None) and bool(val)
        else:
            return bool(self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.Delete))

    @is_hidden.setter
    def is_hidden(self, value: bool) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.Delete, value)

    @property
    def is_inherited(self) -> bool:
        return self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.NumFmt) is None

    @property
    def is_position_changed(self) -> bool:
        return self.has_layout and (self.layout.is_x_set or self.layout.is_y_set)

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self._ChartDataLabel__label_pr.get_direct_property(DmlChartDataLabelAttrs.TxPr)

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self._ChartDataLabel__tx_pr = value
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.TxPr, value)

    @property
    def left(self) -> float:
        if self.layout_safe.is_x_set:
            return self.layout_safe.left * self.shape_width
        return 0.0

    @left.setter
    def left(self, value: float) -> None:
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)
        if math.isnan(value):
            raise ArgumentOutOfRangeException("value")
        default_width = 100.0
        shape_width = self.shape_width if not mathutil.is_zero(self.shape_width) else default_width
        self.layout_safe.left = value / shape_width

    @property
    def left_mode(self) -> ChartDataLabelLocationMode:
        from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
        return ChartDataLabel.layout_mode_to_location_mode(self.layout_safe.left_mode)

    @left_mode.setter
    def left_mode(self, value: ChartDataLabelLocationMode) -> None:
        from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)
        self.layout_safe.left_mode = ChartDataLabel.location_mode_to_layout_mode(value)

    @property
    def orientation(self) -> ShapeTextOrientation:
        return self.body_pr.text_orientation

    @orientation.setter
    def orientation(self, value: ShapeTextOrientation) -> None:
        self.body_pr_for_update.text_orientation = value

    @property
    def position(self) -> ChartDataLabelPosition:
        position = self.d_lbl_pos
        if position != DmlChartDataLabelPr.DefaultPosition:
            return position
        return dmlchartutil.get_data_label_default_position(self._ChartDataLabel__series.series_type)

    @position.setter
    def position(self, value: ChartDataLabelPosition) -> None:
        if value == self.d_lbl_pos:
            return
        if not dmlchartutil.is_data_label_position_supported(self._ChartDataLabel__series.series_type, value):
            raise InvalidOperationException(
                "This series type doesn't support setting the position of a data label.")
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, value)

    @property
    def rotation(self) -> int:
        degrees = self.body_pr.rotation.value_in_degrees
        if math.isnan(degrees):
            return 0
        if math.isinf(degrees):
            return 2147483647 if degrees > 0 else -2147483648
        return max(-2147483648, min(2147483647, round(degrees)))

    @rotation.setter
    def rotation(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, -180, 180, "value")
        self.body_pr_for_update.rotation = DmlAngle.from_degrees(value)

    @property
    def shape_height(self) -> float:
        return self._ChartDataLabel__series.chart.chart_space.dml.height

    @property
    def shape_width(self) -> float:
        return self._ChartDataLabel__series.chart.chart_space.dml.width

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.chart.document.get_theme_internal()

    @property
    def top(self) -> float:
        if self.layout_safe.is_y_set:
            return self.layout_safe.top * self.shape_height
        return 0.0

    @top.setter
    def top(self, value: float) -> None:
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)
        if math.isnan(value):
            raise ArgumentOutOfRangeException("value")
        default_height = 100.0
        shape_height = self.shape_height if not mathutil.is_zero(self.shape_height) else default_height
        self.layout_safe.top = value / shape_height

    @property
    def top_mode(self) -> ChartDataLabelLocationMode:
        from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
        return ChartDataLabel.layout_mode_to_location_mode(self.layout_safe.top_mode)

    @top_mode.setter
    def top_mode(self, value: ChartDataLabelLocationMode) -> None:
        from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
        if self.is_chart_ex:
            raise InvalidOperationException(dmlchartutil.ChartExUnsupportedProperty)
        self.layout_safe.top_mode = ChartDataLabel.location_mode_to_layout_mode(value)

    def warn(self, warningType: WarningType, message: str) -> None:
        # For data labels of PivotFormat, chart is null. So added check.
        # This must be revised when PivotFormat will be moved to public API.
        if self.chart is not None:
            self.chart.warn(warningType, message)