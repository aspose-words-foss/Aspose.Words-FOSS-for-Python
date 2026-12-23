from __future__ import annotations
import datetime
from typing import overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import chartdatalabelfieldtype
    from aspose.words_foss.model.drawing.charts.core.complextypes import dmlchartformatcodecolors
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.text.dmltextfield import DmlTextField
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    chartdatalabelfieldtype = _lazy_import(globals(), 'chartdatalabelfieldtype', 'aspose.words_foss.model.drawing.charts.core', 'chartdatalabelfieldtype')
    dmlchartformatcodecolors = _lazy_import(globals(), 'dmlchartformatcodecolors', 'aspose.words_foss.model.drawing.charts.core.complextypes', 'dmlchartformatcodecolors')
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ChartSeries = _lazy_import(globals(), 'ChartSeries', 'aspose.words_foss.model.drawing.charts.chartseries', 'ChartSeries')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlTextField = _lazy_import(globals(), 'DmlTextField', 'aspose.words_foss.model.drawing.core.dml.text.dmltextfield', 'DmlTextField')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    IDmlChart2D = _lazy_import(globals(), 'IDmlChart2D', 'aspose.words_foss.model.drawing.charts.core.idmlchart2d', 'IDmlChart2D')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ChartDataLabel_partial_part_2:
    def add_text_to_data_label(self, labelBuilder: StringBuilder, addedText: str) -> None:
        self.append_separator(labelBuilder)
        labelBuilder.append(addedText)

    def append_separator(self, labelBuilder: StringBuilder) -> None:
        if labelBuilder.length != 0:
            labelBuilder.append(self.separator)
            labelBuilder.append(" ")

    def generate_data_label_text(self, series: ChartSeries) -> str:
        label_builder = StringBuilder()

        # WORDSNET-23624 Data labels range rendered first.
        if self.show_data_labels_range:
            self.add_text_to_data_label(
                label_builder,
                series.data_labels_range_data.get_value(self.series_element_index).string_value)

        if self.show_series_name:
            self.add_text_to_data_label(label_builder, series.name)

        use_current_series = self.chart.is_pie_chart or self.chart.is_scatter

        # The first series is used to load category data.
        # WORDSNET-21748 For a scatter chart use the current series (not the first series) to get correct data.
        if self.show_category_name:
            self.add_text_to_data_label(
                label_builder,
                self.get_category_name(series if use_current_series else self.chart.first_series))

        if self.show_value:
            self.add_text_to_data_label(label_builder, self.get_value(series))

        # Percents are rendered only for pie charts.
        if self.show_percentage and self.chart.is_pie_chart:
            self.add_text_to_data_label(label_builder, self.get_percentage(series))

        # Bubble size are rendered only for bubble charts.
        # WORDSNET-23851 The bubble size is rendered at the end of the label text.
        if self.show_bubble_size and self.chart.is_bubble_chart:
            self.add_text_to_data_label(
                label_builder,
                self.get_value(series.size.get_value(self.series_element_index)))

        return label_builder.to_string()

    def generate_item_text(self) -> str:
        # TODO: Implement a label index to value index translator so that this method can be used for Word 2016 charts.
        if self.chart.chart_type == DmlChartType.ChartExChart:
            return None

        self.series_element_index = self.index
        return self.generate_data_label_text(self._ChartDataLabel__series)

    def get_category_name(self, series: ChartSeries) -> str:
        if series is None:
            return ""

        x_values = series.x

        # WORDSNET-21690 The source x-values may be not specified. In this case return an empty string.
        if x_values.is_empty or mathutil.is_zero(x_values.values.value_count):
            return ""

        x_value = x_values.values[self.series_element_index]

        if DmlChartValue.is_null_or_na_n(x_value) or (x_value.string_value == DmlChartValue.NanStringValue):
            return ""

        num_val = x_value if isinstance(x_value, DmlChartNumValue) else None

        # If NumFmt is specified and not linked to the source - use the format code from the data label NumFmt,
        # otherwise, if format code is specified for the value - use the it, else - use the series format code.
        if self.is_num_fmt_used:
            format_code = self.num_fmt.format_code
        elif num_val is None or num_val.format_code is None:
            format_code = series.x.data.format_code
        else:
            format_code = num_val.format_code

        if num_val is None:
            return x_value.string_value

        if x_value.is_date:
            date_time = self.get_date(x_value)
            raise NotSupportedException("FOSS")

        return self.get_string_value(x_value, format_code)

    def get_date(self, dmlVal: DmlChartValue) -> datetime.datetime:
        base_date = dmlchartutil.get_date_from_double(dmlVal.value)

        if not isinstance(self.chart, IDmlChart2D):
            return base_date

        raise NotSupportedException("FOSS")

    @staticmethod
    def get_double_value(dmlVal: DmlChartValue) -> float:
        if dmlVal is None:
            return 0.0

        num_value = dmlVal if isinstance(dmlVal, DmlChartNumValue) else None
        # WORDSNET-22431 The display unit should be taken into account if the value type is "DmlChartNumValue".
        return num_value.display_unit_value if num_value is not None else dmlVal.value

    def get_percentage(self, series: ChartSeries) -> str:
        # MS Word shows whole numbers of percents, if a format code is not specified, so use "0%" format.
        num_fmt = self.num_fmt
        if (num_fmt is not None) and not dmlchartformatcodevalidator.is_general_format_code(num_fmt.format_code):
            format_code = num_fmt.format_code
        else:
            format_code = "0%"

        val = series.y.data.get_percent_value(self.series_element_index, format_code)
        return formatterpal.double_to_str(val, format_code)

    @staticmethod
    def get_string_value(dmlVal: DmlChartValue, formatCode: str) -> str:
        if dmlchartformatcodevalidator.is_general_format_code(formatCode):
            result = "" if dmlVal is None else dmlVal.string_value
        else:
            raise NotSupportedException("FOSS")

        # WORDSNET-24130 MS Word trims the spaces for data labels.
        result = result.strip()
        return result

    @overload
    def get_value(self, series: ChartSeries, /) -> str: ...
    @overload
    def get_value(self, dmlVal: DmlChartValue, /) -> str: ...
    def get_value(self, series: ChartSeries | DmlChartValue, /) -> str:
        if isinstance(series, ChartSeries):
            dml_val = series.y.data.get_original_value(self.series_element_index)
            series_format_code = series.y.values.format_code
            self.set_label_text_color(series_format_code, dml_val)

            return self.get_value(dml_val)

        dml_val = series

        # It seems when percents and values are shown in data label and format code is percents format code,
        # it is not used for values. See TestJira9191.
        if DmlChartValue.is_null_or_na_n(dml_val):
            return dml_val.string_value if dml_val.is_na_n else ""

        format_code = self.num_fmt.format_code if self.is_num_fmt_used else ""

        # WORDSNET-24288 The "ShowPercentage" is enough to ignore the specified format code.
        if self.show_percentage:
            format_code = None

        return self.get_string_value(dml_val, format_code)

    @property
    def is_num_fmt_used(self) -> bool:
        num_fmt = self.num_fmt
        return (num_fmt is not None) and not num_fmt.source_linked

    @property
    def is_tx_pr_specified(self) -> bool:
        return (
            (self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.TxPr) is not None)
            and self.is_parent_run_pr_used
        )

    @property
    def is_visible(self) -> bool:
        return (
            self.show_bubble_size
            or self.show_category_name
            or self.show_legend_key
            or self.show_percentage
            or self.show_series_name
            or self.show_value
            or self.show_data_labels_range
        )

    @property
    def num_fmt(self) -> DmlChartNumFormat:
        return self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.NumFmt)

    @num_fmt.setter
    def num_fmt(self, value: DmlChartNumFormat) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.NumFmt, value)

    @property
    def num_fmt_i_number_format_provider(self) -> DmlChartNumFormat:
        return self.num_fmt

    @num_fmt_i_number_format_provider.setter
    def num_fmt_i_number_format_provider(self, value: DmlChartNumFormat) -> None:
        self.num_fmt = value

    @property
    def separator(self) -> str:
        return self._ChartDataLabel__label_pr.get_separator(self.chart.is_pie_chart)

    @separator.setter
    def separator(self, value: str) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.Separator, value)

    def set_label_text_color(self, seriesFormatCode: str, dmlVal: DmlChartValue) -> None:
        num_val = dmlVal if isinstance(dmlVal, DmlChartNumValue) else None

        if num_val is None:
            return

        if self.is_num_fmt_used:
            source_format_code = self.num_fmt.source_format_code
        elif num_val.source_format_code is None:
            source_format_code = seriesFormatCode
        else:
            source_format_code = num_val.format_code

        if dmlchartformatcodevalidator.is_general_format_code(source_format_code):
            return

        color = dmlchartformatcodecolors.get_value_color(dmlVal.value, source_format_code)

        if color.is_empty:
            return

        # mLabelPr should not be changed. Clone TxPr.
        if self.is_tx_pr_specified:
            self._ChartDataLabel__tx_pr = self.tx_pr.clone()

        self.tx_pr.run_pr.fill = DmlSolidFill(DmlColor.create_from_dr_color(color))

    @property
    def show_bubble_size(self) -> bool:
        return self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.ShowBubbleSize)

    @show_bubble_size.setter
    def show_bubble_size(self, value: bool) -> None:
        if self.chart.is_bubble_chart:
            self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.ShowBubbleSize, value)
        else:
            self.chart.warn(
                WarningType.MinorFormattingLoss,
                "ShowBubbleSize is not supported by this type of chart, value will not be set.")

    @property
    def show_category_name(self) -> bool:
        return self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.ShowCatName)

    @show_category_name.setter
    def show_category_name(self, value: bool) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.ShowCatName, value)

    @property
    def show_legend_key(self) -> bool:
        return self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.ShowLegendKey)

    @show_legend_key.setter
    def show_legend_key(self, value: bool) -> None:
        self._ChartDataLabel__label_pr.set_property(DmlChartDataLabelAttrs.ShowLegendKey, value)

    @property
    def tx_pr(self) -> DmlChartTxPr:
        # WORDSNET-16609 Strange behavior of MS Word. If SpPr is not set directly or is empty,
        # or Tx is not set directly, the TxPr must be set by default (must not be inherited).
        if self._ChartDataLabel__tx_pr is None:
            self._ChartDataLabel__tx_pr = (
                self._ChartDataLabel__label_pr.get_property(DmlChartDataLabelAttrs.TxPr)
                if self.is_tx_pr_specified
                else DmlChartTxPr()
            )

        return self._ChartDataLabel__tx_pr

    def update_fields(self, tx: DmlChartTx, series: ChartSeries) -> None:
        if (tx is None) or (tx.rich_text is None) or (series is None):
            return

        for paragraph in tx.rich_text.paragraphs:
            for element in paragraph.elements:
                field = element if isinstance(element, DmlTextField) else None
                if field is None:
                    continue

                field_type = field.type_

                # Cases are checked in the order of the C# switch.
                if field_type == chartdatalabelfieldtype.CellRange:
                    field.text = series.data_labels_range_data.get_value(self.series_element_index).string_value
                elif field_type in (chartdatalabelfieldtype.Value, chartdatalabelfieldtype.YValue):
                    # WORDSNET-15672 Update [VALUE] field.
                    # WORDSNET-23267 Update [Y VALUE] field.
                    field.text = self.get_value(series)
                elif field_type in (chartdatalabelfieldtype.CategoryName, chartdatalabelfieldtype.XValue):
                    # WORDSNET-16609 Update [CATEGORYNAME], [SERIESNAME], [PERCENTAGE] fields.
                    # WORDSNET-25342 Update [XVALUE] field. Rendering x-value of data point.
                    field.text = self.get_category_name(series)
                elif field_type == chartdatalabelfieldtype.SeriesName:
                    field.text = series.name
                elif field_type == chartdatalabelfieldtype.Percentage:
                    field.text = self.get_percentage(series)
                elif field_type == chartdatalabelfieldtype.BubbleSize:
                    # WORDSNET-23851 Update [BUBBLE SIZE] field.
                    field.text = self.get_value(series.size.get_value(self.series_element_index))
                else:
                    # Do nothing for default.
                    pass

    def update_text(self, series: ChartSeries) -> None:
        # Generate Tx if current data label does not have it.
        if self.tx is None:
            raise NotSupportedException("FOSS")
        else:
            self.update_fields(self.tx, series)