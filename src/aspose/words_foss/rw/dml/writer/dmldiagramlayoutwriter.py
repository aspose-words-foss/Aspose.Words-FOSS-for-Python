from __future__ import annotations
import math

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder import DmlChildOrder
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout import DmlDiagramLayout
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlalgorithm import DmlAlgorithm
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlchoose import DmlChoose
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintattributes import DmlConstraintAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintlist import DmlConstraintList
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnode import DmlDiagramLayoutNode
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramshape import DmlDiagramShape
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlforeach import DmlForEach
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes import DmlIteratorAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrulelist import DmlNumericRuleList
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlotherwise import DmlOtherwise
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpresentationof import DmlPresentationOf
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlwhen import DmlWhen
    from aspose.words_foss.rw.dml.writer import dmldiagramcomplextypeswriter
    from aspose.words_foss.rw.dml.writer import dmldiagramdatawriter
    from aspose.words_foss.rw.dml import dmldiagramenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlChildOrder = _lazy_import(globals(), 'DmlChildOrder', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder', 'DmlChildOrder')
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')
    dmldiagramcomplextypeswriter = _lazy_import(globals(), 'dmldiagramcomplextypeswriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramcomplextypeswriter')
    dmldiagramdatawriter = _lazy_import(globals(), 'dmldiagramdatawriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramdatawriter')
    dmldiagramenum = _lazy_import(globals(), 'dmldiagramenum', 'aspose.words_foss.rw.dml', 'dmldiagramenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')


def get_double_value(val: float) -> str:
    if val == math.inf:
        return "INF"
    if val == -math.inf:
        return "-INF"
    if math.isnan(val):
        return "NaN"

    return formatterpal.double_to_str_9_decimals(val)


def write(layout: DmlDiagramLayout, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("dgm:layoutDef")
    builder.write_attribute(
        "xmlns:dgm",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict))
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))

    builder.write_attribute("uniqueId", layout.unique_id)
    builder.write_attribute("minVer", layout.min_version)
    builder.write_attribute("defStyle", layout.default_style)

    dmldiagramcomplextypeswriter.write_strings("dgm:title", layout.titles, writer)
    dmldiagramcomplextypeswriter.write_strings("dgm:desc", layout.descriptions, writer)
    dmldiagramcomplextypeswriter.write_category_list(layout.categories, writer)
    dmldiagramdatawriter.write_sample_data("dgm:sampData", layout.sample_data, writer)
    dmldiagramdatawriter.write_sample_data("dgm:styleData", layout.style_data, writer)
    dmldiagramdatawriter.write_sample_data("dgm:clrData", layout.color_transform_sample_data, writer)

    write_layout_node(layout.layout_node, writer)
    dmlextensionlistwriter.write("dgm", layout.extensions, writer)

    builder.end_document()


def write_algorithm(alg: DmlAlgorithm, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:alg")
    builder.write_attribute("type", dmldiagramenum.algorithm_type_to_dml(alg.type_))
    builder.write_attribute_if_not_zero("rev", alg.revision)

    for entry in alg.params:
        builder.write_element_with_attributes("dgm:param", "type", entry.key, "val", entry.value)

    dmlextensionlistwriter.write("dgm", alg.extensions, writer)

    builder.end_element("dgm:alg")


def write_choose(choose: DmlChoose, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:choose")
    builder.write_attribute("name", choose.name)

    write_when(choose.if_, writer)
    write_otherwise(choose.else_, writer)

    builder.end_element("dgm:choose")


def write_constraint_attributes(attrs: DmlConstraintAttributes, builder: DocxBuilder) -> None:
    builder.write_attribute("type", dmldiagramenum.constraint_type_to_dml(attrs.type_))
    builder.write_attribute_if_not_default(
        "for", dmldiagramenum.constraint_relationship_to_dml(attrs.for_), "self")
    builder.write_attribute("forName", attrs.for_name)
    builder.write_attribute_if_not_default(
        "ptType", dmldiagramenum.element_type_to_dml(attrs.point_type), "all")


def write_constraint_list(constrLst: DmlConstraintList, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:constrLst")

    for value in constrLst.values:
        builder.start_element("dgm:constr")
        write_constraint_attributes(value.constraint_attributes, builder)
        write_constraint_ref_attributess(value.constraint_reference_attributes, builder)
        builder.write_attribute_if_not_default(
            "op", dmldiagramenum.boolean_operator_to_dml(value.operator), "none")
        if not mathutil.are_equal(value.value, 0.0):
            builder.write_attribute("val", get_double_value(value.value))
        if not mathutil.are_equal(value.factor, 1.0):
            builder.write_attribute("fact", get_double_value(value.factor))
        builder.end_element("dgm:constr")

    builder.end_element("dgm:constrLst")


def write_constraint_ref_attributess(attrs: DmlConstraintAttributes, builder: DocxBuilder) -> None:
    builder.write_attribute_if_not_default(
        "refType", dmldiagramenum.constraint_type_to_dml(attrs.type_), "none")
    builder.write_attribute_if_not_default(
        "refFor", dmldiagramenum.constraint_relationship_to_dml(attrs.for_), "self")
    builder.write_attribute("refForName", attrs.for_name)
    builder.write_attribute_if_not_default(
        "refPtType", dmldiagramenum.element_type_to_dml(attrs.point_type), "all")


def write_for_each(forEach: DmlForEach, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:forEach")
    builder.write_attribute("name", forEach.name)
    builder.write_attribute("ref", forEach.reference)
    write_iterator_attributes(forEach.iterator_attributes, builder)

    for item in forEach.content:
        write_layout_node_content_item(item, writer)

    dmlextensionlistwriter.write("dgm", forEach.extensions, writer)

    builder.end_element("dgm:forEach")


def write_iterator_attributes(attrs: DmlIteratorAttributes, builder: DocxBuilder) -> None:
    builder.write_attribute_if_not_default(
        "axis", dmldiagramenum.axis_type_list_to_dml(attrs.axis_type), "none")
    builder.write_attribute_if_not_default(
        "ptType", dmldiagramenum.element_type_list_to_dml(attrs.point_type), "all")
    builder.write_attribute_if_not_default(
        "hideLastTrans", dmldiagramenum.bool_list_to_dml(attrs.hide_last_transition), "true")
    builder.write_attribute_if_not_default(
        "st", dmldiagramenum.int_list_to_dml(attrs.start), "1")
    builder.write_attribute_if_not_default(
        "cnt", dmldiagramenum.int_list_to_dml(attrs.count), "0")
    builder.write_attribute_if_not_default(
        "step", dmldiagramenum.int_list_to_dml(attrs.step), "1")


def write_layout_node(layoutNode: DmlDiagramLayoutNode, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:layoutNode")
    builder.write_attribute("name", layoutNode.name)
    builder.write_attribute("styleLbl", layoutNode.style_label)
    if layoutNode.child_order != DmlChildOrder.Bottom:
        builder.write_attribute("chOrder", dmldiagramenum.child_order_to_dml(layoutNode.child_order))
    builder.write_attribute("moveWith", layoutNode.move_with)

    for item in layoutNode.content:
        write_layout_node_content_item(item, writer)

    dmlextensionlistwriter.write("dgm", layoutNode.extensions, writer)

    builder.end_element("dgm:layoutNode")


def write_layout_node_content_item(item: DmlDiagramLayoutNodeContentItem, writer: DocxDocumentWriterBase) -> None:
    item_type = item.content_item_type
    if item_type == DmlDiagramLayoutNodeContentItemType.Algorithm:
        write_algorithm(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.Choose:
        write_choose(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.ConstraintList:
        write_constraint_list(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.LayoutNode:
        write_layout_node(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.Shape:
        write_shape(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.ForEach:
        write_for_each(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.LayoutVariablePropertySet:
        dmldiagramcomplextypeswriter.write_layout_variables("dgm:varLst", item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.NumericRuleList:
        write_numeric_rule_list(item, writer)
    elif item_type == DmlDiagramLayoutNodeContentItemType.PresentationOf:
        write_presentation_of(item, writer)
    else:
        raise ArgumentException("Unexpected Diagram Layout Node Content Item Type")


def write_numeric_rule_list(ruleLst: DmlNumericRuleList, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:ruleLst")

    for rule in ruleLst.values:
        builder.start_element("dgm:rule")
        write_constraint_attributes(rule.constraint_attributes, builder)
        builder.write_attribute("val", get_double_value(rule.value))
        builder.write_attribute("fact", get_double_value(rule.factor))
        builder.write_attribute("max", get_double_value(rule.max))
        builder.end_element("dgm:rule")

    builder.end_element("dgm:ruleLst")


def write_otherwise(otherwise: DmlOtherwise, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("dgm:else")
    builder.write_attribute("name", otherwise.name)

    for item in otherwise.content:
        write_layout_node_content_item(item, writer)

    dmlextensionlistwriter.write("dgm", otherwise.extensions, writer)

    builder.end_element("dgm:else")


def write_presentation_of(presOf: DmlPresentationOf, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("dgm:presOf")
    write_iterator_attributes(presOf.iterator_attributes, builder)
    builder.end_element("dgm:presOf")


def write_shape(shape: DmlDiagramShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:shape")
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # It seems MS Word writes this value in degrease. So do the same.
    builder.write_attribute_if_not_zero("rot", shape.rotation.value_in_degrees)
    builder.write_attribute_if_not_default("type", shape.type_, "none")
    builder.write_attribute(
        "xmlns:r",
        DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_iso_strict))
    builder.write_attribute_string("r:blip", shape.blip_reference)
    builder.write_attribute_if_not_zero("zOrderOff", shape.z_order)
    builder.write_attribute_if_true("hideGeom", shape.hide_geometry)
    builder.write_attribute_if_true("lkTxEntry", shape.prevent_text_editing)
    builder.write_attribute_if_true("blipPhldr", shape.image_placeholder)

    if shape.adjust_list is not None:
        builder.start_element("dgm:adjLst")

        for adjust in shape.adjust_list:
            builder.write_element_with_attributes(
                "dgm:adj", "idx", adjust.handle_index, "val", adjust.value)

        builder.end_element("dgm:adjLst")

    dmlextensionlistwriter.write("dgm", shape.extensions, writer)

    builder.end_element("dgm:shape")


def write_when(whens: list[DmlWhen], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    for when in whens:
        builder.start_element("dgm:if")
        builder.write_attribute("name", when.name)
        write_iterator_attributes(when.iterator_attributes, builder)
        builder.write_attribute("func", dmldiagramenum.function_type_to_dml(when.function))
        builder.write_attribute("arg", dmldiagramenum.variable_type_to_dml(when.argument))
        builder.write_attribute("op", dmldiagramenum.function_operator_to_dml(when.operator))
        builder.write_attribute("val", when.value)

        for item in when.content:
            write_layout_node_content_item(item, writer)

        dmlextensionlistwriter.write("dgm", when.extensions, writer)

        builder.end_element("dgm:if")