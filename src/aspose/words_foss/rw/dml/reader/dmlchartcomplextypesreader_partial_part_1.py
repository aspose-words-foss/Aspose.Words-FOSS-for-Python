from __future__ import annotations

from typing import TYPE_CHECKING


from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalevelproperties import DmlChartDataLevelProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformatoverride import DmlChartFormatOverride
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue import DmlChartMultiLvlNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue import DmlChartMultiLvlStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_parent_label_layout
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_quartile_method
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_region_label_layout
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_tick_mark
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr import DmlChartSeriesLayoutAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecolors import DmlChartValueColors
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlChartDataLevelProperties = _lazy_import(globals(), 'DmlChartDataLevelProperties', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalevelproperties', 'DmlChartDataLevelProperties')
    DmlChartFormatOverride = _lazy_import(globals(), 'DmlChartFormatOverride', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformatoverride', 'DmlChartFormatOverride')
    DmlChartMultiLvlNumValue = _lazy_import(globals(), 'DmlChartMultiLvlNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlnumvalue', 'DmlChartMultiLvlNumValue')
    DmlChartMultiLvlStrValue = _lazy_import(globals(), 'DmlChartMultiLvlStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue', 'DmlChartMultiLvlStrValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    dml_to_parent_label_layout = _lazy_import(globals(), 'dml_to_parent_label_layout', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_parent_label_layout')
    dml_to_quartile_method = _lazy_import(globals(), 'dml_to_quartile_method', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_quartile_method')
    dml_to_region_label_layout = _lazy_import(globals(), 'dml_to_region_label_layout', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_region_label_layout')
    dml_to_tick_mark = _lazy_import(globals(), 'dml_to_tick_mark', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_tick_mark')
    DmlChartSeriesLayoutAttr = _lazy_import(globals(), 'DmlChartSeriesLayoutAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutattr', 'DmlChartSeriesLayoutAttr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    DmlChartValueColors = _lazy_import(globals(), 'DmlChartValueColors', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecolors', 'DmlChartValueColors')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxispr import DmlChartAxisPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartserieslayoutpr import DmlChartSeriesLayoutPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


class DmlChartComplexTypesReader_partial_part_1:
    @staticmethod
    def read_chart_sp_pr(reader: DocxDocumentReaderBase, spPr: DmlChartSpPr) -> None:
        compliance = reader.compliance_info

        while reader.xml_reader.read_child("spPr"):
            name = reader.xml_reader.local_name
            if name in ("blipFill", "gradFill", "grpFill", "noFill", "pattFill", "solidFill"):
                spPr.fill = DmlFillReader.read(reader)
            elif name == "ln":
                spPr.outline = DmlOutlineReader.read(reader)
            elif name == "effectLst":
                spPr.effects = DmlShapeEffectReader.read_effects(reader, False, False)
            elif name == "effectDag":
                spPr.effects = DmlShapeEffectReader.read_effects(reader, False, True)
            elif name == "scene3d":
                spPr.scene_3_d_prop = DmlScene3DReader.read_scene_3_d_properties(reader, compliance)
            elif name == "sp3d":
                spPr.shape_3_d_prop = DmlScene3DReader.read_shape_3_d_properties(reader, compliance)
            elif name == "extLst":
                spPr.extensions = DmlExtensionListReader.read(reader)
            else:
                # According to the spec custGeom, prstGeom, scene3d, and xfrm are not supported in charts.
                # Other are not supported by our code, so ignore.
                DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)

    @staticmethod
    def read_chart_val_point(reader: NrxXmlReader, pointType: DmlChartValueType) -> DmlChartValue:
        idx = 0
        strValue = None
        formatCode = None
        isChartEx = reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False)

        # Read attributes.
        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "idx":
                idx = reader.value_as_int
            elif name == "formatCode":
                formatCode = reader.value
            else:
                DmlReaderBase.warn_unexpected(reader)

        reader.move_to_element()
        if isChartEx:
            strValue = reader.read_string()
        else:
            # Read children
            while reader.read_child("pt"):
                if reader.local_name == "v":
                    strValue = reader.read_string()
                else:
                    DmlReaderBase.warn_unexpected_and_ignore_element(reader)

        if pointType == DmlChartValueType.String:
            return DmlChartStrValue(idx, strValue)
        else:
            # If NaN value encountered, it will be removed later.
            val = formatterpal.try_parse_double_invariant(strValue)
            return DmlChartNumValue(idx, val, formatCode)

    @staticmethod
    def read_chart_values_cache(reader: DocxDocumentReaderBase, data: DmlChartValueCollection) -> None:
        xmlReader = reader.xml_reader

        tagName = xmlReader.local_name

        # Read children
        while xmlReader.read_child(tagName):
            name = xmlReader.local_name
            if name == "formatCode":
                data.format_code = xmlReader.read_string()
            elif name == "ptCount":
                data.value_count = xmlReader.read_int_attribute(0)
            elif name == "pt":
                data.add(DmlChartComplexTypesReader_partial_part_1.read_chart_val_point(xmlReader, data.value_type))
            elif name == "extLst":
                data.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        # Inherit format code for numeric values from data collection.
        if data.value_type == DmlChartValueType.Numeric:
            for value in data:
                numValue = value
                # WORDSNET-15228 Reset format code only if it is not specified explicitly.
                # See TestJira14993.
                if not stringutil.has_chars(numValue.format_code):
                    numValue.format_code = data.format_code

    @staticmethod
    def read_format_override(reader: DocxDocumentReaderBase) -> DmlChartFormatOverride:
        xmlReader = reader.xml_reader

        formatOverrid = DmlChartFormatOverride()
        formatOverrid.index = AnyXmlReader.read_int_attribute(xmlReader, "idx", 0)

        # Read children
        while xmlReader.read_child("fmtOvr"):
            name = xmlReader.local_name
            if name == "spPr":
                formatOverrid.sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader_partial_part_1.read_chart_sp_pr(reader, formatOverrid.sp_pr)
            elif name == "extLst":
                formatOverrid.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return formatOverrid

    @staticmethod
    def read_layout_properties(reader: DocxDocumentReaderBase, layoutPr: DmlChartSeriesLayoutPr) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xmlReader = reader.xml_reader

        # Read children
        while xmlReader.read_child("layoutPr"):
            name = xmlReader.local_name
            if name == "parentLabelLayout":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.ParentLabelLayout,
                    dml_to_parent_label_layout(xmlReader.read_attribute("")))
            elif name == "regionLabelLayout":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.RegionLabelLayout,
                    dml_to_region_label_layout(xmlReader.read_attribute("")))
            elif name == "visibility":
                DmlChartComplexTypesReader_partial_part_1.read_series_element_visibilities(xmlReader, layoutPr)
            elif name == "aggregation":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsAggregation, True)
            elif name == "binning":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.Binning,
                    DmlChartComplexTypesReader.read_binning(xmlReader))
            elif name == "statistics":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.QuartileMethod,
                    dml_to_quartile_method(AnyXmlReader.read_attribute(xmlReader, "quartileMethod", "")))
            elif name == "subtotals":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.Subtotals,
                    DmlChartComplexTypesReader.read_subtotals(xmlReader))
            elif name == "extLst":
                layoutPr.set_property(
                    DmlChartSeriesLayoutAttr.Extensions,
                    DmlExtensionListReader.read(reader))
            else:
                # "geography" and everything else is not supported.
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_level(reader: NrxXmlReader, data: DmlChartValueCollection, isNumeric: bool, levelIndex: int) -> None:
        if reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            # Read attributes of the CT_NumericLevel and CT_StringLevel complex types [MS-ODRAWXML].
            levelProperties = DmlChartDataLevelProperties()
            while reader.move_to_next_attribute():
                name = reader.local_name
                if name == "ptCount":
                    levelProperties.value_count = reader.value_as_int
                elif name == "formatCode":
                    levelProperties.format_code = reader.value
                elif name == "name":
                    levelProperties.name = reader.value
                else:
                    DmlReaderBase.warn_unexpected(reader)

            while len(data.level_properties) < levelIndex:
                data.add_level_properties(None)

            data.add_level_properties(levelProperties)

        reader.move_to_element()
        while reader.read_child("lvl"):
            if reader.local_name == "pt":
                val = DmlChartComplexTypesReader_partial_part_1.read_chart_val_point(
                    reader,
                    DmlChartValueType.Numeric if isNumeric else DmlChartValueType.String)
                multiLvlValue = data[val.index]

                if isNumeric:
                    if multiLvlValue is None:
                        multiLvlValue = DmlChartMultiLvlNumValue(val.index, data.level_properties)
                        data.add(multiLvlValue)

                    multiLvlValue.add_level_value(val.value, levelIndex)
                else:
                    if multiLvlValue is None:
                        multiLvlValue = DmlChartMultiLvlStrValue(val.index)
                        data.add(multiLvlValue)

                    multiLvlValue.add_level_value(val.string_value, levelIndex)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

    @staticmethod
    def read_series_element_visibilities(xmlReader: NrxXmlReader, layoutPr: DmlChartSeriesLayoutPr) -> None:
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "connectorLines":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsConnectorLinesVisible, xmlReader.value_as_bool)
            elif name == "meanLine":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsMeanLineVisible, xmlReader.value_as_bool)
            elif name == "meanMarker":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsMeanMarkerVisible, xmlReader.value_as_bool)
            elif name == "nonoutliers":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsNonOutliersVisible, xmlReader.value_as_bool)
            elif name == "outliers":
                layoutPr.set_property(DmlChartSeriesLayoutAttr.IsOutliersVisible, xmlReader.value_as_bool)
            else:
                DmlReaderBase.warn_unexpected(xmlReader)

        xmlReader.move_to_element()

    @staticmethod
    def read_tick_marks(reader: DocxDocumentReaderBase, axisPr: DmlChartAxisPr, typeAttribute: DmlChartAxisAttrs, extensionAttribute: DmlChartAxisAttrs) -> None:
        xmlReader = reader.xml_reader
        tagName = xmlReader.local_name

        axisPr.set_property(
            typeAttribute,
            dml_to_tick_mark(AnyXmlReader.read_attribute(xmlReader, "type", "")))

        # Read children
        while xmlReader.read_child(tagName):
            if xmlReader.local_name == "extLst":
                axisPr.set_property(extensionAttribute, DmlExtensionListReader.read(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_value_colors(reader: DocxDocumentReaderBase) -> DmlChartValueColors:
        xmlReader = reader.xml_reader
        colors = DmlChartValueColors()

        # Read children
        while xmlReader.read_child("valueColors"):
            name = xmlReader.local_name
            if name == "minColor":
                colors.minimum_color = DmlColorReader.read_color(xmlReader, reader.compliance_info)
            elif name == "midColor":
                colors.middle_color = DmlColorReader.read_color(xmlReader, reader.compliance_info)
            elif name == "maxColor":
                colors.maximum_color = DmlColorReader.read_color(xmlReader, reader.compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return colors