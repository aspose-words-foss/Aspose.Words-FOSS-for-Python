from __future__ import annotations
import math
import uuid

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.charts.axisbound import AxisBound
    from aspose.words_foss.model.drawing.charts.axisdisplayunit import AxisDisplayUnit
    from aspose.words_foss.model.drawing.charts.axisscaling import AxisScaling
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartdatapoint import ChartDataPoint
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdisplayunitslabel import DmlChartDisplayUnitsLabel
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpictureoptions import DmlChartPictureOptions
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition import SidePosition
else:
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    AxisBound = _lazy_import(globals(), 'AxisBound', 'aspose.words_foss.model.drawing.charts.axisbound', 'AxisBound')
    AxisDisplayUnit = _lazy_import(globals(), 'AxisDisplayUnit', 'aspose.words_foss.model.drawing.charts.axisdisplayunit', 'AxisDisplayUnit')
    ChartDataPoint = _lazy_import(globals(), 'ChartDataPoint', 'aspose.words_foss.model.drawing.charts.chartdatapoint', 'ChartDataPoint')
    ChartMarker = _lazy_import(globals(), 'ChartMarker', 'aspose.words_foss.model.drawing.charts.chartmarker', 'ChartMarker')
    DmlChartDataPointAttr = _lazy_import(globals(), 'DmlChartDataPointAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr', 'DmlChartDataPointAttr')
    DmlChartDisplayUnitsLabel = _lazy_import(globals(), 'DmlChartDisplayUnitsLabel', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdisplayunitslabel', 'DmlChartDisplayUnitsLabel')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartPictureOptions = _lazy_import(globals(), 'DmlChartPictureOptions', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpictureoptions', 'DmlChartPictureOptions')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTitle = _lazy_import(globals(), 'DmlChartTitle', 'aspose.words_foss.model.drawing.charts.core.dmlcharttitle', 'DmlChartTitle')
    SidePosition = _lazy_import(globals(), 'SidePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition', 'SidePosition')


class DmlChartComplexTypesReader_partial_part_4:

    @staticmethod
    def read_axis_bound(reader: NrxXmlReader) -> AxisBound:
        if reader.value == "auto":
            return AxisBound.Auto
        else:
            return AxisBound(formatterpal.try_parse_double_invariant(reader.value))

    @staticmethod
    def read_category_scaling(reader: NrxXmlReader, scaling: AxisScaling) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        while reader.move_to_next_attribute():
            if reader.local_name == "gapWidth":
                DmlChartComplexTypesReader.read_double_or_automatic(reader, scaling.gap_width)
            else:
                DmlReaderBase.warn_unexpected(reader)

        reader.move_to_element()

    @staticmethod
    def read_chart_data_point(reader: DocxDocumentReaderBase, chart: DmlChart) -> ChartDataPoint:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        data_point = ChartDataPoint(chart)
        tag_name = xml_reader.local_name

        # the two-argument overload is the one AnyXmlReader declares
        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            data_point.point_pr.set_property(
                DmlChartDataPointAttr.Index, AnyXmlReader.read_int_attribute(xml_reader, "idx", 0))

        # Read children
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "bubble3D":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Bubble3D, xml_reader.read_bool_attribute(True))
            elif name == "explosion":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Explosion, xml_reader.read_int_attribute(0))
            elif name == "idx":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Index, xml_reader.read_int_attribute(0))
            elif name == "invertIfNegative":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.InvertIfNegative, xml_reader.read_bool_attribute(True))
            elif name == "marker":
                marker = ChartMarker(chart)
                DmlChartComplexTypesReader_partial_part_4.read_chart_marker(reader, marker)
                data_point.point_pr.set_property(DmlChartDataPointAttr.Marker, marker)
            elif name == "pictureOptions":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.PictureOptions,
                    DmlChartComplexTypesReader_partial_part_4.read_chart_picture_options(xml_reader))
            elif name == "spPr":
                sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, sp_pr)
                data_point.point_pr.set_property(DmlChartDataPointAttr.SpPr, sp_pr)
            elif name == "extLst":
                data_point.point_pr.set_property(
                    DmlChartDataPointAttr.Extensions, DmlExtensionListReader.read(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return data_point

    @staticmethod
    def read_chart_display_units(
            chartTitleHolder: IDmlChartTitleHolder, reader: DocxDocumentReaderBase) -> AxisDisplayUnit:
        xml_reader = reader.xml_reader
        display_units = AxisDisplayUnit()
        tag_name = xml_reader.local_name
        is_empty = True
        is_chart_ex = (
            xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False))

        if is_chart_ex:
            # the two-argument overload is the one AnyXmlReader declares
            units = AnyXmlReader.read_attribute(xml_reader, "unit", "")
            if stringutil.has_chars(units):
                display_units.unit = dmlchartsenum.dml_to_built_in_unit(units)
                is_empty = False

        # Read children
        while xml_reader.read_child(tag_name):
            is_empty = False

            name = xml_reader.local_name
            if name == "builtInUnit":
                display_units.unit = dmlchartsenum.dml_to_built_in_unit(
                    xml_reader.read_attribute("thousands"))
            elif name == "custUnit":
                display_units.custom_unit = xml_reader.read_double_attribute(0.0)
            elif name in ("dispUnitsLbl", "unitsLabel"):
                display_units.set_label(
                    DmlChartComplexTypesReader_partial_part_4.read_chart_display_units_label(
                        chartTitleHolder, reader))
            elif name == "extLst":
                display_units.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        # In case of empty 'dispUnits' element we return null since no processing of display units is required.
        return None if is_empty else display_units

    @staticmethod
    def read_chart_display_units_label(
            chartTitleHolder: IDmlChartTitleHolder, reader: DocxDocumentReaderBase) -> DmlChartDisplayUnitsLabel:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        label = DmlChartDisplayUnitsLabel(chartTitleHolder)
        tag_name = xml_reader.local_name

        # Read children
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "layout":
                label.layout = DmlChartComplexTypesReader.read_chart_layout(reader)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, label.sp_pr)
            elif name == "tx":
                label.tx = DmlChartComplexTypesReader.read_chart_tx(reader)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, label.tx_pr)
            elif name == "extLst":  # in 2.24.3.6 CT_AxisUnitsLabel complex type [MS-ODRAWXML]
                label.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return label

    @staticmethod
    def read_chart_marker(reader: DocxDocumentReaderBase, marker: ChartMarker) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        # Read children
        while xml_reader.read_child("marker"):
            name = xml_reader.local_name
            if name == "size":
                marker.marker_pr.set_property(DmlChartMarkerAttr.Size, xml_reader.read_int_attribute(7))
            elif name == "spPr":
                sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, sp_pr)
                marker.marker_pr.set_property(DmlChartMarkerAttr.SpPr, sp_pr)
            elif name == "symbol":
                marker.marker_pr.set_property(
                    DmlChartMarkerAttr.Symbol,
                    dmlchartsenum.dml_to_marker_style(xml_reader.read_attribute("none")))
            elif name == "extLst":
                marker.marker_pr.set_property(
                    DmlChartMarkerAttr.Extensions, DmlExtensionListReader.read(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_picture_options(reader: NrxXmlReader) -> DmlChartPictureOptions:
        picture_options = DmlChartPictureOptions()

        # Read children
        while reader.read_child("pictureOptions"):
            name = reader.local_name
            if name == "applyToEnd":
                picture_options.apply_to_end = reader.read_bool_attribute(True)
            elif name == "applyToFront":
                picture_options.apply_to_front = reader.read_bool_attribute(True)
            elif name == "applyToSides":
                picture_options.apply_to_sides = reader.read_bool_attribute(True)
            elif name == "pictureFormat":
                picture_options.picture_format = dmlchartsenum.dml_to_picture_format(
                    reader.read_attribute("stack"))
            elif name == "pictureStackUnit":
                picture_options.picture_stack_unit = reader.read_double_attribute(0.0)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

        return picture_options

    @staticmethod
    def read_chart_scaling(reader: DocxDocumentReaderBase, scaling: AxisScaling) -> None:
        xml_reader = reader.xml_reader

        # Read children
        while xml_reader.read_child("scaling"):
            name = xml_reader.local_name
            if name == "logBase":
                value = xml_reader.read_double_attribute(math.nan)
                if not math.isnan(value):
                    scaling.set_log_base_without_check(value)
            elif name == "max":
                scaling.maximum = AxisBound(xml_reader.read_double_attribute(0.0))
            elif name == "min":
                scaling.minimum = AxisBound(xml_reader.read_double_attribute(0.0))
            elif name == "orientation":
                scaling.orientation = dmlchartsenum.dml_to_axis_orientation(
                    xml_reader.read_attribute("minMax"))
            elif name == "extLst":
                scaling.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_title(chartTitleHolder: IDmlChartTitleHolder, reader: DocxDocumentReaderBase) -> DmlChartTitle:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        title = DmlChartTitle(chartTitleHolder)

        # Read attributes of the 2.24.3.12 CT_ChartTitle complex type [MS-ODRAWXML].
        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "pos":
                title.side_position = dmlchartsenum.dml_to_side_position(
                    xml_reader.value, SidePosition.Top)
            elif name == "align":
                title.position_alignment = dmlchartsenum.dml_to_position_alignment(xml_reader.value)
            elif name == "overlay":
                title.overlay = xml_reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        xml_reader.move_to_element()
        while xml_reader.read_child("title"):
            name = xml_reader.local_name
            if name == "layout":
                title.layout = DmlChartComplexTypesReader.read_chart_layout(reader)
            elif name == "overlay":
                title.overlay = xml_reader.read_bool_attribute(True)
            elif name == "spPr":
                title.sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, title.sp_pr)
            elif name == "tx":
                title.tx = DmlChartComplexTypesReader.read_chart_tx(reader)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, title.tx_pr)
            elif name == "extLst":
                title.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return title

    @staticmethod
    def read_unique_id_extension(reader: DocxDocumentReaderBase) -> str:
        xml_reader = reader.xml_reader

        unique_id = "00000000-0000-0000-0000-000000000000"

        while xml_reader.read_child("ext"):
            name = xml_reader.local_name
            if name == "uniqueId":
                # the two-argument overload is the one AnyXmlReader declares
                identifier = AnyXmlReader.read_attribute(xml_reader, "val", "")
                if identifier != "":
                    unique_id = str(uuid.UUID(identifier))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return unique_id

    @staticmethod
    def read_value_scaling(reader: NrxXmlReader, axis: ChartAxis) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "max":
                axis.scaling.maximum = DmlChartComplexTypesReader_partial_part_4.read_axis_bound(reader)
            elif name == "min":
                axis.scaling.minimum = DmlChartComplexTypesReader_partial_part_4.read_axis_bound(reader)
            elif name == "majorUnit":
                DmlChartComplexTypesReader.read_double_or_automatic(reader, axis.major_unit_pr)
            elif name == "minorUnit":
                DmlChartComplexTypesReader.read_double_or_automatic(reader, axis.minor_unit_pr)
            else:
                DmlReaderBase.warn_unexpected(reader)

        reader.move_to_element()