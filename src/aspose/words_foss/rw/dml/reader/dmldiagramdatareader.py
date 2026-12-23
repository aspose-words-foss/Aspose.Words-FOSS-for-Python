from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import from_percent_or_dml_percent
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrambackground import DmlDiagramBackground
    from aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader import DmlDiagramComplexTypesReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramconnection import DmlDiagramConnection
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_connection_type
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_model_id
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_point_type
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrampoint import DmlDiagramPoint
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramwholeformatting import DmlDiagramWholeFormatting
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import to_dml_percent
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertyset import DmlPropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr import DmlPropertySetAttr
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeproperties import DmlShapeProperties
    from aspose.words_foss.rw.dml.reader.dmlshapestylereader import DmlShapeStyleReader
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlDiagramBackground = _lazy_import(globals(), 'DmlDiagramBackground', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrambackground', 'DmlDiagramBackground')
    DmlDiagramComplexTypesReader = _lazy_import(globals(), 'DmlDiagramComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader', 'DmlDiagramComplexTypesReader')
    DmlDiagramConnection = _lazy_import(globals(), 'DmlDiagramConnection', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramconnection', 'DmlDiagramConnection')
    DmlDiagramDataModel = _lazy_import(globals(), 'DmlDiagramDataModel', 'aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel', 'DmlDiagramDataModel')
    dml_to_connection_type = _lazy_import(globals(), 'dml_to_connection_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_connection_type')
    dml_to_model_id = _lazy_import(globals(), 'dml_to_model_id', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_model_id')
    dml_to_point_type = _lazy_import(globals(), 'dml_to_point_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_point_type')
    DmlDiagramPoint = _lazy_import(globals(), 'DmlDiagramPoint', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrampoint', 'DmlDiagramPoint')
    DmlDiagramWholeFormatting = _lazy_import(globals(), 'DmlDiagramWholeFormatting', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramwholeformatting', 'DmlDiagramWholeFormatting')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    to_dml_percent = _lazy_import(globals(), 'to_dml_percent', 'aspose.words_foss.model.drawing.core.dml.dmlpercentageutil', 'to_dml_percent')
    DmlPropertySet = _lazy_import(globals(), 'DmlPropertySet', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertyset', 'DmlPropertySet')
    DmlPropertySetAttr = _lazy_import(globals(), 'DmlPropertySetAttr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr', 'DmlPropertySetAttr')
    DmlShapeProperties = _lazy_import(globals(), 'DmlShapeProperties', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeproperties', 'DmlShapeProperties')
    DmlShapeStyleReader = _lazy_import(globals(), 'DmlShapeStyleReader', 'aspose.words_foss.rw.dml.reader.dmlshapestylereader', 'DmlShapeStyleReader')
    DmlTextBody = _lazy_import(globals(), 'DmlTextBody', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbody', 'DmlTextBody')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')


class DmlDiagramDataReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__document_reader: DocxDocumentReaderBase = reader

    def from_percent(self, value: str) -> int:
        as_fraction: float = from_percent_or_dml_percent(value, self.__document_reader.compliance_info)
        return mathutil.double_to_int(to_dml_percent(as_fraction))

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlDiagramDataModel:
        xml_reader: NrxXmlReader = reader.xml_reader
        if xml_reader.local_name != "dataModel":
            return None

        diagram_data_reader = DmlDiagramDataReader(reader)

        data = DmlDiagramDataModel()
        while xml_reader.read_child("dataModel"):
            local_name = xml_reader.local_name
            if local_name == "ptLst":
                data.point_list = diagram_data_reader.read_point_list()
            elif local_name == "cxnLst":
                data.connection_list = diagram_data_reader.read_connection_list()
            elif local_name == "whole":
                data.whole_formatting = diagram_data_reader.read_whole()
            elif local_name == "bg":
                data.background = diagram_data_reader.read_background()
            elif local_name == "extLst":
                data.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return data

    def read_background(self) -> DmlDiagramBackground:
        result = DmlDiagramBackground()
        while self.xml_reader.read_child("bg"):
            local_name = self.xml_reader.local_name
            if local_name in ("noFill", "solidFill", "gradFill", "blipFill", "pattFill", "grpFill"):
                result.fill = DmlFillReader.read(self.__document_reader)
            elif local_name == "effectLst":
                result.effects = DmlShapeEffectReader.read_effects(self.__document_reader, False, False)
            elif local_name == "effectDag":
                result.effects = DmlShapeEffectReader.read_effects(self.__document_reader, False, True)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_connection(self) -> DmlDiagramConnection:
        connection = DmlDiagramConnection()
        connection.model_id = dml_to_model_id(self.xml_reader.read_attribute("modelId", ""))
        connection.type_ = dml_to_connection_type(self.xml_reader.read_attribute("type", "parOf"))
        connection.source_id = dml_to_model_id(self.xml_reader.read_attribute("srcId", ""))
        connection.destination_id = dml_to_model_id(self.xml_reader.read_attribute("destId", ""))
        connection.source_order = self.xml_reader.read_int_attribute("srcOrd", 0)
        connection.destination_order = self.xml_reader.read_int_attribute("destOrd", 0)
        connection.parent_transition_id = dml_to_model_id(self.xml_reader.read_attribute("parTransId", "0"))
        connection.sibling_transition_id = dml_to_model_id(self.xml_reader.read_attribute("sibTransId", "0"))
        connection.presentation_id = self.xml_reader.read_attribute("presId", "")
        return connection

    def read_connection_list(self) -> list[DmlDiagramConnection]:
        result: list[DmlDiagramConnection] = []
        while self.xml_reader.read_child("cxnLst"):
            local_name = self.xml_reader.local_name
            if local_name == "cxn":
                result.append(self.read_connection())
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_point(self) -> DmlDiagramPoint:
        point = DmlDiagramPoint()
        self.read_point_core(point)
        return point

    def read_point_alternate_content(self) -> DmlDiagramPoint:
        point = DmlDiagramPoint()

        # Preserve all attributes of AlternateContent to restore them on write.
        while self.xml_reader.move_to_next_attribute(False):
            prefix = self.xml_reader.prefix
            attr = f"{prefix}:{self.xml_reader.local_name}" if stringutil.has_chars(prefix) else self.xml_reader.local_name
            point.alternate_content_attributes[attr] = self.xml_reader.value

        self.xml_reader.move_to_element()
        while self.xml_reader.read_child("AlternateContent"):
            local_name = self.xml_reader.local_name
            if local_name == "Choice":
                self.read_point_choice(point)
            elif local_name == "Fallback":
                self.read_point_fallback(point)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        return point

    def read_point_choice(self, point: DmlDiagramPoint) -> None:
        while self.xml_reader.move_to_next_attribute(False):
            prefix = self.xml_reader.prefix
            attr = f"{prefix}:{self.xml_reader.local_name}" if stringutil.has_chars(prefix) else self.xml_reader.local_name
            point.alternate_content_choice_attributes[attr] = self.xml_reader.value

        self.xml_reader.move_to_element()
        while self.xml_reader.read_child("Choice"):
            local_name = self.xml_reader.local_name
            if local_name == "pt":
                self.read_point_core(point)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_point_core(self, point: DmlDiagramPoint) -> None:
        point.model_id = dml_to_model_id(self.xml_reader.read_attribute("modelId", ""))
        point.type_ = dml_to_point_type(self.xml_reader.read_attribute("type", "node"))
        point.connection_id = dml_to_model_id(self.xml_reader.read_attribute("cxnId", "0"))

        while self.xml_reader.read_child("pt"):
            local_name = self.xml_reader.local_name
            if local_name == "spPr":
                point.shape_properties = DmlShapeProperties(self.__document_reader.document)
                DmlNodePropertiesReader.read_shape_properties(self.__document_reader, point.shape_properties)
            elif local_name == "t":
                point.text_body = DmlTextBody()
                DmlTextShapeReader.read_text_body(self.__document_reader, point.text_body, "t")
            elif local_name == "prSet":
                point.property_set = self.read_property_set()
            elif local_name == "extLst":
                point.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_point_fallback(self, point: DmlDiagramPoint) -> None:
        point.alternate_content_fallback_point = DmlDiagramPoint()
        while self.xml_reader.read_child("Fallback"):
            local_name = self.xml_reader.local_name
            if local_name == "pt":
                self.read_point_core(point.alternate_content_fallback_point)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_point_list(self) -> list[DmlDiagramPoint]:
        result: list[DmlDiagramPoint] = []
        while self.xml_reader.read_child("ptLst"):
            local_name = self.xml_reader.local_name
            if local_name == "pt":
                result.append(self.read_point())
            elif local_name == "AlternateContent":
                result.append(self.read_point_alternate_content())
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_property_set(self) -> DmlPropertySet:
        prop_set = DmlPropertySet()

        while self.xml_reader.move_to_next_attribute():
            local_name = self.xml_reader.local_name
            if local_name == "presAssocID":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PresAssocId, dml_to_model_id(self.xml_reader.value))
            elif local_name == "presName":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PresName, self.xml_reader.value)
            elif local_name == "presStyleLbl":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PresStyleLbl, self.xml_reader.value)
            elif local_name == "presStyleIdx":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PresStyleIdx, self.xml_reader.value_as_int)
            elif local_name == "presStyleCnt":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PresStyleCnt, self.xml_reader.value_as_int)
            elif local_name == "loTypeId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.LoTypeId, self.xml_reader.value)
            elif local_name == "loCatId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.LoCatId, self.xml_reader.value)
            elif local_name == "qsTypeId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.QsTypeId, self.xml_reader.value)
            elif local_name == "qsCatId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.QsCatId, self.xml_reader.value)
            elif local_name == "csTypeId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CsTypeId, self.xml_reader.value)
            elif local_name == "csCatId":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CsCatId, self.xml_reader.value)
            elif local_name == "coherent3DOff":
                prop_set.pr_set.set_property(DmlPropertySetAttr.Coherent3DOff, self.xml_reader.value_as_bool)
            elif local_name == "phldrT":
                prop_set.pr_set.set_property(DmlPropertySetAttr.PhldrT, self.xml_reader.value)
            elif local_name == "phldr":
                prop_set.pr_set.set_property(DmlPropertySetAttr.Phldr, self.xml_reader.value_as_bool)
            elif local_name == "custAng":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustAng, self.xml_reader.value_as_int)
            elif local_name == "custFlipVert":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustFlipVert, self.xml_reader.value_as_bool)
            elif local_name == "custFlipHor":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustFlipHor, self.xml_reader.value_as_bool)
            elif local_name == "custSzX":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustSzX, self.xml_reader.value_as_int)
            elif local_name == "custSzY":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustSzY, self.xml_reader.value_as_int)
            elif local_name == "custScaleX":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustScaleX, self.from_percent(self.xml_reader.value))
            elif local_name == "custScaleY":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustScaleY, self.from_percent(self.xml_reader.value))
            elif local_name == "custT":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustT, self.xml_reader.value_as_bool)
            elif local_name == "custLinFactX":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustLinFactX, self.from_percent(self.xml_reader.value))
            elif local_name == "custLinFactY":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustLinFactY, self.from_percent(self.xml_reader.value))
            elif local_name == "custLinFactNeighborX":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustLinFactNeighborX, self.from_percent(self.xml_reader.value))
            elif local_name == "custLinFactNeighborY":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustLinFactNeighborY, self.from_percent(self.xml_reader.value))
            elif local_name == "custRadScaleRad":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustRadScaleRad, self.from_percent(self.xml_reader.value))
            elif local_name == "custRadScaleInc":
                prop_set.pr_set.set_property(DmlPropertySetAttr.CustRadScaleInc, self.from_percent(self.xml_reader.value))
            else:
                self.warn_unexpected(self.xml_reader)

        while self.xml_reader.read_child("prSet"):
            local_name = self.xml_reader.local_name
            if local_name == "presLayoutVars":
                prop_set.layout_variable_property_set = DmlDiagramComplexTypesReader.read_layout_variable_list(self.xml_reader)
            elif local_name == "style":
                prop_set.style = DmlShapeStyleReader.read(self.xml_reader, self.__document_reader.compliance_info)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return prop_set

    def read_whole(self) -> DmlDiagramWholeFormatting:
        result = DmlDiagramWholeFormatting()
        while self.xml_reader.read_child("whole"):
            local_name = self.xml_reader.local_name
            if local_name == "ln":
                result.outline = DmlOutlineReader.read(self.__document_reader)
            elif local_name == "effectLst":
                result.effects = DmlShapeEffectReader.read_effects(self.__document_reader, False, False)
            elif local_name == "effectDag":
                result.effects = DmlShapeEffectReader.read_effects(self.__document_reader, False, True)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader