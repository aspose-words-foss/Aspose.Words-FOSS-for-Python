from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.axiscategorytype import AxisCategoryType
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartnumberformat import ChartNumberFormat
    from aspose.words_foss.model.drawing.charts.chartxvaluetype import ChartXValueType
    from aspose.words_foss.model.drawing.charts.chartyvaluetype import ChartYValueType
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
    from aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout import SeriesLayout
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AxisCategoryType = _lazy_import(globals(), 'AxisCategoryType', 'aspose.words_foss.model.drawing.charts.axiscategorytype', 'AxisCategoryType')
    ChartNumberFormat = _lazy_import(globals(), 'ChartNumberFormat', 'aspose.words_foss.model.drawing.charts.chartnumberformat', 'ChartNumberFormat')
    ChartXValueType = _lazy_import(globals(), 'ChartXValueType', 'aspose.words_foss.model.drawing.charts.chartxvaluetype', 'ChartXValueType')
    ChartYValueType = _lazy_import(globals(), 'ChartYValueType', 'aspose.words_foss.model.drawing.charts.chartyvaluetype', 'ChartYValueType')
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')
    SeriesLayout = _lazy_import(globals(), 'SeriesLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.serieslayout', 'SeriesLayout')


class ChartSeriesDataProvider_partial_part_1:
    def adjust_x_format_codes(self, xValueType: ChartXValueType) -> None:
        chart = self.chart
        chart2d = chart if isinstance(chart, IDmlChart2D) else None
        axis = chart2d.ax_x if chart2d is not None else None

        if xValueType in (ChartXValueType.String, ChartXValueType.Multilevel):
            self.x_dml_chart_values.format_code = None

            if axis is not None:
                self.set_automatic_axis_category_type(axis)
                axis.number_format.format_code = ChartNumberFormat.GeneralFormatCode
                axis.number_format.is_linked_to_source = True

        elif xValueType == ChartXValueType.Double:
            # Do not change current format if it is already numeric.
            if not self.is_numeric_format(self.x_dml_chart_values.format_code):
                self.x_dml_chart_values.format_code = ChartNumberFormat.GeneralFormatCode

            if axis is not None:
                self.set_automatic_axis_category_type(axis)

                # Do not change current format if it is already numeric.
                if not self.is_numeric_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.GeneralFormatCode

        elif xValueType == ChartXValueType.DateTime:
            # Do not change current format if it is already DateTime.
            if not self.is_date_time_format(self.x_dml_chart_values.format_code):
                self.x_dml_chart_values.format_code = ChartNumberFormat.DefaultDateFormatCode

            if axis is not None:
                axis.category_type = AxisCategoryType.Time

                # Do not change current format if it is already DateTime.
                if not self.is_date_time_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.DefaultDateFormatCode

        elif xValueType == ChartXValueType.Time:
            # Do not change current format if it is already Time.
            if not dmlchartformatcodevalidator.is_time_format(self.x_dml_chart_values.format_code):
                self.x_dml_chart_values.format_code = ChartNumberFormat.DefaultTimeFormatCode

            if axis is not None:
                # Need to set the Automatic category type, not Time, otherwise MS Word does not display data.
                axis.category_type = AxisCategoryType.Automatic

                # Do not change current format if it is already DateTime.
                if not dmlchartformatcodevalidator.is_time_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.DefaultTimeFormatCode

        else:
            pass

    def adjust_y_format_codes(self, yValueType: ChartYValueType) -> None:
        chart = self.chart
        chart2d = chart if isinstance(chart, IDmlChart2D) else None
        axis = chart2d.ax_y if chart2d is not None else None

        if yValueType == ChartYValueType.Double:
            # Do not change current format if it is already numeric.
            if dmlchartformatcodevalidator.is_date_format(self.y_dml_chart_values.format_code):
                self.y_dml_chart_values.format_code = ChartNumberFormat.GeneralFormatCode

            if (self._ChartSeriesDataProvider__series.has_data_labels
                    and self.data_labels.show_value
                    and dmlchartformatcodevalidator.is_date_format(self.data_labels.number_format.format_code)):
                self.data_labels.number_format.format_code = ChartNumberFormat.GeneralFormatCode

            if axis is not None:
                self.set_automatic_axis_category_type(axis)

                # Do not change current format if it is already numeric.
                if dmlchartformatcodevalidator.is_date_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.GeneralFormatCode

        elif yValueType == ChartYValueType.DateTime:
            # Do not change current format if it is already DateTime.
            if not self.is_date_time_format(self.y_dml_chart_values.format_code):
                self.y_dml_chart_values.format_code = ChartNumberFormat.DefaultDateFormatCode

            if (self._ChartSeriesDataProvider__series.has_data_labels
                    and self.data_labels.show_value
                    and not self.is_date_time_format(self.data_labels.number_format.format_code)):
                self.data_labels.number_format.format_code = ChartNumberFormat.DefaultDateFormatCode

            if axis is not None and not self.chart.is_percent_stacked:
                axis.category_type = AxisCategoryType.Time

                # Do not change current format if it is already DateTime.
                if not self.is_date_time_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.DefaultDateFormatCode

        elif yValueType == ChartYValueType.Time:
            # Do not change current format if it is already Time.
            if not dmlchartformatcodevalidator.is_time_format(self.y_dml_chart_values.format_code):
                self.y_dml_chart_values.format_code = ChartNumberFormat.DefaultTimeFormatCode

            if (self._ChartSeriesDataProvider__series.has_data_labels
                    and self.data_labels.show_value
                    and not dmlchartformatcodevalidator.is_time_format(self.data_labels.number_format.format_code)):
                self.data_labels.number_format.format_code = ChartNumberFormat.DefaultTimeFormatCode

            if axis is not None and not self.chart.is_percent_stacked:
                # Need to set the Automatic category type, not Time, otherwise MS Word does not display data.
                axis.category_type = AxisCategoryType.Automatic

                # Do not change current format if it is already Time.
                if not dmlchartformatcodevalidator.is_time_format(axis.number_format.format_code):
                    axis.number_format.format_code = ChartNumberFormat.DefaultTimeFormatCode

        else:
            pass

    @property
    def bubble_size_format_code(self) -> str:
        if self.is_bubble_size_supported and stringutil.has_chars(self.bubble_size_dml_chart_values.format_code):
            return self.bubble_size_dml_chart_values.format_code
        return ''

    @bubble_size_format_code.setter
    def bubble_size_format_code(self, value: str) -> None:
        if not self.is_bubble_size_supported:
            raise InvalidOperationException("Bubble sizes are not supported by this series type.")

        self.bubble_size_dml_chart_values.format_code = value

    @staticmethod
    def get_x_value_type(formatCode: str) -> ChartXValueType:
        is_date_time = (stringutil.has_chars(formatCode)
                        and dmlchartformatcodevalidator.is_date_format(formatCode))

        if not is_date_time:
            return ChartXValueType.Double

        if dmlchartformatcodevalidator.is_time_format(formatCode):
            return ChartXValueType.Time
        return ChartXValueType.DateTime

    @staticmethod
    def get_y_value_type(formatCode: str) -> ChartYValueType:
        is_date_time = (stringutil.has_chars(formatCode)
                        and dmlchartformatcodevalidator.is_date_format(formatCode))

        if not is_date_time:
            return ChartYValueType.Double

        if dmlchartformatcodevalidator.is_time_format(formatCode):
            return ChartYValueType.Time
        return ChartYValueType.DateTime

    @staticmethod
    def is_date_time_format(formatCode: str) -> bool:
        return (dmlchartformatcodevalidator.is_date_format(formatCode)
                and not dmlchartformatcodevalidator.is_time_format(formatCode))

    @staticmethod
    def is_numeric_format(formatCode: str) -> bool:
        # Let's just check that the format is not a date or time.
        return (stringutil.has_chars(formatCode)
                and not dmlchartformatcodevalidator.is_date_format(formatCode))

    @staticmethod
    def set_automatic_axis_category_type(axis: ChartAxis) -> None:
        # Set using attributes because ChartAxis.CategoryType.set does not change IsDateCategoryAxis when
        # specifying the AxisCategoryType.Automatic value.
        axis.chart_axis_pr.set_property(DmlChartAxisAttrs.IsAutoCategoryType, True)
        axis.chart_axis_pr.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, False)

    @property
    def x_format_code(self) -> str:
        if self.is_x_value_supported and stringutil.has_chars(self.x_dml_chart_values.format_code):
            return self.x_dml_chart_values.format_code
        return ''

    @x_format_code.setter
    def x_format_code(self, value: str) -> None:
        if not self.is_x_value_supported:
            raise InvalidOperationException("X values are not supported by this series type.")

        # Let's disallow setting format code for string values in a Word 2016 chart because it may cause
        # error when opening the document in MS Word.
        value_type = self.x_value_type
        is_string_data = value_type in (ChartXValueType.String, ChartXValueType.Multilevel)
        if self.is_chart_ex_chart and is_string_data:
            raise InvalidOperationException(
                "Format code cannot be specified for string X values in Word 2016 charts.")

        self.x_dml_chart_values.format_code = value

    @property
    def x_value_type(self) -> ChartXValueType:
        from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider import ChartSeriesDataProvider

        if self.x_dml_chart_values is None:
            return ChartXValueType.Double  # Just return some value, it should not be used.

        dml_value_type = self.x_dml_chart_values.value_type

        if dml_value_type == DmlChartValueType.None_:
            return ChartXValueType.Double  # Just return some value, it should not be used.
        elif dml_value_type == DmlChartValueType.String:
            return ChartXValueType.String
        elif dml_value_type == DmlChartValueType.MultiLvlString:
            if (not self.is_chart_ex_chart
                    or (self.layout_type == SeriesLayout.Treemap or self.layout_type == SeriesLayout.Sunburst)):
                return ChartXValueType.Multilevel
            return ChartXValueType.String
        elif dml_value_type in (DmlChartValueType.Numeric, DmlChartValueType.MultiLvlNumeric):

            format_code = ChartSeriesDataProvider.get_format_code(self._ChartSeriesDataProvider__series.x)

            return self.get_x_value_type(format_code)
        else:
            return ChartXValueType.Double

    @x_value_type.setter
    def x_value_type(self, value: ChartXValueType) -> None:
        if self.x_value_type == value:
            return

        if not self.is_x_value_supported:
            raise InvalidOperationException("X values are not supported by this series type.")

        if not self.is_x_value_type_supported(value):
            raise InvalidOperationException("The series cannot contain an X value of this type.")


        if self.x_dml_chart_values.has_non_empty_values:
            # This exception is generated when ChartXValue is set/inserted to ChartXValueCollection.
            raise InvalidOperationException(
                "The value must be of the same type as the existing items in the collection.")

        if value in (ChartXValueType.String, ChartXValueType.Multilevel):
            if self.is_chart_ex_chart or value == ChartXValueType.Multilevel:
                self.x_dml_chart_values.value_type = DmlChartValueType.MultiLvlString
            else:
                self.x_dml_chart_values.value_type = DmlChartValueType.String
        else:
            if self.is_chart_ex_chart:
                self.x_dml_chart_values.value_type = DmlChartValueType.MultiLvlNumeric
            else:
                self.x_dml_chart_values.value_type = DmlChartValueType.Numeric

        self.adjust_x_format_codes(value)

    @property
    def y_format_code(self) -> str:
        if self.is_y_value_supported and stringutil.has_chars(self.y_dml_chart_values.format_code):
            return self.y_dml_chart_values.format_code
        return ''

    @y_format_code.setter
    def y_format_code(self, value: str) -> None:
        if not self.is_y_value_supported:
            raise InvalidOperationException("Y values are not supported by this series type.")

        self.y_dml_chart_values.format_code = value

    @property
    def y_value_type(self) -> ChartYValueType:
        from aspose.words_foss.model.drawing.charts.core.chartseriesdataprovider import ChartSeriesDataProvider

        if self.y_dml_chart_values is None:
            return ChartYValueType.Double

        dml_value_type = self.y_dml_chart_values.value_type
        if dml_value_type != DmlChartValueType.Numeric and dml_value_type != DmlChartValueType.MultiLvlNumeric:
            return ChartYValueType.Double

        format_code = ChartSeriesDataProvider.get_format_code(self._ChartSeriesDataProvider__series.y)
        return self.get_y_value_type(format_code)

    @y_value_type.setter
    def y_value_type(self, value: ChartYValueType) -> None:
        if self.y_value_type == value:
            return

        if not self.is_y_value_supported:
            raise InvalidOperationException("Y values are not supported by this series type.")


        if self.y_dml_chart_values.has_non_empty_values:
            # This exception is generated when ChartYValue is set/inserted to ChartYValueCollection.
            raise InvalidOperationException(
                "The value must be of the same type as the existing items in the collection.")

        if self.is_chart_ex_chart:
            self.y_dml_chart_values.value_type = DmlChartValueType.MultiLvlNumeric
        else:
            self.y_dml_chart_values.value_type = DmlChartValueType.Numeric

        self.adjust_y_format_codes(value)