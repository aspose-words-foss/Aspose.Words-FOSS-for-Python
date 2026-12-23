from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider_partial_part_1 import ChartSeriesDataProvider_partial_part_1
from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider_partial_part_2 import ChartSeriesDataProvider_partial_part_2
from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider_partial_part_3 import ChartSeriesDataProvider_partial_part_3
from aspose.words_foss.model.drawing.charts.core.iseriesdatastore import ISeriesDataStore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.chartdatapointcollection import ChartDataPointCollection
    from aspose.words_foss.model.drawing.charts.core.chartexdatapointinforetriever import ChartExDataPointInfoRetriever
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.chartxvaluetype import ChartXValueType
    from aspose.words_foss.model.drawing.charts.core.datapointinfo import DataPointInfo
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue import DmlChartMultiLvlNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ChartExDataPointInfoRetriever = _lazy_import(globals(), 'ChartExDataPointInfoRetriever', 'aspose.words_foss.model.drawing.charts.core.chartexdatapointinforetriever', 'ChartExDataPointInfoRetriever')
    ChartXValueType = _lazy_import(globals(), 'ChartXValueType', 'aspose.words_foss.model.drawing.charts.chartxvaluetype', 'ChartXValueType')
    DimensionType = _lazy_import(globals(), 'DimensionType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype', 'DimensionType')
    DmlChartMultiLvlNumValue = _lazy_import(globals(), 'DmlChartMultiLvlNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue', 'DmlChartMultiLvlNumValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ChartSeriesDataProvider(ChartSeriesDataProvider_partial_part_1, ChartSeriesDataProvider_partial_part_2, ChartSeriesDataProvider_partial_part_3, ISeriesDataStore):
    __null_bubble_size: float = float("nan")

    def __init__(self, series: ChartSeries) -> None:
        self.__series: ChartSeries = series
        self.__data_point_info_retriever: ChartExDataPointInfoRetriever = None

    @property
    def bubble_size_dml_chart_values(self) -> DmlChartValueCollection:
        return self.__series.size.values

    @property
    def chart(self) -> DmlChart:
        return self.__series.chart

    def data_changed(self) -> None:
        # Box&Whisker chart may have unknown 'size' dimension. After changing data in AW and opening the document
        # in MS Word, if this dimension is preserved, MS Word copies data from it to the Y values dimension.
        # Remove it.
        if self.is_chart_ex_chart and (self.layout_type == SeriesLayout.BoxWhisker):
            self.__series.chart_ex_chart_data.remove_data_source(DimensionType.Size)

        # Remove a fallback image shape as it has become non-actual after data was changed.
        shape_run_pr = self.chart.chart_space.dml.run_pr
        if shape_run_pr.alternate_content is not None:
            # For Word 2016 charts, remove the alternate content at all because the renderer throws exceptions
            # when draws such charts.
            if self.is_chart_ex_chart:
                shape_run_pr.remove(fontattr.AlternateContent)
            else:
                shape_run_pr.alternate_content.fall_back = None

        # Need to mark the collections as literal data to remove XLSX formulas, otherwise MS Word may generate
        # wrong data when building the XLSX document.
        if self.is_x_value_supported and (self.__series.x.data_source.value_ref is not None):
            self.__series.x.data_source.value_ref.mark_as_literal_data()

        if self.is_y_value_supported and (self.__series.y.data_source.value_ref is not None):
            self.__series.y.data_source.value_ref.mark_as_literal_data()

        if self.is_bubble_size_supported and (self.__series.size.data_source.value_ref is not None):
            self.__series.size.data_source.value_ref.mark_as_literal_data()

        if self.__series.tx is not None and self.__series.tx.str_ref is not None:
            self.__series.tx.str_ref.mark_as_literal_data()

        # After changing series data, an existing embedded/linked XLSX document does not contain the changes, we
        # need to remove it.
        if self.chart.chart_space.has_external_data:
            self.chart.chart_space.remove_external_data_linkage()

            # Removed XLSX document might contain some formatting or additional data: generate a warning.
            self.chart.document.warn(
                WarningType.DataLoss,
                WarningSource.DrawingML,
                warningstrings.ChartDataRegeneration,
            )

    @property
    def data_labels(self) -> ChartDataLabelCollection:
        return self.__series.data_labels

    @property
    def data_point_info_retriever(self) -> ChartExDataPointInfoRetriever:
        if self.__data_point_info_retriever is None:
            self.__data_point_info_retriever = ChartExDataPointInfoRetriever(self.__series, True)

        return self.__data_point_info_retriever

    @property
    def data_points(self) -> ChartDataPointCollection:
        return self.__series.data_points

    @staticmethod
    def get_format_code(dimensionData: DmlChartDimensionData) -> str:
        format_code = dimensionData.values.format_code
        if stringutil.has_chars(format_code):
            return format_code

        chart_value = dimensionData.values.get_first_not_null_value()

        if isinstance(chart_value, DmlChartNumValue):
            return chart_value.format_code

        if isinstance(chart_value, DmlChartMultiLvlNumValue):
            return chart_value.get_format_code(0)

        return None

    @property
    def is_bubble_size_supported(self) -> bool:
        return self.chart.chart_type == DmlChartType.BubbleChart

    @property
    def is_chart_ex_chart(self) -> bool:
        return self.chart.chart_type == DmlChartType.ChartExChart

    @property
    def is_complex_correspondence_between_data_points_and_x_values(self) -> bool:
        if not self.is_chart_ex_chart:
            return False

        layout_type = self.layout_type
        if layout_type in (SeriesLayout.BoxWhisker, SeriesLayout.Treemap, SeriesLayout.Sunburst):
            return True
        if layout_type == SeriesLayout.ClusteredColumn:
            # Pareto chart.
            return self.__series.layout_pr.is_aggregation
        return False

    @property
    def is_complex_correspondence_between_data_points_and_y_values(self) -> bool:
        return self.is_chart_ex_chart and (self.layout_type == SeriesLayout.BoxWhisker)

    @property
    def is_no_correspondence_between_data_points_and_values(self) -> bool:
        # Histogram chart
        return (
            self.is_chart_ex_chart
            and (self.layout_type == SeriesLayout.ClusteredColumn)
            and not self.__series.layout_pr.is_aggregation
        )

    @property
    def is_x_value_affects_next_value_data_points(self) -> bool:
        if not self.is_chart_ex_chart:
            return False

        layout_type = self.layout_type
        if layout_type in (SeriesLayout.Treemap, SeriesLayout.Sunburst):
            return True
        return False

    @property
    def is_x_value_supported(self) -> bool:
        # Word 2016 Pareto line series does not have data.
        return (not self.is_chart_ex_chart) or (self.layout_type != SeriesLayout.ParetoLine)

    def is_x_value_type_supported(self, value: ChartXValueType) -> bool:
        if not self.is_chart_ex_chart:
            # Although string and multilevel values are not displayed and replaced with numbers in Bubble and
            # Scatter charts, the SeriesCollection.Add method can be used to create series with string values
            # in these chart types: so let's allow all value types in non-Word 2016 charts.
            return True

        # Looks like MS Word creates only string dimensions for X values of these chart types and numeric
        # values may be not displayed.
        layout_type = self.layout_type
        if layout_type in (SeriesLayout.BoxWhisker, SeriesLayout.Funnel, SeriesLayout.Waterfall, SeriesLayout.RegionMap):
            return value == ChartXValueType.String
        if layout_type in (SeriesLayout.Treemap, SeriesLayout.Sunburst):
            return value == ChartXValueType.Multilevel
        if layout_type == SeriesLayout.ClusteredColumn:
            if self.__series.layout_pr.is_aggregation:
                # Pareto chart
                return value == ChartXValueType.String
            # Histogram chart
            return (value != ChartXValueType.String) and (value != ChartXValueType.Multilevel)
        if layout_type == SeriesLayout.ParetoLine:
            return False  # Pareto line cannot has data.

        return False

    @property
    def is_y_value_supported(self) -> bool:
        if not self.is_chart_ex_chart:
            return True

        # Word 2016 Histogram chart has only X values.
        is_histogram = (self.layout_type == SeriesLayout.ClusteredColumn) and not self.__series.layout_pr.is_aggregation
        # Word 2016 Pareto line series does not have data.
        return (not is_histogram) and (self.layout_type != SeriesLayout.ParetoLine)

    @property
    def layout_type(self) -> SeriesLayout:
        return self.__series.layout_type

    def update_points(
        self,
        oldPointInfos: list[DataPointInfo],
        oldPointCount: int,
        newPointInfos: list[DataPointInfo],
        newPointCount: int,
    ) -> None:
        # For any change of the X value collection of a Treemap or Sunburst chart, it is needed to check the
        # data points/labels of the next X value, because there may be added/removed data points/labels related
        # to it.


        # It is expected that infos are ordered by DataPointIndex. The indexes of the contained data points are
        # continuous except for a Box&Whisker chart.
        for i in range(1, len(oldPointInfos)):
            pass
        for i in range(1, len(newPointInfos)):
            pass

        # Preserve data points/labels if possible.

        # Check from the end at first because the arrays may contain data points for the non-affected next value.
        for i in range(min(len(oldPointInfos), len(newPointInfos))):
            old_point_info_index = len(oldPointInfos) - i - 1
            old_point_info = oldPointInfos[old_point_info_index]
            new_point_info_index = len(newPointInfos) - i - 1
            new_point_info = newPointInfos[new_point_info_index]

            if (old_point_info.value_index != new_point_info.value_index) or (
                old_point_info.value_level != new_point_info.value_level
            ):
                break

            old_point_index_from_end = oldPointCount - old_point_info.index - 1
            new_point_index_from_end = newPointCount - new_point_info.index - 1
            if old_point_index_from_end != new_point_index_from_end:
                break

            # Preserve this data point and label.
            oldPointInfos[old_point_info_index] = None
            newPointInfos[new_point_info_index] = None

        # Check from the beginning.
        for i in range(min(len(oldPointInfos), len(newPointInfos))):
            old_point_info = oldPointInfos[i]
            new_point_info = newPointInfos[i]
            if (old_point_info is None) or (new_point_info is None):
                break

            if (
                (old_point_info.index != new_point_info.index)
                or (old_point_info.value_index != new_point_info.value_index)
                or (old_point_info.value_level != new_point_info.value_level)
            ):
                break

            # Preserve this data point and label.
            oldPointInfos[i] = None
            newPointInfos[i] = None

        # Remove data points/labels.
        for i in range(len(oldPointInfos) - 1, -1, -1):
            info = oldPointInfos[i]
            if (info is None) or info.is_point_referenced_by_other_values:
                continue  # The point/label should be preserved.

            self.data_points.remove(info.index)
            self.data_labels.remove(info.index)

        # Insert data points/labels.
        for info in newPointInfos:
            # is_point_referenced_by_other_values means that the data point existed before the change.
            if (info is None) or info.is_point_referenced_by_other_values:
                continue  # Data point/label already exists: no need to insert.

            self.data_points.insert(info.index)
            self.data_labels.insert(info.index)

    @property
    def value_count(self) -> int:
        count = 0

        # When last values of a collection are empty, sometimes MS Word reduces PointsCount, thus we must
        # check PointsCount of all collections here.

        if self.is_x_value_supported and (self.x_dml_chart_values is not None):
            count = self.x_dml_chart_values.value_count

        if self.is_y_value_supported and (self.y_dml_chart_values is not None):
            count = max(count, self.y_dml_chart_values.value_count)

        if self.is_bubble_size_supported and (self.bubble_size_dml_chart_values is not None):
            count = max(count, self.bubble_size_dml_chart_values.value_count)

        return count

    @value_count.setter
    def value_count(self, value: int) -> None:
        if self.is_x_value_supported:
            self.x_dml_chart_values.value_count = value

        if self.is_y_value_supported:
            self.y_dml_chart_values.value_count = value

        if self.is_bubble_size_supported:
            self.bubble_size_dml_chart_values.value_count = value

    @property
    def x_dml_chart_values(self) -> DmlChartValueCollection:
        return self.__series.x.values

    @property
    def y_dml_chart_values(self) -> DmlChartValueCollection:
        return self.__series.y.values