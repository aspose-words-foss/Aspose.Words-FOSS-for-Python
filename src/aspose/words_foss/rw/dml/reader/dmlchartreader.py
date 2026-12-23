from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlchartreader_partial_part_1 import DmlChartReader_partial_part_1
from aspose.words_foss.rw.dml.reader.dmlchartreader_partial_part_2 import DmlChartReader_partial_part_2
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartcolormapoverride import DmlChartColorMapOverride
    from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata import DmlChartData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlChartColorMapOverride = _lazy_import(globals(), 'DmlChartColorMapOverride', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartcolormapoverride', 'DmlChartColorMapOverride')
    DmlChartComplexTypesReader = _lazy_import(globals(), 'DmlChartComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader', 'DmlChartComplexTypesReader')
    DmlChartData = _lazy_import(globals(), 'DmlChartData', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata', 'DmlChartData')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')


class DmlChartReader(DmlChartReader_partial_part_1, DmlChartReader_partial_part_2, DmlReaderBase):

    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def read_chart_data(chartSpace: DmlChartSpace, reader: DocxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader

        xml_reader.move_to_element()
        while xml_reader.read_child("chartData"):
            local_name = xml_reader.local_name
            if local_name == "externalData":
                DmlChartReader.read_external_data(chartSpace, reader)
            elif local_name == "data":
                DmlChartReader.read_data(chartSpace, reader)
            elif local_name == "extLst":
                chartSpace.data.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_color_map_override(reader: DocxDocumentReaderBase) -> DmlChartColorMapOverride:
        color_map_override = DmlChartColorMapOverride()

        xml_reader = reader.xml_reader
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "bg1":
                color_map_override.Bg1 = xml_reader.value
            elif local_name == "tx1":
                color_map_override.Tx1 = xml_reader.value
            elif local_name == "bg2":
                color_map_override.Bg2 = xml_reader.value
            elif local_name == "tx2":
                color_map_override.Tx2 = xml_reader.value
            elif local_name == "accent1":
                color_map_override.Accent1 = xml_reader.value
            elif local_name == "accent2":
                color_map_override.Accent2 = xml_reader.value
            elif local_name == "accent3":
                color_map_override.Accent3 = xml_reader.value
            elif local_name == "accent4":
                color_map_override.Accent4 = xml_reader.value
            elif local_name == "accent5":
                color_map_override.Accent5 = xml_reader.value
            elif local_name == "accent6":
                color_map_override.Accent6 = xml_reader.value
            elif local_name == "hlink":
                color_map_override.Hlink = xml_reader.value
            elif local_name == "folHlink":
                color_map_override.FolHlink = xml_reader.value

        xml_reader.move_to_element()

        while xml_reader.read_child("clrMapOvr"):
            DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)

        return color_map_override

    @staticmethod
    def read_data(chartSpace: DmlChartSpace, reader: DocxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader

        data = DmlChartData()
        data.id = xml_reader.read_int_attribute("id", -1)

        while xml_reader.read_child("data"):
            local_name = xml_reader.local_name
            if local_name in ("numDim", "strDim"):
                data_source = DmlChartDataSource()
                data_source.value_ref = DmlChartComplexTypesReader.read_chart_val_ref(reader)
                data.data_sources.append(data_source)
            elif local_name == "extLst":
                data.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        chartSpace.data.add(data)

    @staticmethod
    def read_external_data(chartSpace: DmlChartSpace, reader: DocxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader
        external_data_id = xml_reader.read_attribute("id", "")
        if not stringutil.has_chars(external_data_id):
            return

        # Try reading external data as embedded object first.
        chartSpace.embedded_data = reader.get_embedded_object(external_data_id)

        # If embedded data is null, suppose data is linked.
        if chartSpace.embedded_data is None:
            chartSpace.linked_data = reader.get_relationship_target(external_data_id)

        # autoUpdate is attribute in the chartEx scheme.
        chartSpace.auto_update = xml_reader.read_bool_attribute("autoUpdate", True)

        xml_reader.move_to_element()
        while xml_reader.read_child("externalData"):
            if xml_reader.local_name == "autoUpdate":
                chartSpace.auto_update = xml_reader.read_bool_attribute(True)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    def try_read_fall_back_style(self, chartSpace: DmlChartSpace) -> None:
        while self.xml_reader.read_child("AlternateContent"):
            local_name = self.xml_reader.local_name
            if local_name == "Fallback":
                while self.xml_reader.read_child("Fallback"):
                    if self.xml_reader.local_name == "style":
                        chartSpace.style_index = self.xml_reader.read_int_attribute(0)
                    else:
                        DmlReaderBase.warn_not_supported_and_ignore_element(self.xml_reader)
            elif local_name == "Choice":
                while self.xml_reader.read_child("Choice"):
                    if self.xml_reader.local_name == "style":
                        chartSpace.word_2010_style = self.xml_reader.read_int_attribute(0)
                    else:
                        DmlReaderBase.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader