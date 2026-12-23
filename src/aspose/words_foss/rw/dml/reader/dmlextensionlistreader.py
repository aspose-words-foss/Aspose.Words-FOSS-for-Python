from __future__ import annotations

from typing import TYPE_CHECKING


from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.xml.xmltextreadernamespacestorage import XmlTextReaderNamespaceStorage
    from aspose.words_foss.model.drawing.core.dml import dmlextensionname
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.dmlwebvideoproperties import DmlWebVideoProperties
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    XmlTextReaderNamespaceStorage = _lazy_import(globals(), 'XmlTextReaderNamespaceStorage', 'aspose.foundation.xml.xmltextreadernamespacestorage', 'XmlTextReaderNamespaceStorage')
    dmlextensionname = _lazy_import(globals(), 'dmlextensionname', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionname')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlExtension = _lazy_import(globals(), 'DmlExtension', 'aspose.words_foss.model.drawing.core.dml.dmlextension', 'DmlExtension')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlWebVideoProperties = _lazy_import(globals(), 'DmlWebVideoProperties', 'aspose.words_foss.model.drawing.core.dml.dmlwebvideoproperties', 'DmlWebVideoProperties')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


class DmlExtensionListReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader
        self.__xml_reader: NrxXmlReader = reader.xml_reader

    def extract_embedded_images(self, parentElement: str, dmlExtension: DmlExtension) -> None:
        while self.__xml_reader.read_child(parentElement):
            embed = self.__xml_reader.read_attribute("embed", "")
            if stringutil.has_chars(embed):
                if self.__document_reader.is_valid_image_part(embed):
                    embed_image_bytes = self.__document_reader.get_bin_data(embed)
                else:
                    embed_image_bytes = None
                dmlExtension.embedded_images.add(embed, embed_image_bytes)

            if not self.__xml_reader.is_empty_element:
                self.extract_embedded_images(self.__xml_reader.local_name, dmlExtension)

            self.__xml_reader.ignore_element_no_warn()

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> StringToObjDictionary[DmlExtension]:
        extension_list_reader = DmlExtensionListReader(reader)
        return extension_list_reader.read_core()

    def read_child(self, dmlExtensions: StringToObjDictionary[DmlExtension]) -> None:
        if self.__xml_reader.local_name == dmlextensionname.Ext:
            extension_uri = self.__xml_reader.read_attribute(dmlextensionname.Uri, "")
            dml_extension = DmlExtension(extension_uri, None)
            name_space_storage = XmlTextReaderNamespaceStorage(None)

            # Whitespace preserving is significant, otherwise spaces in texts can be corrupted.
            extension_xml = self.__xml_reader.read_outer_xml(None, name_space_storage)
            self.__xml_reader = self.__document_reader.create_and_push_part_reader(
                extension_xml, name_space_storage.convert_to())

            if extension_uri == dmlextensionuri.NonVisualPr:
                dml_extension.nv_pr = self.read_non_visual_pr_extension()
            elif extension_uri == dmlextensionuri.HiddenFill:
                dml_extension.fill_pr = self.read_hidden_fill_extension(dml_extension)
            elif extension_uri == dmlextensionuri.UseLocalDpi:
                dml_extension.use_local_dpi = self.read_use_local_dpi_extension()
            elif extension_uri == dmlextensionuri.DataLabels:
                from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader
                dml_extension.data_label_pr = DmlChartComplexTypesReader.read_chart_ext_data_label_pr(
                    self.__document_reader)
            elif extension_uri == dmlextensionuri.Filtering:
                self.read_filtering_extension(dml_extension, extension_xml)
            elif extension_uri == dmlextensionuri.UniqueId:
                self.read_unique_id_extension(dml_extension, extension_xml)
            elif extension_uri == dmlextensionuri.VideoPr:
                dml_extension.web_video_pr = self.read_web_video_extension()
            elif extension_uri == dmlextensionuri.DataModelExt:
                dml_extension.drawing_rel_id = self.read_diagram_data_model_extension()
            elif extension_uri == dmlextensionuri.HiddenLine:
                dml_extension.outline_pr = self.read_hidden_line_extension()
            elif extension_uri == dmlextensionuri.InvertSolidFillFmt:
                dml_extension.dml_chart_sp_pr = self.read_dml_sp_pr_extension()
            elif extension_uri == dmlextensionuri.SvgBlip:
                dml_extension.svg_blip = self.read_svg_blip()
            elif extension_uri == dmlextensionuri.Decorative:
                dml_extension.decorative = self.read_decorative_extension()
            else:
                # Whitespace preserving is significant, otherwise spaces in texts can be corrupted.
                dml_extension.xml_doc = extension_xml
                self.extract_embedded_images(dmlextensionname.Ext, dml_extension)

            dmlExtensions[dml_extension.uri] = dml_extension
            self.__xml_reader = self.__document_reader.restore_part_reader()
        else:
            DmlReaderBase.warn_unexpected(self.__xml_reader)

            # WORDSNET-25518 The empty element cannot be skipped just with XmlReader.Skip().
            # So, we need to move to the next node in this case forcibly.
            if self.__xml_reader.is_empty_element:
                self.__xml_reader.read_next_node()
            else:
                self.__xml_reader.ignore_element_no_warn()

    def read_core(self) -> StringToObjDictionary[DmlExtension]:
        dml_extensions = StringToObjDictionary()
        tag_name = self.__xml_reader.local_name

        # This is the normal behavior when the position is on the element end after reading an element.
        if not self.__xml_reader.read_child(tag_name):
            return dml_extensions

        while True:
            # We need to exit if reached end of the parent. But if we are on the start of a next element,
            # then everything is already done, we just need to process the tag.
            if self.__xml_reader.is_end_element(tag_name):
                break

            self.read_child(dml_extensions)

        return dml_extensions

    def read_decorative_extension(self) -> bool:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.Decorative:
                return self.__xml_reader.read_bool_attribute("val", False)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return False

    def read_diagram_data_model_extension(self) -> str:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.DataModelExt:
                return self.__xml_reader.read_attribute("relId", "")
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return ""

    def read_dml_sp_pr_extension(self) -> DmlChartSpPr:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.InvertSolidFillFmt:
                return self.read_sp_pr()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_filtering_extension(self, dmlExtension: DmlExtension, extensionXml: str) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        value_ref = DmlChartComplexTypesReader.read_chart_data_labels_range(self.__document_reader)

        # WORDSNET-15427 Read and write "filtering" extension as raw XML, when "datalabelsRange"
        # element is missing.
        if value_ref is not None:
            dmlExtension.data_labels_range_data.value_ref = value_ref
        else:
            dmlExtension.xml_doc = extensionXml

    def read_hidden_fill(self, dmlExtension: DmlExtension) -> DmlFill:
        while self.__xml_reader.read_child(dmlextensionname.HiddenFill):
            if self.__xml_reader.local_name in ("noFill", "grpFill", "pattFill", "blipFill", "gradFill", "solidFill"):
                # Ignore content, when more then one fill defined.
                if dmlExtension.fill_pr is not None:
                    DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)
                else:
                    return DmlFillReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_hidden_fill_extension(self, dmlExtension: DmlExtension) -> DmlFill:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.HiddenFill:
                self.__document_reader.compliance_info.is_drawing_extensions = True
                return self.read_hidden_fill(dmlExtension)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_hidden_line_extension(self) -> DmlOutline:
        from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader

        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.HiddenLine:
                return DmlOutlineReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_non_visual_pr_extension(self) -> DmlNvDrawingProperties:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.CNvPr:
                if self.__xml_reader.prefix == "dgm14":
                    self.__document_reader.compliance_info.is_drawing_extensions = True

                return self.read_nv_pr()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_nv_pr(self) -> DmlNvDrawingProperties:
        from aspose.words_foss.rw.dml.reader.dmlhlinkreader import DmlHlinkReader

        id_ = self.__xml_reader.read_int_attribute("id", 0)
        name = self.__xml_reader.read_attribute("name", None)

        nv_pr = DmlNvDrawingProperties(id_, name)

        while self.__xml_reader.read_child(dmlextensionname.CNvPr):
            local_name = self.__xml_reader.local_name
            if local_name == "hlinkClick":
                nv_pr.hlink_click = DmlHlinkReader.read(self.__document_reader)
            elif local_name == "hlinkHover":
                nv_pr.hlink_hover = DmlHlinkReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return nv_pr

    def read_sp_pr(self) -> DmlChartSpPr:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        while self.__xml_reader.read_child(dmlextensionname.InvertSolidFillFmt):
            if self.__xml_reader.local_name == "spPr":
                self.__document_reader.compliance_info.is_drawing_extensions = True
                sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(self.__document_reader, sp_pr)
                return sp_pr
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_svg_blip(self) -> DmlBlip:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.SvgBlip:
                return DmlFillReader.read_blip(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_unique_id_extension(self, dmlExtension: DmlExtension, extensionXml: str) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        dmlExtension.data_label_id = DmlChartComplexTypesReader.read_unique_id_extension(self.__document_reader)
        dmlExtension.xml_doc = extensionXml

    def read_use_local_dpi_extension(self) -> bool:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.UseLocalDpi:
                # TODO: Do we need to set IsDrawingExtensions here? It seems yes, but check DD comments in
                # OoxmlComplianceInfo.GetCompliance() method. Inside test TestDmlPictureBullet it is needed to save
                # document to Ecma376 but if IsDrawingExtensions is set it will be impossible.
                return self.__xml_reader.read_bool_attribute("val", False)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return False

    def read_web_video_extension(self) -> DmlWebVideoProperties:
        while self.__xml_reader.read_child(dmlextensionname.Ext):
            if self.__xml_reader.local_name == dmlextensionname.WebVideoPr:
                if self.__xml_reader.prefix == "wp15":
                    self.__document_reader.compliance_info.is_drawing_extensions = True

                return self.read_web_video_pr()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return None

    def read_web_video_pr(self) -> DmlWebVideoProperties:
        web_video_pr = DmlWebVideoProperties()

        while self.__xml_reader.move_to_next_attribute():
            local_name = self.__xml_reader.local_name
            if local_name == dmlextensionname.EmbeddedHtml:
                web_video_pr.embed_html = self.__xml_reader.value
            elif local_name == "w":
                web_video_pr.frame_width = self.__xml_reader.value_as_double
            elif local_name == "h":
                web_video_pr.frame_height = self.__xml_reader.value_as_double
            else:
                self.__xml_reader.warn(
                    WarningType.UnexpectedContent,
                    WarningSource.Nrx,
                    warningstrings.UnexpectedAttribute.format(self.__xml_reader.local_name))

        return web_video_pr