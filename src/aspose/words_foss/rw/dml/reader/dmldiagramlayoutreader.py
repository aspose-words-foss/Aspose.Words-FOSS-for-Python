from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlalgorithm import DmlAlgorithm
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlchoose import DmlChoose
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraint import DmlConstraint
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes import DmlConstraintAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintlist import DmlConstraintList
    from aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader import DmlDiagramComplexTypesReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.rw.dml.reader.dmldiagramdatareader import DmlDiagramDataReader
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_algorithm_type
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_axis_type_list
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_bool_list
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_boolean_operator
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_child_order
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_constraint_relationship
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_constraint_type
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_element_type
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_element_type_list
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_function_operator
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_function_type
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_int_list
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_variable_type
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout import DmlDiagramLayout
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnode import DmlDiagramLayoutNode
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramshape import DmlDiagramShape
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring import DmlDiagramString
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlforeach import DmlForEach
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes import DmlIteratorAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrule import DmlNumericRule
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrulelist import DmlNumericRuleList
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlotherwise import DmlOtherwise
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlparameter import DmlParameter
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpresentationof import DmlPresentationOf
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeadjust import DmlShapeAdjust
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlwhen import DmlWhen
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlAlgorithm = _lazy_import(globals(), 'DmlAlgorithm', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlalgorithm', 'DmlAlgorithm')
    DmlChoose = _lazy_import(globals(), 'DmlChoose', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlchoose', 'DmlChoose')
    DmlConstraint = _lazy_import(globals(), 'DmlConstraint', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraint', 'DmlConstraint')
    DmlConstraintAttributes = _lazy_import(globals(), 'DmlConstraintAttributes', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes', 'DmlConstraintAttributes')
    DmlConstraintList = _lazy_import(globals(), 'DmlConstraintList', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintlist', 'DmlConstraintList')
    DmlDiagramComplexTypesReader = _lazy_import(globals(), 'DmlDiagramComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader', 'DmlDiagramComplexTypesReader')
    DmlDiagramDataReader = _lazy_import(globals(), 'DmlDiagramDataReader', 'aspose.words_foss.rw.dml.reader.dmldiagramdatareader', 'DmlDiagramDataReader')
    dml_to_algorithm_type = _lazy_import(globals(), 'dml_to_algorithm_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_algorithm_type')
    dml_to_axis_type_list = _lazy_import(globals(), 'dml_to_axis_type_list', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_axis_type_list')
    dml_to_bool_list = _lazy_import(globals(), 'dml_to_bool_list', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_bool_list')
    dml_to_boolean_operator = _lazy_import(globals(), 'dml_to_boolean_operator', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_boolean_operator')
    dml_to_child_order = _lazy_import(globals(), 'dml_to_child_order', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_child_order')
    dml_to_constraint_relationship = _lazy_import(globals(), 'dml_to_constraint_relationship', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_constraint_relationship')
    dml_to_constraint_type = _lazy_import(globals(), 'dml_to_constraint_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_constraint_type')
    dml_to_element_type = _lazy_import(globals(), 'dml_to_element_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_element_type')
    dml_to_element_type_list = _lazy_import(globals(), 'dml_to_element_type_list', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_element_type_list')
    dml_to_function_operator = _lazy_import(globals(), 'dml_to_function_operator', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_function_operator')
    dml_to_function_type = _lazy_import(globals(), 'dml_to_function_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_function_type')
    dml_to_int_list = _lazy_import(globals(), 'dml_to_int_list', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_int_list')
    dml_to_variable_type = _lazy_import(globals(), 'dml_to_variable_type', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_variable_type')
    DmlDiagramLayout = _lazy_import(globals(), 'DmlDiagramLayout', 'aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout', 'DmlDiagramLayout')
    DmlDiagramLayoutNode = _lazy_import(globals(), 'DmlDiagramLayoutNode', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnode', 'DmlDiagramLayoutNode')
    DmlDiagramShape = _lazy_import(globals(), 'DmlDiagramShape', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramshape', 'DmlDiagramShape')
    DmlForEach = _lazy_import(globals(), 'DmlForEach', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlforeach', 'DmlForEach')
    DmlNumericRule = _lazy_import(globals(), 'DmlNumericRule', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrule', 'DmlNumericRule')
    DmlNumericRuleList = _lazy_import(globals(), 'DmlNumericRuleList', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrulelist', 'DmlNumericRuleList')
    DmlOtherwise = _lazy_import(globals(), 'DmlOtherwise', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlotherwise', 'DmlOtherwise')
    DmlParameter = _lazy_import(globals(), 'DmlParameter', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlparameter', 'DmlParameter')
    DmlPresentationOf = _lazy_import(globals(), 'DmlPresentationOf', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpresentationof', 'DmlPresentationOf')
    DmlShapeAdjust = _lazy_import(globals(), 'DmlShapeAdjust', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeadjust', 'DmlShapeAdjust')
    DmlWhen = _lazy_import(globals(), 'DmlWhen', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlwhen', 'DmlWhen')


class DmlDiagramLayoutReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def read(reader: DocxDocumentReaderBase, relId: str) -> DmlDiagramLayout:
        xml_reader = reader.xml_reader
        if xml_reader.local_name != "layoutDef":
            return None

        diagram_layout_reader = DmlDiagramLayoutReader(reader)

        layout = DmlDiagramLayout(relId)
        layout.unique_id = AnyXmlReader.read_attribute(xml_reader, "uniqueId", "")
        layout.min_version = AnyXmlReader.read_attribute(xml_reader, "minVer", "")
        layout.default_style = AnyXmlReader.read_attribute(xml_reader, "defStyle", "")

        titles: list[DmlDiagramString] = []
        descriptions: list[DmlDiagramString] = []
        while xml_reader.read_child("layoutDef"):
            tag = xml_reader.local_name
            if tag == "title":
                titles.append(DmlDiagramComplexTypesReader.read_string(xml_reader))
            elif tag == "desc":
                descriptions.append(DmlDiagramComplexTypesReader.read_string(xml_reader))
            elif tag == "catLst":
                layout.categories = DmlDiagramComplexTypesReader.read_categories(xml_reader)
            elif tag == "sampData":
                layout.sample_data = diagram_layout_reader.read_sample_data()
            elif tag == "styleData":
                layout.style_data = diagram_layout_reader.read_sample_data()
            elif tag == "clrData":
                layout.color_transform_sample_data = diagram_layout_reader.read_sample_data()
            elif tag == "layoutNode":
                layout.layout_node = diagram_layout_reader.read_layout_node()
            elif tag == "extLst":
                layout.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        layout.titles = titles
        layout.descriptions = descriptions

        return layout

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader

    def read_adjust(self) -> DmlShapeAdjust:
        adjust = DmlShapeAdjust()
        adjust.handle_index = self.xml_reader.read_int_attribute("idx", 0)
        adjust.value = self.xml_reader.read_double_attribute(0.0)
        return adjust

    def read_adjust_list(self) -> list[DmlShapeAdjust]:
        result: list[DmlShapeAdjust] = []
        while self.xml_reader.read_child("adjLst"):
            tag = self.xml_reader.local_name
            if tag == "adj":
                result.append(self.read_adjust())
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_algorithm(self) -> DmlAlgorithm:
        algorithm = DmlAlgorithm()
        algorithm.type_ = dml_to_algorithm_type(
            AnyXmlReader.read_attribute(self.xml_reader, "type", "")
        )
        algorithm.revision = self.xml_reader.read_int_attribute("rev", 0)

        while self.xml_reader.read_child("alg"):
            tag = self.xml_reader.local_name
            if tag == "param":
                parameter = self.read_parameter()
                # Experiments shows that MW uses only first parameter value of the specified type.
                if not algorithm.params.contains_key(parameter.type_):
                    algorithm.params.add(parameter.type_, parameter.value)
            elif tag == "extLst":
                algorithm.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return algorithm

    def read_choose(self) -> DmlChoose:
        choose = DmlChoose()
        choose.name = AnyXmlReader.read_attribute(self.xml_reader, "name", "")

        choose.if_ = []
        while self.xml_reader.read_child("choose"):
            tag = self.xml_reader.local_name
            if tag == "if":
                choose.if_.append(self.read_when())
            elif tag == "else":
                choose.else_ = self.read_otherwise()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return choose

    def read_constraint(self) -> DmlConstraint:
        constraint = DmlConstraint()
        constraint.operator = dml_to_boolean_operator(
            AnyXmlReader.read_attribute(self.xml_reader, "op", "none")
        )
        constraint.value = self.read_double_value("val", 0.0)
        constraint.factor = self.read_double_value("fact", 1.0)
        constraint.constraint_attributes = self.read_constraint_attributes()
        constraint.constraint_reference_attributes = self.read_constraint_reference_attributes()
        return constraint

    def read_constraint_attributes(self) -> DmlConstraintAttributes:
        type_ = dml_to_constraint_type(
            AnyXmlReader.read_attribute(self.xml_reader, "type", "")
        )
        for_axis = dml_to_constraint_relationship(
            AnyXmlReader.read_attribute(self.xml_reader, "for", "self")
        )
        for_name = AnyXmlReader.read_attribute(self.xml_reader, "forName", "")
        point_type = dml_to_element_type(
            AnyXmlReader.read_attribute(self.xml_reader, "ptType", "all")
        )
        return DmlConstraintAttributes(type_, for_axis, for_name, point_type)

    def read_constraint_list(self) -> DmlConstraintList:
        result = DmlConstraintList()

        result.values = []
        while self.xml_reader.read_child("constrLst"):
            tag = self.xml_reader.local_name
            if tag == "constr":
                result.values.append(self.read_constraint())
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_constraint_reference_attributes(self) -> DmlConstraintAttributes:
        type_ = dml_to_constraint_type(
            AnyXmlReader.read_attribute(self.xml_reader, "refType", "none")
        )
        for_axis = dml_to_constraint_relationship(
            AnyXmlReader.read_attribute(self.xml_reader, "refFor", "self")
        )
        for_name = AnyXmlReader.read_attribute(self.xml_reader, "refForName", "")
        point_type = dml_to_element_type(
            AnyXmlReader.read_attribute(self.xml_reader, "refPtType", "all")
        )
        return DmlConstraintAttributes(type_, for_axis, for_name, point_type)

    def read_double_value(self, name: str, defaultValue: float) -> float:
        val = AnyXmlReader.read_attribute(self.xml_reader, name, None)

        if val is None:
            return defaultValue

        upper = val.upper()
        if upper == "INF":
            return math.inf
        if upper == "-INF":
            return -math.inf
        if upper == "NAN":
            return math.nan

        return formatterpal.try_parse_double_invariant(val)

    def read_for_each(self) -> DmlForEach:
        for_each = DmlForEach()
        for_each.name = AnyXmlReader.read_attribute(self.xml_reader, "name", "")
        for_each.reference = AnyXmlReader.read_attribute(self.xml_reader, "ref", "")
        self.read_iterator_attributes(for_each.iterator_attributes)

        for_each.content = []
        while self.xml_reader.read_child("forEach"):
            tag = self.xml_reader.local_name
            if tag == "alg":
                for_each.content.append(self.read_algorithm())
            elif tag == "shape":
                for_each.content.append(self.read_shape())
            elif tag == "presOf":
                for_each.content.append(self.read_presentation())
            elif tag == "constrLst":
                for_each.content.append(self.read_constraint_list())
            elif tag == "ruleLst":
                for_each.content.append(self.read_rule_list())
            elif tag == "forEach":
                for_each.content.append(self.read_for_each())
            elif tag == "layoutNode":
                for_each.content.append(self.read_layout_node())
            elif tag == "choose":
                for_each.content.append(self.read_choose())
            elif tag == "extLst":
                for_each.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return for_each

    def read_iterator_attributes(self, attributes: DmlIteratorAttributes) -> None:
        attributes.axis_type = dml_to_axis_type_list(
            AnyXmlReader.read_attribute(self.xml_reader, "axis", "none")
        )
        attributes.point_type = dml_to_element_type_list(
            AnyXmlReader.read_attribute(self.xml_reader, "ptType", "all")
        )
        attributes.hide_last_transition = dml_to_bool_list(
            AnyXmlReader.read_attribute(self.xml_reader, "hideLastTrans", "true")
        )
        attributes.start = dml_to_int_list(
            AnyXmlReader.read_attribute(self.xml_reader, "st", "1")
        )
        attributes.count = dml_to_int_list(
            AnyXmlReader.read_attribute(self.xml_reader, "cnt", "0")
        )
        attributes.step = dml_to_int_list(
            AnyXmlReader.read_attribute(self.xml_reader, "step", "1")
        )

    def read_layout_node(self) -> DmlDiagramLayoutNode:
        node = DmlDiagramLayoutNode()
        node.name = AnyXmlReader.read_attribute(self.xml_reader, "name", "")
        node.style_label = AnyXmlReader.read_attribute(self.xml_reader, "styleLbl", "")
        node.child_order = dml_to_child_order(
            AnyXmlReader.read_attribute(self.xml_reader, "chOrder", "b")
        )
        node.move_with = AnyXmlReader.read_attribute(self.xml_reader, "moveWith", "")

        node.content = []
        while self.xml_reader.read_child("layoutNode"):
            tag = self.xml_reader.local_name
            if tag == "alg":
                node.content.append(self.read_algorithm())
            elif tag == "shape":
                node.content.append(self.read_shape())
            elif tag == "presOf":
                node.content.append(self.read_presentation())
            elif tag == "constrLst":
                node.content.append(self.read_constraint_list())
            elif tag == "ruleLst":
                node.content.append(self.read_rule_list())
            elif tag == "varLst":
                node.content.append(
                    DmlDiagramComplexTypesReader.read_layout_variable_list(self.xml_reader)
                )
            elif tag == "forEach":
                node.content.append(self.read_for_each())
            elif tag == "layoutNode":
                node.content.append(self.read_layout_node())
            elif tag == "choose":
                node.content.append(self.read_choose())
            elif tag == "extLst":
                node.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return node

    def read_otherwise(self) -> DmlOtherwise:
        otherwise = DmlOtherwise()
        otherwise.name = AnyXmlReader.read_attribute(self.xml_reader, "name", "")

        otherwise.content = []
        while self.xml_reader.read_child("else"):
            tag = self.xml_reader.local_name
            if tag == "alg":
                otherwise.content.append(self.read_algorithm())
            elif tag == "shape":
                otherwise.content.append(self.read_shape())
            elif tag == "presOf":
                otherwise.content.append(self.read_presentation())
            elif tag == "constrLst":
                otherwise.content.append(self.read_constraint_list())
            elif tag == "ruleLst":
                otherwise.content.append(self.read_rule_list())
            elif tag == "forEach":
                otherwise.content.append(self.read_for_each())
            elif tag == "layoutNode":
                otherwise.content.append(self.read_layout_node())
            elif tag == "choose":
                otherwise.content.append(self.read_choose())
            elif tag == "extLst":
                otherwise.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return otherwise

    def read_parameter(self) -> DmlParameter:
        parameter = DmlParameter()
        parameter.type_ = AnyXmlReader.read_attribute(self.xml_reader, "type", "")
        parameter.value = self.xml_reader.read_attribute("")
        return parameter

    def read_presentation(self) -> DmlPresentationOf:
        presentation = DmlPresentationOf()
        self.read_iterator_attributes(presentation.iterator_attributes)
        return presentation

    def read_rule(self) -> DmlNumericRule:
        rule = DmlNumericRule()
        rule.value = self.read_double_value("val", math.nan)
        rule.factor = self.read_double_value("fact", math.nan)
        rule.max = self.read_double_value("max", math.nan)
        rule.constraint_attributes = self.read_constraint_attributes()
        return rule

    def read_rule_list(self) -> DmlNumericRuleList:
        result = DmlNumericRuleList()

        result.values = []
        while self.xml_reader.read_child("ruleLst"):
            tag = self.xml_reader.local_name
            if tag == "rule":
                result.values.append(self.read_rule())
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)
        return result

    def read_sample_data(self) -> DmlDiagramDataModel:
        tag_name = self.xml_reader.local_name
        use_default = AnyXmlReader.convert_to_bool(
            AnyXmlReader.read_attribute(self.xml_reader, "useDef", "")
        )
        self.xml_reader.move_to_element()

        data = None
        while self.xml_reader.read_child(tag_name):
            tag = self.xml_reader.local_name
            if tag == "dataModel":
                data = DmlDiagramDataReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        if data is not None:
            data.use_default = use_default

        return data

    def read_shape(self) -> DmlDiagramShape:
        shape = DmlDiagramShape()
        shape.type_ = AnyXmlReader.read_attribute(self.xml_reader, "type", "none")
        shape.rotation = DmlAngle.from_degrees(
            AnyXmlReader.read_double_attribute(self.xml_reader, "rot", 0.0)
        )
        shape.z_order = self.xml_reader.read_int_attribute("zOrderOff", 0)
        shape.hide_geometry = self.xml_reader.read_bool_attribute("hideGeom", False)
        shape.prevent_text_editing = self.xml_reader.read_bool_attribute("lkTxEntry", False)
        shape.image_placeholder = self.xml_reader.read_bool_attribute("blipPhldr", False)

        shape.blip_reference = AnyXmlReader.read_attribute(self.xml_reader, "blip", "")
        if stringutil.has_chars(shape.blip_reference):
            shape.blip_data = self.__document_reader.get_bin_data(shape.blip_reference)

        while self.xml_reader.read_child("shape"):
            tag = self.xml_reader.local_name
            if tag == "adjLst":
                shape.adjust_list = self.read_adjust_list()
            elif tag == "extLst":
                shape.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return shape

    def read_when(self) -> DmlWhen:
        when = DmlWhen()
        when.name = AnyXmlReader.read_attribute(self.xml_reader, "name", "")
        self.read_iterator_attributes(when.iterator_attributes)
        when.function = dml_to_function_type(
            AnyXmlReader.read_attribute(self.xml_reader, "func", "")
        )
        when.argument = dml_to_variable_type(
            AnyXmlReader.read_attribute(self.xml_reader, "arg", "none")
        )
        when.operator = dml_to_function_operator(
            AnyXmlReader.read_attribute(self.xml_reader, "op", "")
        )
        when.value = self.xml_reader.read_attribute("")

        when.content = []
        while self.xml_reader.read_child("if"):
            tag = self.xml_reader.local_name
            if tag == "alg":
                when.content.append(self.read_algorithm())
            elif tag == "shape":
                when.content.append(self.read_shape())
            elif tag == "presOf":
                when.content.append(self.read_presentation())
            elif tag == "constrLst":
                when.content.append(self.read_constraint_list())
            elif tag == "ruleLst":
                when.content.append(self.read_rule_list())
            elif tag == "forEach":
                when.content.append(self.read_for_each())
            elif tag == "layoutNode":
                when.content.append(self.read_layout_node())
            elif tag == "choose":
                when.content.append(self.read_choose())
            elif tag == "extLst":
                when.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return when