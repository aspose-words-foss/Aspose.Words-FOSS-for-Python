from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrambackground import DmlDiagramBackground
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramconnection import DmlDiagramConnection
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrampoint import DmlDiagramPoint
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramwholeformatting import DmlDiagramWholeFormatting
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertyset import DmlPropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr import DmlPropertySetAttr
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetpr import DmlPropertySetPr
    from aspose.words_foss.rw.dml.writer import dmldiagramcomplextypeswriter
    from aspose.words_foss.rw.dml import dmldiagramenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlPropertySetAttr = _lazy_import(globals(), 'DmlPropertySetAttr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr', 'DmlPropertySetAttr')
    dmldiagramcomplextypeswriter = _lazy_import(globals(), 'dmldiagramcomplextypeswriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramcomplextypeswriter')
    dmldiagramenum = _lazy_import(globals(), 'dmldiagramenum', 'aspose.words_foss.rw.dml', 'dmldiagramenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')


def to_percent(value: int, isIsoStrict: bool) -> str:
    as_fraction = dmlpercentageutil.from_dml_percent(value)
    return dmlpercentageutil.to_percent_or_dml_percent(as_fraction, isIsoStrict)


def update_drawing_rel_id(data: DmlDiagramDataModel, drawingRelId: str) -> None:
    if not data.has_extensions:
        return

    # Update drawingRelId inside dataModelExt.
    if stringutil.has_chars(drawingRelId):
        data_model_ext = data.extensions[dmlextensionuri.DataModelExt]

        if data_model_ext is not None:
            data_model_ext.drawing_rel_id = drawingRelId


def write(data: DmlDiagramDataModel, drawingId: str, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("dgm:dataModel")
    builder.write_attribute(
        "xmlns:dgm",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict))
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))

    write_point_list(data.point_list, writer)
    write_connection_list(data.connection_list, writer)
    write_background_formatting(data.background, writer)
    write_whole_formatting(data.whole_formatting, writer)

    update_drawing_rel_id(data, drawingId)
    dmlextensionlistwriter.write("dgm", data.extensions, writer)

    builder.end_document()


def write_background_formatting(background: DmlDiagramBackground, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:bg")

    if background.fill.dml_fill_type != DmlFillType.StyleFill:
        dmlfillwriter.write(background.fill, writer, False)

    dmlshapeeffectswriter.write(background.effects, writer, False)

    builder.end_element("dgm:bg")


def write_connection(connection: DmlDiagramConnection, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:cxn")

    builder.write_attribute("modelId", dmldiagramenum.model_id_to_dml(connection.model_id))
    builder.write_attribute_if_not_default(
        "type", dmldiagramenum.connection_type_to_dml(connection.type_), "parOf")
    builder.write_attribute("srcId", dmldiagramenum.model_id_to_dml(connection.source_id))
    builder.write_attribute("destId", dmldiagramenum.model_id_to_dml(connection.destination_id))
    builder.write_attribute("srcOrd", connection.source_order)
    builder.write_attribute("destOrd", connection.destination_order)
    builder.write_attribute_if_not_default(
        "parTransId", dmldiagramenum.model_id_to_dml(connection.parent_transition_id), "0")
    builder.write_attribute_if_not_default(
        "sibTransId", dmldiagramenum.model_id_to_dml(connection.sibling_transition_id), "0")
    builder.write_attribute_if_not_default("presId", connection.presentation_id, "")

    builder.end_element("dgm:cxn")


def write_connection_list(connectionList: list[DmlDiagramConnection], writer: DocxDocumentWriterBase) -> None:
    if connectionList is None:
        return

    builder = writer.current_builder

    builder.start_element("dgm:cxnLst")

    for connection in connectionList:
        write_connection(connection, writer)

    builder.end_element("dgm:cxnLst")


def write_point(point: DmlDiagramPoint, writer: DocxDocumentWriterBase) -> None:
    if point.alternate_content_fallback_point is None:
        write_point_core(point, writer)
    else:
        builder = writer.current_builder
        builder.start_element("mc:AlternateContent")
        for attr in point.alternate_content_attributes.keys():
            builder.write_attribute(attr, point.alternate_content_attributes[attr])

        builder.start_element("mc:Choice")
        for attr in point.alternate_content_choice_attributes.keys():
            builder.write_attribute(attr, point.alternate_content_choice_attributes[attr])

        write_point_core(point, writer)
        builder.end_element("mc:Choice")

        builder.start_element("mc:Fallback")
        write_point_core(point.alternate_content_fallback_point, writer)
        builder.end_element("mc:Fallback")

        builder.end_element("mc:AlternateContent")


def write_point_core(point: DmlDiagramPoint, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:pt")

    builder.write_attribute("modelId", dmldiagramenum.model_id_to_dml(point.model_id))
    builder.write_attribute_if_not_default(
        "type", dmldiagramenum.point_type_to_dml(point.type_), "node")
    builder.write_attribute_if_not_default(
        "cxnId", dmldiagramenum.model_id_to_dml(point.connection_id), "0")

    write_property_set(point.property_set, writer)
    dmlshapepropertieswriter.write("dgm", point.shape_properties, writer)
    dmltextshapewriter.write_dml_shape_text_body("dgm:t", point.text_body, writer)
    dmlextensionlistwriter.write("dgm", point.extensions, writer)

    builder.end_element("dgm:pt")


def write_point_list(pointList: list[DmlDiagramPoint], writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:ptLst")

    for point in pointList:
        write_point(point, writer)

    builder.end_element("dgm:ptLst")


def write_property_set(prSet: DmlPropertySet, writer: DocxDocumentWriterBase) -> None:
    if prSet is None:
        return

    builder = writer.current_builder

    builder.start_element("dgm:prSet")

    dml_property_set_pr = prSet.pr_set

    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PresAssocId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PresName, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PresStyleLbl, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PresStyleIdx, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PresStyleCnt, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.LoTypeId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.LoCatId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.QsTypeId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.QsCatId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CsTypeId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CsCatId, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.Coherent3DOff, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.PhldrT, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.Phldr, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustAng, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustFlipVert, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustFlipHor, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustSzX, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustSzY, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustScaleX, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustScaleY, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustT, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustLinFactX, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustLinFactY, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustLinFactNeighborX, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustLinFactNeighborY, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustRadScaleRad, dml_property_set_pr, builder)
    write_property_set_pr_attribute_if_not_null(DmlPropertySetAttr.CustRadScaleInc, dml_property_set_pr, builder)

    dmldiagramcomplextypeswriter.write_layout_variables(
        "dgm:presLayoutVars", prSet.layout_variable_property_set, writer)
    dmlshapestylewriter.write("dgm", prSet.style, writer)

    builder.end_element("dgm:prSet")


def write_property_set_pr_attribute_if_not_null(
        id: DmlPropertySetAttr,
        props: DmlPropertySetPr,
        builder: DocxBuilder) -> None:
    val = props.get_property(id)
    if val is None:
        return
    is_iso_strict = builder.ooxml_compliance == OoxmlComplianceCore.IsoStrict

    if id == DmlPropertySetAttr.PresAssocId:
        builder.write_attribute("presAssocID", dmldiagramenum.model_id_to_dml(val))
    elif id == DmlPropertySetAttr.PresName:
        builder.write_attribute("presName", val)
    elif id == DmlPropertySetAttr.PresStyleLbl:
        builder.write_attribute("presStyleLbl", val)
    elif id == DmlPropertySetAttr.PresStyleIdx:
        builder.write_attribute("presStyleIdx", val)
    elif id == DmlPropertySetAttr.PresStyleCnt:
        builder.write_attribute("presStyleCnt", val)
    elif id == DmlPropertySetAttr.LoTypeId:
        builder.write_attribute("loTypeId", val)
    elif id == DmlPropertySetAttr.LoCatId:
        builder.write_attribute("loCatId", val)
    elif id == DmlPropertySetAttr.QsTypeId:
        builder.write_attribute("qsTypeId", val)
    elif id == DmlPropertySetAttr.QsCatId:
        builder.write_attribute("qsCatId", val)
    elif id == DmlPropertySetAttr.CsTypeId:
        builder.write_attribute("csTypeId", val)
    elif id == DmlPropertySetAttr.CsCatId:
        builder.write_attribute("csCatId", val)
    elif id == DmlPropertySetAttr.Coherent3DOff:
        builder.write_attribute("coherent3DOff", val)
    elif id == DmlPropertySetAttr.PhldrT:
        builder.write_attribute("phldrT", val)
    elif id == DmlPropertySetAttr.Phldr:
        builder.write_attribute("phldr", val)
    elif id == DmlPropertySetAttr.CustAng:
        builder.write_attribute("custAng", val)
    elif id == DmlPropertySetAttr.CustFlipVert:
        builder.write_attribute("custFlipVert", val)
    elif id == DmlPropertySetAttr.CustFlipHor:
        builder.write_attribute("custFlipHor", val)
    elif id == DmlPropertySetAttr.CustSzX:
        builder.write_attribute("custSzX", val)
    elif id == DmlPropertySetAttr.CustSzY:
        builder.write_attribute("custSzY", val)
    elif id == DmlPropertySetAttr.CustScaleX:
        builder.write_attribute("custScaleX", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustScaleY:
        builder.write_attribute("custScaleY", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustT:
        builder.write_attribute("custT", val)
    elif id == DmlPropertySetAttr.CustLinFactX:
        builder.write_attribute("custLinFactX", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustLinFactY:
        builder.write_attribute("custLinFactY", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustLinFactNeighborX:
        builder.write_attribute("custLinFactNeighborX", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustLinFactNeighborY:
        builder.write_attribute("custLinFactNeighborY", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustRadScaleRad:
        builder.write_attribute("custRadScaleRad", to_percent(val, is_iso_strict))
    elif id == DmlPropertySetAttr.CustRadScaleInc:
        builder.write_attribute("custRadScaleInc", to_percent(val, is_iso_strict))


def write_sample_data(rootTagName: str, data: DmlDiagramDataModel, writer: DocxDocumentWriterBase) -> None:
    # WORDSNET-17927 According to OOXML spec "sampData", "styleData", "clrData" may be absent. So, skip these items when
    # appropriate properties are null.
    if data is not None:
        builder = writer.current_builder

        builder.start_element(rootTagName)
        builder.write_attribute_if_true("useDef", data.use_default)

        builder.start_element("dgm:dataModel")

        write_point_list(data.point_list, writer)
        write_connection_list(data.connection_list, writer)
        write_background_formatting(data.background, writer)
        write_whole_formatting(data.whole_formatting, writer)

        builder.end_element("dgm:dataModel")

        builder.end_element(rootTagName)


def write_whole_formatting(wholeFormatting: DmlDiagramWholeFormatting, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dgm:whole")

    dmloutlinewriter.write("a:ln", wholeFormatting.outline, writer)

    dmlshapeeffectswriter.write(wholeFormatting.effects, writer, False)

    builder.end_element("dgm:whole")