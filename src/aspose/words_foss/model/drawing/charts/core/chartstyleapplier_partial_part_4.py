from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.chartdatatable import ChartDataTable
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry import DmlChartStyleEntry
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.charts.core.dmlsurfacechart import DmlSurfaceChart
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
else:
    ChartAxis = _lazy_import(globals(), 'ChartAxis', 'aspose.words_foss.model.drawing.charts.chartaxis', 'ChartAxis')
    ChartDataLabelCollection = _lazy_import(globals(), 'ChartDataLabelCollection', 'aspose.words_foss.model.drawing.charts.chartdatalabelcollection', 'ChartDataLabelCollection')
    ChartDataTable = _lazy_import(globals(), 'ChartDataTable', 'aspose.words_foss.model.drawing.charts.chartdatatable', 'ChartDataTable')
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    ChartSeries = _lazy_import(globals(), 'ChartSeries', 'aspose.words_foss.model.drawing.charts.chartseries', 'ChartSeries')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlSurfaceChart = _lazy_import(globals(), 'DmlSurfaceChart', 'aspose.words_foss.model.drawing.charts.core.dmlsurfacechart', 'DmlSurfaceChart')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')


class ChartStyleApplier_partial_part_4:
    def apply_chart_style_to_chart_elements(self) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        style = self._ChartStyleApplier__chart_space.dml_chart_style
        plot_area = self.chart_format.plot_area

        self.apply_style_entry(
            self._ChartStyleApplier__chart_space.sp_pr,
            self._ChartStyleApplier__chart_space.tx_pr,
            style[DmlChartStyleItem.ChartArea],
        )

        first_chart = plot_area.first_chart
        plot_area_item = (
            DmlChartStyleItem.PlotArea3D
            if (first_chart is not None and first_chart.is_3_d)
            else DmlChartStyleItem.PlotArea
        )
        self.apply_style_entry(plot_area.sp_pr, None, style[plot_area_item])

        self.apply_style_to_chart_title()
        self.apply_style(plot_area.data_table)

        floor = self.chart_format.floor
        if floor is not None:
            self.apply_style_entry(floor.sp_pr, None, style[DmlChartStyleItem.Floor])

        back_wall = self.chart_format.back_wall
        if back_wall is not None:
            self.apply_style_entry(back_wall.sp_pr, None, style[DmlChartStyleItem.Wall])

        side_wall = self.chart_format.side_wall
        if side_wall is not None:
            self.apply_style_entry(side_wall.sp_pr, None, style[DmlChartStyleItem.Wall])

        self.apply_style(self.chart_format.legend)

        for axis in self._ChartStyleApplier__chart_space.chart_format.plot_area.axes:
            self.apply_style(axis)

        for chart in self._ChartStyleApplier__chart_space.charts:
            chart_pr = chart.chart_pr
            up_down_bars = chart_pr.get_direct_property(DmlChartAttrs.UpDownBars)
            if up_down_bars is not None:
                self.apply_style_entry(up_down_bars.down_bars, None, style[DmlChartStyleItem.DownBar])
                self.apply_style_entry(up_down_bars.up_bars, None, style[DmlChartStyleItem.UpBar])

            drop_line_sp_pr = ChartStyleApplier.get_chart_sp_pr(
                chart_pr, DmlChartAttrs.IsDropLinesVisible, DmlChartAttrs.DropLines
            )
            if drop_line_sp_pr is not None:
                self.apply_style_entry(drop_line_sp_pr, None, style[DmlChartStyleItem.DropLine])

            series_lines_sp_pr = ChartStyleApplier.get_chart_sp_pr(
                chart_pr, DmlChartAttrs.ShowSerLine, DmlChartAttrs.SerLines
            )
            if series_lines_sp_pr is not None:
                self.apply_style_entry(series_lines_sp_pr, None, style[DmlChartStyleItem.SeriesLine])

            hi_low_lines_sp_pr = ChartStyleApplier.get_chart_sp_pr(
                chart_pr, DmlChartAttrs.IsHiLowLinesVisible, DmlChartAttrs.HiLowLines
            )
            if hi_low_lines_sp_pr is not None:
                self.apply_style_entry(hi_low_lines_sp_pr, None, style[DmlChartStyleItem.HighLowLine])

            i = 0
            while i < chart.series.count:
                self.apply_style_to_series(chart.series[i], i)
                i += 1

            surface_chart = chart if isinstance(chart, DmlSurfaceChart) else None
            if surface_chart is not None:
                i = 0
                while i < surface_chart.band_fmts.count:
                    band_sp_pr = surface_chart.band_fmts.get_fmt(i)
                    self.apply_style_entry(band_sp_pr, None, style[DmlChartStyleItem.DataPoint], i)
                    i += 1

    @overload
    def apply_style(self) -> None: ...
    @overload
    def apply_style(self, series: ChartSeries, /) -> None: ...
    @overload
    def apply_style(self, dataLabels: ChartDataLabelCollection, /) -> None: ...
    @overload
    def apply_style(self, axis: ChartAxis, /) -> None: ...
    @overload
    def apply_style(self, txPr: DmlChartTxPr, styleItem: DmlChartStyleItem, /) -> None: ...
    @overload
    def apply_style(self, legend: ChartLegend, /) -> None: ...
    @overload
    def apply_style(self, dataTable: ChartDataTable, /) -> None: ...
    @overload
    def apply_style(self, marker: ChartMarker, chartElementIndex: int, /) -> None: ...
    def apply_style(self, series: ChartSeries | ChartDataLabelCollection | ChartAxis | DmlChartTxPr | ChartLegend | ChartDataTable | ChartMarker = ..., styleItem: DmlChartStyleItem | int = ..., /) -> None:
        if series is ...:
            # ApplyStyle(): the chart-wide styling.
            for chart in self._ChartStyleApplier__chart_space.charts:
                self.define_style_dependent_properties(chart)
            self.apply_chart_style_to_chart_elements()
        elif isinstance(series, ChartMarker):
            # ApplyStyle(ChartMarker marker, int chartElementIndex)
            from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

            marker = series
            chart_element_index = styleItem
            if marker.symbol == MarkerSymbol.None_:
                return
            style = self._ChartStyleApplier__chart_space.dml_chart_style
            marker_pr = marker.marker_pr
            sp_pr = marker_pr.get_direct_property(DmlChartMarkerAttr.SpPr)
            if sp_pr is None:
                # Set cloned inherited value.
                sp_pr = marker_pr.get_property(DmlChartMarkerAttr.SpPr)
                sp_pr = sp_pr.clone() if sp_pr is not None else DmlChartSpPr()
                marker_pr.set_property(DmlChartMarkerAttr.SpPr, sp_pr)

            self.apply_style_entry(sp_pr, None, style[DmlChartStyleItem.DataPointMarker], chart_element_index)

            layout = style.data_point_marker_layout
            if layout.size != 0:
                marker.size = layout.size
            else:
                marker.marker_pr.remove_property(DmlChartMarkerAttr.Size)

            if layout.symbol != "":
                if layout.marker_symbol != MarkerSymbol.Default:
                    symbol = layout.marker_symbol
                else:
                    auto_symbols = ChartStyleApplier._ChartStyleApplier__marker_auto_symbols
                    count = len(auto_symbols)
                    position = chart_element_index % count
                    if chart_element_index < 0 and position != 0:
                        position -= count
                    if not 0 <= position < count:
                        raise IndexError("Index was outside the bounds of the array.")
                    symbol = auto_symbols[position]
                marker.set_symbol_internal(symbol)
            else:
                marker.marker_pr.remove_property(DmlChartMarkerAttr.Symbol)
        elif styleItem is not ...:
            # ApplyStyle(DmlChartTxPr txPr, DmlChartStyleItem styleItem)
            self.apply_style_entry_to_tx_pr(
                series, self._ChartStyleApplier__chart_space.dml_chart_style[styleItem], 0
            )
        elif series is None:
            # A null axis, legend or data table has nothing to style.
            return
        elif isinstance(series, ChartSeries):
            # ApplyStyle(ChartSeries series)
            self.apply_style_to_series(series, series.index)
        elif isinstance(series, ChartDataLabelCollection):
            # ApplyStyle(ChartDataLabelCollection dataLabels)
            data_labels = series
            self.fix_data_label_position(data_labels)

            style = self._ChartStyleApplier__chart_space.dml_chart_style
            chart = data_labels.chart
            labels_style_entry = style[DmlChartStyleItem.DataLabel]

            if chart.is_pie_chart and (chart.chart_type != DmlChartType.DoughnutChart):
                for data_label in data_labels:
                    self.apply_style_entry_to_data_label(data_label, labels_style_entry)
            else:
                self.apply_style_entry(data_labels.sp_pr, data_labels.tx_pr, labels_style_entry)

            # DmlChartStyleItem.DataLabelCallout is not currently supported.

            leader_lines_sp_pr = data_labels.label_pr.get_property(DmlChartDataLabelAttrs.LeaderLines)
            if leader_lines_sp_pr is not None:
                self.apply_style_entry(leader_lines_sp_pr, None, style[DmlChartStyleItem.LeaderLine])
        elif isinstance(series, ChartAxis):
            # ApplyStyle(ChartAxis axis)
            from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

            axis = series
            style = self._ChartStyleApplier__chart_space.dml_chart_style

            self.apply_style_to_axis_title(axis)

            style_item = ChartStyleApplier.get_axis_style_item(axis)
            self.apply_style_entry(axis.sp_pr, axis.tx_pr, style[style_item])

            if axis.major_gridlines is not None:
                self.apply_style_entry(axis.major_gridlines.sp_pr, None, style[DmlChartStyleItem.GridlineMajor])

            if axis.minor_gridlines is not None:
                self.apply_style_entry(axis.minor_gridlines.sp_pr, None, style[DmlChartStyleItem.GridlineMinor])
        elif isinstance(series, ChartLegend):
            # ApplyStyle(ChartLegend legend)
            legend = series
            style_entry = self._ChartStyleApplier__chart_space.dml_chart_style[DmlChartStyleItem.Legend]
            self.apply_style_entry(legend.sp_pr, legend.tx_pr, style_entry)

            for entry in legend.legend_entries.materialized_legend_entries:
                self.apply_style_entry(None, entry.tx_pr, style_entry, entry.index)
        elif isinstance(series, ChartDataTable):
            # ApplyStyle(ChartDataTable dataTable)
            data_table = series
            self.apply_style_entry(
                data_table.sp_pr,
                data_table.tx_pr,
                self._ChartStyleApplier__chart_space.dml_chart_style[DmlChartStyleItem.DataTable],
            )
        else:
            raise TypeError("ApplyStyle: unsupported argument type")

    def apply_style_entry_to_data_label(self, dataLabel: ChartDataLabel, styleEntry: DmlChartStyleEntry) -> None:
        label_pr = dataLabel.label_pr

        sp_pr = label_pr.get_direct_property(DmlChartDataLabelAttrs.SpPr)
        if sp_pr is None:
            # Set cloned inherited value.
            sp_pr = label_pr.get_property(DmlChartDataLabelAttrs.SpPr)
            sp_pr = sp_pr.clone() if sp_pr is not None else DmlChartSpPr()
            label_pr.set_property(DmlChartDataLabelAttrs.SpPr, sp_pr)

        tx_pr = label_pr.get_direct_property(DmlChartDataLabelAttrs.TxPr)
        if tx_pr is None:
            # Set cloned inherited value.
            tx_pr = label_pr.get_property(DmlChartDataLabelAttrs.TxPr)
            tx_pr = tx_pr.clone() if tx_pr is not None else DmlChartTxPr()
            label_pr.set_property(DmlChartDataLabelAttrs.TxPr, tx_pr)

        self.apply_style_entry(sp_pr, tx_pr, styleEntry, dataLabel.index)

    def apply_style_to_axis_title(self, axis: ChartAxis) -> None:
        title = axis.title_internal
        if title is not None:
            self.apply_style_entry(
                title.sp_pr,
                title.tx_pr,
                self._ChartStyleApplier__chart_space.dml_chart_style[DmlChartStyleItem.AxisTitle],
            )

    def apply_style_to_chart_title(self) -> None:
        title = self.chart_format.dc_title
        if title is not None:
            self.apply_style_entry(
                title.sp_pr,
                title.tx_pr,
                self._ChartStyleApplier__chart_space.dml_chart_style[DmlChartStyleItem.Title],
            )

    def apply_style_to_series(self, series: ChartSeries, chartElementIndex: int) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        self.mark_markers_for_showing_if_required(series)

        style = self._ChartStyleApplier__chart_space.dml_chart_style
        chart = series.chart

        if series.has_data_labels:
            data_labels = series.data_labels
            self.apply_style(data_labels)

        if series.x_error_bars is not None:
            self.apply_style_entry(series.x_error_bars.sp_pr, None, style[DmlChartStyleItem.ErrorBar])

        if series.y_error_bars is not None:
            self.apply_style_entry(series.y_error_bars.sp_pr, None, style[DmlChartStyleItem.ErrorBar])

        data_point_item = ChartStyleApplier.get_data_point_style_item(chart)
        if chart.is_pie_chart:
            j = 0
            while j < series.data_points.count:
                data_point = series.data_points[j]
                data_point.materialize_sp_pr()
                self.apply_style_entry(data_point.sp_pr, None, style[data_point_item], j)
                j += 1
        else:
            sp_pr = series.default_data_point.sp_pr
            no_line = (
                ChartStyleApplier.need_preserve_data_point_no_line(chart.chart_type)
                and (sp_pr is not None)
                and ((sp_pr.outline.fill is None) or (sp_pr.outline.fill.dml_fill_type == DmlFillType.NoFill))
            )

            self.apply_style_entry(series.default_data_point.sp_pr, None, style[data_point_item], chartElementIndex)

            if no_line:
                sp_pr.outline.fill = DmlNoFill()

        self.apply_style(series.default_data_point.marker, chartElementIndex)

        for trend_line in series.trendlines:
            self.apply_style_entry(trend_line.sp_pr, None, style[DmlChartStyleItem.TrendLine])

            trend_line_label = trend_line.trendline_lbl
            if trend_line_label is not None:
                self.apply_style_entry(
                    trend_line_label.sp_pr,
                    trend_line_label.tx_pr,
                    style[DmlChartStyleItem.TrendlineLabel],
                )