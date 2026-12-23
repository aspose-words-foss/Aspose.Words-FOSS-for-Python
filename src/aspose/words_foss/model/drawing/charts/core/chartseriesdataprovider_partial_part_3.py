from __future__ import annotations
import datetime

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.model.drawing.charts.chartmultilevelvalue import ChartMultilevelValue
    from aspose.words_foss.model.drawing.charts.chartxvalue import ChartXValue
    from aspose.words_foss.model.drawing.charts.chartxvaluetype import ChartXValueType
    from aspose.words_foss.model.drawing.charts.chartyvalue import ChartYValue
    from aspose.words_foss.model.drawing.charts.chartyvaluetype import ChartYValueType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue import DmlChartMultiLvlNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue import DmlChartMultiLvlStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    ChartMultilevelValue = _lazy_import(globals(), 'ChartMultilevelValue', 'aspose.words_foss.model.drawing.charts.chartmultilevelvalue', 'ChartMultilevelValue')
    ChartXValue = _lazy_import(globals(), 'ChartXValue', 'aspose.words_foss.model.drawing.charts.chartxvalue', 'ChartXValue')
    ChartXValueType = _lazy_import(globals(), 'ChartXValueType', 'aspose.words_foss.model.drawing.charts.chartxvaluetype', 'ChartXValueType')
    ChartYValue = _lazy_import(globals(), 'ChartYValue', 'aspose.words_foss.model.drawing.charts.chartyvalue', 'ChartYValue')
    ChartYValueType = _lazy_import(globals(), 'ChartYValueType', 'aspose.words_foss.model.drawing.charts.chartyvaluetype', 'ChartYValueType')
    DmlChartMultiLvlNumValue = _lazy_import(globals(), 'DmlChartMultiLvlNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue', 'DmlChartMultiLvlNumValue')
    DmlChartMultiLvlStrValue = _lazy_import(globals(), 'DmlChartMultiLvlStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue', 'DmlChartMultiLvlStrValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class ChartSeriesDataProvider_partial_part_3:
    def add_value(self, xValue: ChartXValue, yValue: ChartYValue, bubbleSize: float) -> None:
        index = self.value_count
        self.value_count = index + 1

        if self.is_x_value_supported:
            self._ChartSeriesDataProvider__series.x_values.set_value(index, xValue)
            dml_value = self.chart_x_value_to_dml_chart_value(xValue, index)
            self.x_dml_chart_values.add_null_aware(dml_value, index)

        if self.is_y_value_supported:
            self._ChartSeriesDataProvider__series.y_values.set_value(index, yValue)
            dml_value = self.chart_y_value_to_dml_chart_value(yValue, index)
            self.y_dml_chart_values.add_null_aware(dml_value, index)

        if self.is_bubble_size_supported:
            self._ChartSeriesDataProvider__series.bubble_sizes[index] = bubbleSize
            dml_value = self.bubble_size_to_dml_chart_value(bubbleSize, index)
            self.bubble_size_dml_chart_values.add_null_aware(dml_value, index)

    def change_bubble_size(self, bubbleSize: float, index: int) -> None:
        dml_value = self.bubble_size_to_dml_chart_value(bubbleSize, index)
        self.bubble_size_dml_chart_values.add_null_aware(dml_value, index)

        self.data_changed()

    def change_x_value(self, xValue: ChartXValue, index: int) -> None:
        old_point_infos = None
        old_point_count = 0
        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_x_values:
            old_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
            old_point_count = self.data_points.count

        dml_value = self.chart_x_value_to_dml_chart_value(xValue, index)
        self.x_dml_chart_values.add_null_aware(dml_value, index)

        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_x_values:
            new_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
            new_point_count = self.data_points.count
            self.update_points(old_point_infos, old_point_count, new_point_infos, new_point_count)

        self.data_changed()

    def change_y_value(self, yValue: ChartYValue, index: int) -> None:
        old_point_infos = None
        old_point_count = 0
        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_y_values:
            old_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
            old_point_count = self.data_points.count

        dml_value = self.chart_y_value_to_dml_chart_value(yValue, index)
        self.y_dml_chart_values.add_null_aware(dml_value, index)

        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_y_values:
            new_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
            new_point_count = self.data_points.count
            self.update_points(old_point_infos, old_point_count, new_point_infos, new_point_count)

        self.data_changed()

    def chart_x_value_to_dml_chart_value(self, value: ChartXValue, index: int) -> DmlChartValue:
        if value is None:
            return None

        value_type = value.value_type
        if value_type == ChartXValueType.String:
            x_type = self.x_dml_chart_values.value_type
            if x_type == DmlChartValueType.String:
                return DmlChartStrValue(index, value.string_value)
            if x_type == DmlChartValueType.MultiLvlString:
                multi_level_value = DmlChartMultiLvlStrValue(index)
                multi_level_value.add_level_value(value.string_value, 0)
                return multi_level_value
            return None

        if value_type == ChartXValueType.Multilevel:
            multi_level_value = DmlChartMultiLvlStrValue(index)
            multilevel = value.multilevel_value

            # Levels in DmlChartMultiLvlStrValue are in the reverse order.
            # If the destination DmlChartValueCollection and the creating value have different level numbers,
            # this is resolved in DmlChartValueCollection.AddPointNullAware.

            level = 0
            if multilevel.level_3 is not None:
                multi_level_value.add_level_value(multilevel.level_3, level)
                level += 1

            if (multilevel.level_2 is not None) or (level > 0):
                multi_level_value.add_level_value(multilevel.level_2, level)
                level += 1

            multi_level_value.add_level_value(multilevel.level_1, level)
            return multi_level_value

        if value_type == ChartXValueType.Double:
            return self.create_number_based_chart_value(index, value.double_value, self.x_dml_chart_values)

        if value_type == ChartXValueType.DateTime:
            word_date_time = dmlchartutil.get_double_from_date(value.date_time_value)
            return self.create_number_based_chart_value(index, word_date_time, self.x_dml_chart_values)

        if value_type == ChartXValueType.Time:
            numeric_time = value.time_value.total_seconds() / 86400.0
            return self.create_number_based_chart_value(index, numeric_time, self.x_dml_chart_values)

        return None

    def chart_y_value_to_dml_chart_value(self, value: ChartYValue, index: int) -> DmlChartValue:
        if value is None:
            return None

        value_type = value.value_type
        if value_type == ChartYValueType.Double:
            numeric_value = value.double_value
        elif value_type == ChartYValueType.DateTime:
            numeric_value = dmlchartutil.get_double_from_date(value.date_time_value)
        elif value_type == ChartYValueType.Time:
            numeric_value = value.time_value.total_seconds() / 86400.0
        else:
            return None

        return self.create_number_based_chart_value(index, numeric_value, self.y_dml_chart_values)

    @staticmethod
    def create_number_based_chart_value(index: int, value: float, collection: DmlChartValueCollection) -> DmlChartValue:
        value_type = collection.value_type
        if value_type == DmlChartValueType.Numeric:
            return DmlChartNumValue(index, value)
        if value_type == DmlChartValueType.MultiLvlNumeric:
            multi_level_value = DmlChartMultiLvlNumValue(index, collection.level_properties)
            multi_level_value.add_level_value(value, 0)
            return multi_level_value
        return None

    def get_bubble_size(self, index: int) -> float:
        dml_value = self.bubble_size_dml_chart_values[index]
        if not DmlChartValue.is_null_or_none(dml_value):
            return dml_value.value
        return self._ChartSeriesDataProvider__null_bubble_size

    def get_x_value(self, index: int, valueType: ChartXValueType) -> ChartXValue:
        dml_value = self.x_dml_chart_values[index]
        if DmlChartValue.is_null_or_none(dml_value):
            return None

        if valueType == ChartXValueType.String:
            if dml_value.value_type == DmlChartValueType.String:
                return ChartXValue.from_string(dml_value.string_value)
            if dml_value.value_type == DmlChartValueType.MultiLvlString:
                multi_level_value = dml_value
                return ChartXValue.from_string(multi_level_value.levels[0])
            return None

        if valueType == ChartXValueType.Multilevel:
            multi_level_value = dml_value
            return ChartXValue.from_multilevel_value(ChartMultilevelValue(
                multi_level_value.get_level_text_in_reverse_order(0),
                multi_level_value.get_level_text_in_reverse_order(1),
                multi_level_value.get_level_text_in_reverse_order(2)))

        if valueType == ChartXValueType.Double:
            return ChartXValue.from_double(dml_value.value)

        if valueType == ChartXValueType.DateTime:
            date_time = dmlchartutil.get_date_from_double(dml_value.value)
            return ChartXValue.from_date_time(date_time)

        if valueType == ChartXValueType.Time:
            time_span = datetime.timedelta(days=dml_value.value)
            return ChartXValue.from_time_span(time_span)

        return None

    def get_y_value(self, index: int, valueType: ChartYValueType) -> ChartYValue:
        dml_value = self.y_dml_chart_values[index]
        if DmlChartValue.is_null_or_none(dml_value):
            return None


        if valueType == ChartYValueType.Double:
            return ChartYValue.from_double(dml_value.value)

        if valueType == ChartYValueType.DateTime:
            date_time = dmlchartutil.get_date_from_double(dml_value.value)
            return ChartYValue.from_date_time(date_time)

        if valueType == ChartYValueType.Time:
            time_span = datetime.timedelta(days=dml_value.value)
            return ChartYValue.from_time_span(time_span)

        return None

    @property
    def has_data_points_or_labels(self) -> bool:
        return self.data_labels.has_items or self.data_points.has_items

    def insert_value(self, index: int, xValue: ChartXValue, yValue: ChartYValue, bubbleSize: float) -> None:

        old_point_infos = None
        old_point_count = 0
        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_x_values:
            if self.is_x_value_affects_next_value_data_points:
                old_point_infos = self.data_point_info_retriever.get_data_point_infos(index, False)
            else:
                old_point_infos = []
            old_point_count = self.data_points.count

        if self.is_x_value_supported:
            self._ChartSeriesDataProvider__series.x_values.insert(index, xValue)
            dml_value = self.chart_x_value_to_dml_chart_value(xValue, index)
            self.x_dml_chart_values.insert(index, dml_value)

        if self.is_y_value_supported:
            self._ChartSeriesDataProvider__series.y_values.insert(index, yValue)
            dml_value = self.chart_y_value_to_dml_chart_value(yValue, index)
            self.y_dml_chart_values.insert(index, dml_value)

        if self.is_bubble_size_supported:
            self._ChartSeriesDataProvider__series.bubble_sizes.insert(index, bubbleSize)
            dml_value = self.bubble_size_to_dml_chart_value(bubbleSize, index)
            self.bubble_size_dml_chart_values.insert(index, dml_value)

        if self.has_data_points_or_labels and not self.is_no_correspondence_between_data_points_and_values:
            if self.is_complex_correspondence_between_data_points_and_x_values:
                new_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
                new_point_count = self.data_points.count

                # Make ValueIndex in oldPointInfos compatible with newPointInfos.
                # oldPointInfos contains point infos generated before the insertion for the current 'index + 1' value.
                # 'i' is an index from the end of oldPointInfos and newPointInfos.
                for i in range(min(len(old_point_infos), len(new_point_infos))):
                    new_info_index = len(new_point_infos) - i - 1

                    # Process only point infos related to the value after the inserted one. If there are still
                    # non-processed point infos left in oldPointInfos, they now refers to the inserted value.
                    if new_point_infos[new_info_index].value_index != index + 1:
                        break

                    old_info_index = len(old_point_infos) - i - 1
                    old_point_infos[old_info_index].value_index += 1

                self.update_points(old_point_infos, old_point_count, new_point_infos, new_point_count)
            else:
                self.data_points.insert(index)
                self.data_labels.insert(index)

        self.data_changed()

    def remove_all_values(self) -> None:
        if self._ChartSeriesDataProvider__series.chart_ex_chart_data is not None:
            for data_source in self._ChartSeriesDataProvider__series.chart_ex_chart_data.data_sources:
                data_source.values.clear()

        if self.is_x_value_supported:
            self._ChartSeriesDataProvider__series.x_values.clear()
        if self.x_dml_chart_values is not None:
            self.x_dml_chart_values.clear()

        if self.is_y_value_supported:
            self._ChartSeriesDataProvider__series.y_values.clear()
        if self.y_dml_chart_values is not None:
            self.y_dml_chart_values.clear()

        if self.is_bubble_size_supported:
            self._ChartSeriesDataProvider__series.bubble_sizes.clear()
        if self.bubble_size_dml_chart_values is not None:
            self.bubble_size_dml_chart_values.clear()

        self.data_changed()

    def remove_value(self, index: int) -> None:
        old_point_infos = None
        old_point_count = 0
        if self.has_data_points_or_labels and not self.is_no_correspondence_between_data_points_and_values:
            if self.is_complex_correspondence_between_data_points_and_x_values:
                old_point_infos = self.data_point_info_retriever.get_data_point_infos(index, True)
                old_point_count = self.data_points.count
            else:
                self.data_points.remove(index)
                self.data_labels.remove(index)

        if self.is_x_value_supported:
            self._ChartSeriesDataProvider__series.x_values.remove(index)
            self.x_dml_chart_values.remove(index)

        if self.is_y_value_supported:
            self._ChartSeriesDataProvider__series.y_values.remove(index)
            self.y_dml_chart_values.remove(index)

        if self.is_bubble_size_supported:
            self._ChartSeriesDataProvider__series.bubble_sizes.remove(index)
            self.bubble_size_dml_chart_values.remove(index)

        if self.has_data_points_or_labels and self.is_complex_correspondence_between_data_points_and_x_values:
            if self.is_x_value_affects_next_value_data_points:
                new_point_infos = self.data_point_info_retriever.get_data_point_infos(index, False)
            else:
                new_point_infos = []
            new_point_count = self.data_points.count

            # Make ValueIndex in newPointInfos compatible with oldPointInfos.
            # oldPointInfos contains point infos generated before the insertion for the removed and next values.
            # 'i' is an index from the end of oldPointInfos and newPointInfos.
            for i in range(min(len(old_point_infos), len(new_point_infos))):
                old_info_index = len(old_point_infos) - i - 1

                # Process only point infos related to the value after the removed one. If there are still
                # non-processed point infos left in newInfosIndex, they have become irrelevant after the value
                # removal, and the corresponding data points/labels should be removed.
                if old_point_infos[old_info_index].value_index != index + 1:
                    break

                new_info_index = len(new_point_infos) - i - 1
                new_point_infos[new_info_index].value_index += 1

            self.update_points(old_point_infos, old_point_count, new_point_infos, new_point_count)

        self.data_changed()