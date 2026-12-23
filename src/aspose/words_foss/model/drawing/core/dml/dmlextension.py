from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.dmlisostrictxmlupdater import DmlIsoStrictXmlUpdater
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.dmlwebvideoproperties import DmlWebVideoProperties
    from aspose.words_foss.model.document.documentbase import DocumentBase
else:
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlBlip = _lazy_import(globals(), 'DmlBlip', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblip', 'DmlBlip')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlIsoStrictXmlUpdater = _lazy_import(globals(), 'DmlIsoStrictXmlUpdater', 'aspose.words_foss.model.drawing.core.dml.dmlisostrictxmlupdater', 'DmlIsoStrictXmlUpdater')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class DmlExtension:
    def __init__(self, uri: str, xmlDoc: str) -> None:
        self.__uri: str = uri
        self.__xml_doc: str = xmlDoc
        self.__dml_fill_pr: DmlFill = None
        self.__dml_chart_sp_pr: "DmlChartSpPr" = None
        self.__use_local_dpi: bool = False
        self.__outline_pr: "DmlOutline" = None
        self.__nv_pr: DmlNvDrawingProperties = None
        self.__web_video_pr: DmlWebVideoProperties = None
        self.__data_label_pr: "DmlChartDataLabelPr" = None
        self.__datalabels_range_data: DmlChartDataSource = None
        self.__drawing_rel_id: str = None
        self.__svg_blip: DmlBlip = None
        self.__data_label_id: str = "00000000-0000-0000-0000-000000000000"
        self.__decorative: bool = False
        self.__embedded_images: SortedStringListGeneric[list[int]] = SortedStringListGeneric()

    def clone(self) -> DmlExtension:
        lhs = copy.copy(self)

        if self.__nv_pr is not None:
            lhs.__nv_pr = self.__nv_pr.clone()

        if self.__dml_fill_pr is not None:
            lhs.fill_pr = self.__dml_fill_pr.clone()

        if self.__outline_pr is not None:
            lhs.__outline_pr = self.__outline_pr.clone()

        if self.__web_video_pr is not None:
            lhs.__web_video_pr = self.__web_video_pr.clone()

        if self.__data_label_pr is not None:
            lhs.__data_label_pr = self.__data_label_pr.clone()

        if self.__datalabels_range_data is not None:
            lhs.__datalabels_range_data = self.__datalabels_range_data.clone()

        if self.__svg_blip is not None:
            lhs.__svg_blip = self.__svg_blip.clone()

        return lhs

    @staticmethod
    def create_svg_blip_extension(svgImageBytes: list[int], doc: DocumentBase) -> DmlExtension:
        svg_blip = DmlBlip()
        svg_blip.document = doc
        svg_blip.embed_image = svgImageBytes
        svg_blip_ext = DmlExtension(dmlextensionuri.SvgBlip, None)
        svg_blip_ext.svg_blip = svg_blip
        return svg_blip_ext

    @property
    def data_label_id(self) -> str:
        return self.__data_label_id

    @data_label_id.setter
    def data_label_id(self, value: str) -> None:
        self.__data_label_id = value

    @property
    def data_label_pr(self) -> "DmlChartDataLabelPr":
        return self.__data_label_pr

    @data_label_pr.setter
    def data_label_pr(self, value: "DmlChartDataLabelPr") -> None:
        self.__data_label_pr = value

    @property
    def data_labels_range_data(self) -> DmlChartDataSource:
        if self.__datalabels_range_data is None:
            self.__datalabels_range_data = DmlChartDataSource()

        return self.__datalabels_range_data

    @property
    def decorative(self) -> bool:
        return self.__decorative

    @decorative.setter
    def decorative(self, value: bool) -> None:
        self.__decorative = value

    @property
    def dml_chart_sp_pr(self) -> "DmlChartSpPr":
        return self.__dml_chart_sp_pr

    @dml_chart_sp_pr.setter
    def dml_chart_sp_pr(self, value: "DmlChartSpPr") -> None:
        self.__dml_chart_sp_pr = value

    @property
    def drawing_rel_id(self) -> str:
        return self.__drawing_rel_id

    @drawing_rel_id.setter
    def drawing_rel_id(self, value: str) -> None:
        self.__drawing_rel_id = value

    @property
    def embedded_images(self) -> SortedStringListGeneric[list[int]]:
        return self.__embedded_images

    @property
    def fill_pr(self) -> DmlFill:
        return self.__dml_fill_pr

    @fill_pr.setter
    def fill_pr(self, value: DmlFill) -> None:
        self.__dml_fill_pr = value

    @staticmethod
    def get_or_create_extension(extensions: StringToObjDictionary[DmlExtension], uri: str) -> DmlExtension:
        extension = extensions[uri]
        if extension is None:
            extension = DmlExtension(uri, None)
            extensions[uri] = extension

        return extension

    def get_xml_to_write(self, compliance: OoxmlComplianceCore) -> str:
        xml_reader = AnyXmlReader(self.__xml_doc, None)

        as_iso_strict = (compliance == OoxmlComplianceCore.IsoStrict)

        is_source_iso_strict = xml_reader.namespace_uri != DocxNamespaces.to_iso_transitional(xml_reader.namespace_uri)
        is_source_iso_transitional = xml_reader.namespace_uri != DocxNamespaces.to_iso_strict(xml_reader.namespace_uri)

        # If format of stored source XML is recognized and we write into the same format then just return
        # the stored XML.
        if (is_source_iso_strict != is_source_iso_transitional) and (is_source_iso_strict == as_iso_strict):
            return self.__xml_doc

        return xml_reader.read_outer_xml(DmlIsoStrictXmlUpdater(as_iso_strict), None)

    @property
    def nv_pr(self) -> DmlNvDrawingProperties:
        return self.__nv_pr

    @nv_pr.setter
    def nv_pr(self, value: DmlNvDrawingProperties) -> None:
        self.__nv_pr = value

    @property
    def outline_pr(self) -> "DmlOutline":
        return self.__outline_pr

    @outline_pr.setter
    def outline_pr(self, value: "DmlOutline") -> None:
        self.__outline_pr = value

    @property
    def svg_blip(self) -> DmlBlip:
        return self.__svg_blip

    @svg_blip.setter
    def svg_blip(self, value: DmlBlip) -> None:
        self.__svg_blip = value

    @property
    def uri(self) -> str:
        return self.__uri

    @uri.setter
    def uri(self, value: str) -> None:
        self.__uri = value

    @property
    def use_local_dpi(self) -> bool:
        return self.__use_local_dpi

    @use_local_dpi.setter
    def use_local_dpi(self, value: bool) -> None:
        self.__use_local_dpi = value

    @property
    def web_video_pr(self) -> DmlWebVideoProperties:
        return self.__web_video_pr

    @web_video_pr.setter
    def web_video_pr(self, value: DmlWebVideoProperties) -> None:
        self.__web_video_pr = value

    @property
    def xml_doc(self) -> str:
        return self.__xml_doc

    @xml_doc.setter
    def xml_doc(self, value: str) -> None:
        self.__xml_doc = value