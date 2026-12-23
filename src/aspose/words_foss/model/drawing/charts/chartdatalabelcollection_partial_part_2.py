from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core import chartshapetypeutil
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
    from aspose.words_foss.model.drawing.charts.chartdatalabelposition import ChartDataLabelPosition
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties import DmlChartShapeProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from dotnet.exceptions import InvalidOperationException
else:
    chartshapetypeutil = _lazy_import(globals(), 'chartshapetypeutil', 'aspose.words_foss.model.drawing.charts.core', 'chartshapetypeutil')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')
    ChartDataLabelPosition = _lazy_import(globals(), 'ChartDataLabelPosition', 'aspose.words_foss.model.drawing.charts.chartdatalabelposition', 'ChartDataLabelPosition')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartDataLabelPr = _lazy_import(globals(), 'DmlChartDataLabelPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr', 'DmlChartDataLabelPr')
    DmlChartNumFormat = _lazy_import(globals(), 'DmlChartNumFormat', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat', 'DmlChartNumFormat')
    DmlChartShapeProperties = _lazy_import(globals(), 'DmlChartShapeProperties', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties', 'DmlChartShapeProperties')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    DmlGeometry = _lazy_import(globals(), 'DmlGeometry', 'aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry', 'DmlGeometry')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel


class ChartDataLabelCollection_partial_part_2:
    def clear_format(self) -> None:
        # Let's keep currently stored label objects.
        for label in self.materialized_data_labels:
            label.clear_format()

    def collapse_properties_expanded_for_saving(self, label: ChartDataLabel) -> None:
        if not label.has_non_default_formatting:
            return

        # When the ShowDataLabelsRange property is set in a label or in a collection, MS Word writes
        # label(s) with ShowXXX and Tx properties included in output XML file even if the properties
        # have default values only.
        need_collapse = self.show_data_labels_range or label.show_data_labels_range
        if not need_collapse:
            return

        from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection

        label.label_pr.collapse_parent_properties(
            ChartDataLabelCollection._ChartDataLabelCollection__non_inherited_properties
        )
        if label.show_data_labels_range == self.show_data_labels_range:
            label.label_pr.remove_extension_property(DmlChartDataLabelAttrs.ShowDataLabelsRange)

    def expand_non_inherited_parent_properties(self, labelPr: DmlChartDataLabelPr) -> None:
        from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection

        # These properties are always not inherited.
        labelPr.expand_parent_properties(
            ChartDataLabelCollection._ChartDataLabelCollection__non_inherited_properties
        )

        num_fmt = labelPr.get_direct_property(DmlChartDataLabelAttrs.NumFmt)
        tx_pr = labelPr.get_direct_property(DmlChartDataLabelAttrs.TxPr)
        sp_pr = labelPr.get_direct_property(DmlChartDataLabelAttrs.SpPr)
        shape_pr = labelPr.get_extension_property(DmlChartDataLabelAttrs.ShapePr)

        # If any of these properties are defined: txPr, spPr, numFmt, they are not taken from the parent collection,
        # need to expand missing ones.
        # If ShapePr is defined but all the properties mentioned above are null, MS Word ignores it: need to
        # expand the properties.
        if num_fmt is not None or tx_pr is not None or sp_pr is not None or shape_pr is not None:
            labelPr.expand_parent_properties([
                DmlChartDataLabelAttrs.NumFmt,
                DmlChartDataLabelAttrs.TxPr,
                DmlChartDataLabelAttrs.SpPr,
            ])
            labelPr.expand_parent_extension_properties([DmlChartDataLabelAttrs.ShapePr])

            if num_fmt is not None:
                has_sp_pr_or_tx_pr = tx_pr is not None or sp_pr is not None

                # If a data label has either spPr or txPr element, and value is not defined, global default
                # (source-linked) is used: no need to write this value.
                # If a label has neither spPr nor txPr, it inherits number format from the parent collection:
                # can skip writing at this case too.
                if ((has_sp_pr_or_tx_pr and num_fmt.source_linked)
                        or (not has_sp_pr_or_tx_pr and num_fmt.equals(self.num_fmt))):
                    labelPr.remove_property(DmlChartDataLabelAttrs.NumFmt)

    def fix_property_inheritance(self, labelPr: DmlChartDataLabelPr) -> None:
        label_tx_pr = labelPr.get_direct_property(DmlChartDataLabelAttrs.TxPr)
        label_sp_pr = labelPr.get_direct_property(DmlChartDataLabelAttrs.SpPr)
        label_num_fmt = labelPr.get_direct_property(DmlChartDataLabelAttrs.NumFmt)

        # Return if none of the properties are defined.
        if label_tx_pr is None and label_sp_pr is None and label_num_fmt is None:
            # MS Word ignores ShapePr if no of these elements are defined.
            labelPr.remove_extension_property(DmlChartDataLabelAttrs.ShapePr)
            return

        # Set the default values to the missing properties.

        if label_tx_pr is None and self.label_pr.get_direct_property(DmlChartDataLabelAttrs.TxPr) is not None:
            labelPr.set_property(DmlChartDataLabelAttrs.TxPr, DmlChartTxPr())

        if label_sp_pr is None and self.label_pr.get_direct_property(DmlChartDataLabelAttrs.SpPr) is not None:
            labelPr.set_property(DmlChartDataLabelAttrs.SpPr, DmlChartSpPr())

        if label_num_fmt is None and self.label_pr.get_direct_property(DmlChartDataLabelAttrs.NumFmt) is not None:
            number_format = DmlChartNumFormat()
            number_format.source_linked = True
            labelPr.set_property(DmlChartDataLabelAttrs.NumFmt, number_format)

        # The similar is with ShapePr, but in difference, it does not affect the other properties.
        if self.shape_type != ChartShapeType.Default and labelPr.get_extension_property(
                DmlChartDataLabelAttrs.ShapePr) is None:
            labelPr.set_extension_property(DmlChartDataLabelAttrs.ShapePr, DmlChartShapeProperties())

    def generate_tx(self, label: ChartDataLabel) -> None:
        point_type = self._ChartDataLabelCollection__series.x.value_type
        is_category = (point_type == DmlChartValueType.String) or (point_type == DmlChartValueType.MultiLvlString)
        label.label_pr.generate_tx(is_category)

    def get_labels_to_write(self) -> list[ChartDataLabel]:
        from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection

        labels: list[ChartDataLabel] = []

        need_all_labels_explicitly = self.show_data_labels_range

        # Default values of ShowXXX properties depend on document version, so, they may be different from AW default
        # values: need to write the properties. And MS Word does the same.
        self.label_pr.expand_parent_properties(
            ChartDataLabelCollection._ChartDataLabelCollection__properties_with_version_dependent_defaults
        )

        if need_all_labels_explicitly:
            # Mimic MS Word in generating output XML.

            for label in self:
                cloned_label = label.clone()

                if cloned_label.show_data_labels_range:
                    # Make the ShowDataLabelsRange property to be explicitly defined.
                    cloned_label.show_data_labels_range = True

                    if self._ChartDataLabelCollection__series.has_data_labels_range_data:
                        self.generate_tx(cloned_label)

                self.expand_non_inherited_parent_properties(cloned_label.label_pr)

                if not label.has_non_default_formatting:
                    cloned_label.label_pr.set_extension_property(DmlChartDataLabelAttrs.XForSave, True)

                labels.append(cloned_label)
        else:
            for label in self.materialized_data_labels:
                if not label.has_non_default_formatting:
                    continue

                # Mimic MS Word in generating output XML.

                cloned_label = label.clone()

                if self._ChartDataLabelCollection__series.has_data_labels_range_data:
                    self.generate_tx(cloned_label)

                self.expand_non_inherited_parent_properties(cloned_label.label_pr)

                labels.append(cloned_label)

        return labels

    @property
    def has_non_default_formatting(self) -> bool:
        # If Series or Chart has tag "dLbls" the labels properties should be written.
        series = self._ChartDataLabelCollection__series
        chart = self._ChartDataLabelCollection__chart
        return (self._ChartDataLabelCollection__label_pr.has_non_default_formatting
                or (series is not None and series.has_data_labels)
                or (series is None and chart is not None
                    and chart.chart_pr.is_property_specified(DmlChartAttrs.DLbls)))

    def normalize_after_load(self) -> None:
        # When ShowDataLabelRange property is set, all attributes from gNonInheritedProperties are explicitly
        # written, we need collapse them.
        # Also XForSave attribute indicates that a label has default formatting and its properties were explicitly
        # filled for writing purposes only: need to clear format at this case.

        for label in self.materialized_data_labels:
            # When xForSave flag is set, it means that a label has default formatting, and it was saved to document
            # markup by MS Word for internal purposes only.
            if label.x_for_save:
                label.clear_format()
                continue

            self.fix_property_inheritance(label.label_pr)

            self.collapse_properties_expanded_for_saving(label)

    @property
    def position(self) -> ChartDataLabelPosition:
        position = ChartDataLabelPosition(
            self._ChartDataLabelCollection__label_pr.get_property(DmlChartDataLabelAttrs.DLblPos)
        )

        if position != DmlChartDataLabelPr.DefaultPosition:
            return position

        return dmlchartutil.get_data_label_default_position(self._ChartDataLabelCollection__series.series_type)

    @position.setter
    def position(self, value: ChartDataLabelPosition) -> None:
        if value == ChartDataLabelPosition(
                self._ChartDataLabelCollection__label_pr.get_property(DmlChartDataLabelAttrs.DLblPos)):
            return

        if not dmlchartutil.is_data_label_position_supported(self._ChartDataLabelCollection__series.series_type,
                                                                 value):
            raise InvalidOperationException(
                "This series type doesn't support setting the position of data labels.")

        self._ChartDataLabelCollection__label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, value)

    @property
    def shape_type(self) -> ChartShapeType:
        shape_pr = self._ChartDataLabelCollection__label_pr.get_property(DmlChartDataLabelAttrs.ShapePr)

        if shape_pr is not None and shape_pr.geometry is not None:
            return chartshapetypeutil.preset_geometry_to_chart_shape_type(shape_pr.geometry.preset_name)
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        if self.shape_type == value:
            return

        if value == ChartShapeType.Default:
            self._ChartDataLabelCollection__label_pr.remove_extension_property(DmlChartDataLabelAttrs.ShapePr)
            return

        shape_pr = self._ChartDataLabelCollection__label_pr.get_extension_property(DmlChartDataLabelAttrs.ShapePr)
        if shape_pr is None:
            shape_pr = DmlChartShapeProperties()
            self._ChartDataLabelCollection__label_pr.set_extension_property(DmlChartDataLabelAttrs.ShapePr, shape_pr)

        if shape_pr.geometry is None:
            shape_pr.geometry = DmlGeometry()

        shape_pr.geometry.preset_name = chartshapetypeutil.chart_shape_type_to_dml_preset_geom(value)

    @property
    def show_data_labels_range(self) -> bool:
        return bool(self._ChartDataLabelCollection__label_pr.get_property(DmlChartDataLabelAttrs.ShowDataLabelsRange))

    @show_data_labels_range.setter
    def show_data_labels_range(self, value: bool) -> None:
        self._ChartDataLabelCollection__label_pr.set_extension_property(
            DmlChartDataLabelAttrs.ShowDataLabelsRange, value)