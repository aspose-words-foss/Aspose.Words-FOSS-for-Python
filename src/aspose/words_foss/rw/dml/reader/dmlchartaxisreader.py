from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.axiscategorytype import AxisCategoryType
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines import DmlChartGridlines
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids import DmlTextBodyPropertiesDefaultsIds
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    AxisCategoryType = _lazy_import(globals(), 'AxisCategoryType', 'aspose.words_foss.model.drawing.charts.axiscategorytype', 'AxisCategoryType')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    ChartAxis = _lazy_import(globals(), 'ChartAxis', 'aspose.words_foss.model.drawing.charts.chartaxis', 'ChartAxis')
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartGridlines = _lazy_import(globals(), 'DmlChartGridlines', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines', 'DmlChartGridlines')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextBodyPropertiesDefaultsIds = _lazy_import(globals(), 'DmlTextBodyPropertiesDefaultsIds', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids', 'DmlTextBodyPropertiesDefaultsIds')


class DmlChartAxisReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def get_axis_type(tagName: str) -> ChartAxisType:
        if tagName == "catAx" or tagName == "dateAx":
            return ChartAxisType.Category
        if tagName == "serAx":
            return ChartAxisType.Series
        if tagName == "valAx":
            return ChartAxisType.Value
        if tagName == "axis":  # axis element of 2.24.3.64 CT_PlotArea [MS-ODRAWXML]
            # Type is defined by catScaling/valScaling element; return Value for now.
            return ChartAxisType.Value
        raise ArgumentException("Unexpected axis type.")

    @staticmethod
    def read(reader: DocxDocumentReaderBase, dmlChart: DmlChart, isChartEx: bool) -> ChartAxis:
        from aspose.words_foss.rw.dml import dmlchartsenum
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        chart_axis_reader = DmlChartAxisReader(reader)
        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name
        axis_type = DmlChartAxisReader.get_axis_type(tag_name)

        axis = ChartAxis(axis_type, dmlChart, reader.document, isChartEx)

        if axis.is_category:
            axis.chart_axis_pr.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, tag_name == "dateAx")

        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            # Read attributes of the 2.24.3.3 CT_Axis complex type [MS-ODRAWXML].
            while xml_reader.move_to_next_attribute():
                attr_name = xml_reader.local_name
                if attr_name == "id":
                    axis.ax_id = xml_reader.value_as_int
                    axis.direction = dmlChart.add_ax_id(axis.ax_id)
                elif attr_name == "hidden":
                    axis.set_hidden_internal(xml_reader.value_as_bool)
                else:
                    DmlReaderBase.warn_unexpected(xml_reader)

            # If the tickLabels element of the 2.24.3.3 CT_Axis type does not exist, labels are not shown.
            axis.are_tick_labels_visible = False

        xml_reader.move_to_element()
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "axId":
                axis.ax_id = xml_reader.read_int_attribute(0)
            elif name == "catScaling":  # 2.24.3.8 CT_CategoryAxisScaling [MS-ODRAWXML]
                axis.set_type(ChartAxisType.Category)
                DmlChartComplexTypesReader.read_category_scaling(xml_reader, axis.scaling)
            elif name == "valScaling":  # 2.24.3.82 CT_ValueAxisScaling [MS-ODRAWXML]
                axis.set_type(ChartAxisType.Value)
                DmlChartComplexTypesReader.read_value_scaling(xml_reader, axis)
            elif name == "scaling":
                DmlChartComplexTypesReader.read_chart_scaling(reader, axis.scaling)
            elif name == "delete":
                axis.set_hidden_internal(xml_reader.read_bool_attribute(True))
            elif name == "axPos":
                axis.ax_pos = dmlchartsenum.dml_to_axis_position(xml_reader.read_attribute(""))
            elif name == "majorGridlines":
                axis.major_gridlines = chart_axis_reader.read_grid_lines("majorGridlines")
            elif name == "minorGridlines":
                axis.minor_gridlines = chart_axis_reader.read_grid_lines("minorGridlines")
            elif name == "title":
                axis.title_internal = DmlChartComplexTypesReader.read_chart_title(axis, reader)
            elif name == "numFmt":
                axis.num_fmt = DmlChartComplexTypesReader.read_chart_num_format(xml_reader)
            elif name == "majorTickMark":
                axis.major_tick_mark = dmlchartsenum.dml_to_tick_mark(xml_reader.read_attribute(""))
            elif name == "minorTickMark":
                axis.minor_tick_mark = dmlchartsenum.dml_to_tick_mark(xml_reader.read_attribute(""))
            elif name == "majorTickMarks":
                DmlChartComplexTypesReader.read_tick_marks(
                    reader, axis.chart_axis_pr,
                    DmlChartAxisAttrs.MajorTickMark, DmlChartAxisAttrs.MajorTickMarkExtensions)
            elif name == "minorTickMarks":
                DmlChartComplexTypesReader.read_tick_marks(
                    reader, axis.chart_axis_pr,
                    DmlChartAxisAttrs.MinorTickMark, DmlChartAxisAttrs.MinorTickMarkExtensions)
            elif name == "tickLabels":  # of 2.24.3.80 CT_TickLabels type [MS-ODRAWXML]
                axis.are_tick_labels_visible = True
                DmlChartAxisReader.read_tick_labels(reader, axis)
            elif name == "tickLblPos":
                axis.tick_labels.position = dmlchartsenum.dml_to_tick_label_position(
                    xml_reader.read_attribute(""))
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, axis.sp_pr)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, axis.tx_pr)
            elif name == "crossAx":
                axis.cross_ax = xml_reader.read_int_attribute(0)
            elif name == "crosses":
                axis.crosses = dmlchartsenum.dml_to_crosses(xml_reader.read_attribute(""))
            elif name == "crossesAt":
                axis.crosses_at = xml_reader.read_double_attribute(0.0)
                axis.crosses = AxisCrosses.Custom
            elif name == "crossBetween":
                axis.cross_between = dmlchartsenum.dml_to_cross_between(xml_reader.read_attribute(""))
            elif name == "majorUnit":
                axis.major_unit_pr.value = xml_reader.read_double_attribute(1.0)  # set without checking value
            elif name == "minorUnit":
                axis.minor_unit_pr.value = xml_reader.read_double_attribute(0.5)  # set without checking value
            elif name == "dispUnits" or name == "units":  # 2.24.3.5 CT_AxisUnits [MS-ODRAWXML]
                axis.set_display_unit(DmlChartComplexTypesReader.read_chart_display_units(axis, reader))
            elif name == "auto":
                if xml_reader.read_bool_attribute(True):
                    axis.category_type = AxisCategoryType.Automatic
            elif name == "lblAlgn":
                axis.lbl_algn = dmlchartsenum.dml_to_label_alignment(xml_reader.read_attribute(""))
            elif name == "lblOffset":
                # Use SetProperty to not check input value.
                axis.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLabelOffset,
                                                xml_reader.read_int_attribute(100))
            elif name == "tickLblSkip":
                # Use SetProperty to not check input value.
                axis.chart_axis_pr.set_property(DmlChartAxisAttrs.TickLabelSpacing,
                                                xml_reader.read_int_attribute(1))
                axis.tick_labels.is_auto_spacing = False
            elif name == "tickMarkSkip":
                # Use SetProperty to not check input value.
                axis.chart_axis_pr.set_property(DmlChartAxisAttrs.TickMarkSpacing,
                                                xml_reader.read_int_attribute(1))
            elif name == "noMultiLvlLbl":
                axis.no_multi_lvl_lbl = xml_reader.read_bool_attribute(True)
            elif name == "baseTimeUnit":
                axis.base_time_unit = dmlchartsenum.dml_to_time_unit(xml_reader.read_attribute(""))
            elif name == "majorTimeUnit":
                axis.major_unit_scale = dmlchartsenum.dml_to_time_unit(xml_reader.read_attribute(""))
            elif name == "minorTimeUnit":
                axis.minor_unit_scale = dmlchartsenum.dml_to_time_unit(xml_reader.read_attribute(""))
            elif name == "extLst":
                axis.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        DmlChartAxisReader.set_default_title_rotation(axis)
        DmlChartAxisReader.validate_label_rotation(axis)

        return axis

    def read_grid_lines(self, tagName: str) -> DmlChartGridlines:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        gridlines = DmlChartGridlines()

        while self.__document_reader.xml_reader.read_child(tagName):
            name = self.__document_reader.xml_reader.local_name
            if name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(self.__document_reader, gridlines.sp_pr)
            elif name == "extLst":  # in 2.24.3.52 CT_Gridlines type [MS-ODRAWXML]
                gridlines.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__document_reader.xml_reader)

        return gridlines

    @staticmethod
    def read_tick_labels(reader: DocxDocumentReaderBase, axis: ChartAxis) -> None:
        xml_reader = reader.xml_reader

        # Read children
        while xml_reader.read_child("tickLabels"):
            if xml_reader.local_name == "extLst":
                axis.tick_label_extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def set_default_title_rotation(axis: ChartAxis) -> None:
        parent_body_pr = DmlTextBodyProperties()
        if axis.is_vertical:
            parent_body_pr.rotation = DmlAngle.from_degrees(-90.0)

        if axis.title_internal is not None:
            axis.title_internal.tx_pr.body_pr.set_parent_properties(parent_body_pr)

        if axis.display_unit.label is not None:
            axis.display_unit.label.tx_pr.body_pr.set_parent_properties(parent_body_pr)

    @staticmethod
    def validate_label_rotation(axis: ChartAxis) -> None:
        if mathutil.are_equal(axis.tx_pr.body_pr.rotation.value_in_degrees, -1000.0):
            axis.tx_pr.body_pr.remove(DmlTextBodyPropertiesDefaultsIds.Rotation)
            axis.tx_pr.body_pr.has_default_rotation = True