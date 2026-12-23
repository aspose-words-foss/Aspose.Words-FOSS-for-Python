from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.dml.writer import dmldiagramcolorwriter
    from aspose.words_foss.rw.dml.writer import dmldiagramdatawriter
    from aspose.words_foss.rw.dml.writer import dmldiagramdrawingwriter
    from aspose.words_foss.rw.dml.writer import dmldiagramlayoutwriter
    from aspose.words_foss.rw.dml.writer import dmldiagramstylewriter
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagram import DmlDiagram
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform import DmlDiagramColorTransform
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout import DmlDiagramLayout
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition import DmlDiagramStyleDefinition
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    dmldiagramcolorwriter = _lazy_import(globals(), 'dmldiagramcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramcolorwriter')
    dmldiagramdatawriter = _lazy_import(globals(), 'dmldiagramdatawriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramdatawriter')
    dmldiagramdrawingwriter = _lazy_import(globals(), 'dmldiagramdrawingwriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramdrawingwriter')
    dmldiagramlayoutwriter = _lazy_import(globals(), 'dmldiagramlayoutwriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramlayoutwriter')
    dmldiagramstylewriter = _lazy_import(globals(), 'dmldiagramstylewriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramstylewriter')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')


def create_child_part(writer: DocxDocumentWriterBase, relType: str, contentType: str, partNameTemplate: str) -> tuple[DocxBuilder, str]:
    part_number = writer.get_next_embedded_part_number(relType)
    part_name = partNameTemplate.format(part_number)
    return writer.create_child_part_and_builder(writer.current_builder.part, part_name, contentType, relType)


def write(dml: DmlNode, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element("dgm:relIds")
    builder.write_attribute("xmlns:dgm", DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict))
    builder.write_attribute("xmlns:r", DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_iso_strict))

    diagram: DmlDiagram = dml

    dm_id = write_diagram_data(diagram.data, writer)
    lo_id = write_diagram_layout(diagram.layout, writer)
    qs_id = write_diagram_style(diagram.style_definition, writer)
    cs_id = write_diagram_colors(diagram.color_transform_definition, writer)

    builder.write_attribute("r:dm", dm_id)
    builder.write_attribute("r:lo", lo_id)
    builder.write_attribute("r:qs", qs_id)
    builder.write_attribute("r:cs", cs_id)

    builder.end_element("dgm:relIds")


def write_diagram_colors(colorTransformDefinition: DmlDiagramColorTransform, writer: DocxDocumentWriterBase) -> str:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    part_builder, rel_id = create_child_part(
        writer,
        DocxRelationshipTypes.get_type(DocxRelationshipType.DiagramColors, is_iso_strict),
        docxcontenttype.DiagramColors,
        "/word/diagrams/colors{0}.xml"
    )

    writer.push_builder(part_builder)
    dmldiagramcolorwriter.write(colorTransformDefinition, writer)
    writer.pop_builder()

    return rel_id


def write_diagram_data(data: DmlDiagramDataModel, writer: DocxDocumentWriterBase) -> str:
    drawing_id = write_diagram_drawing(data.drawing, writer)

    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    chart_builder, rel_id = create_child_part(
        writer,
        DocxRelationshipTypes.get_type(DocxRelationshipType.DiagramData, is_iso_strict),
        docxcontenttype.DiagramData,
        "/word/diagrams/data{0}.xml"
    )

    writer.push_builder(chart_builder)
    dmldiagramdatawriter.write(data, drawing_id, writer)
    writer.pop_builder()

    return rel_id


def write_diagram_drawing(drawing: ShapeBase, writer: DocxDocumentWriterBase) -> str:
    if drawing is None:
        return None

    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    part_builder, rel_id = create_child_part(
        writer,
        DocxRelationshipTypes.get_type(DocxRelationshipType.DiagramDrawing, is_iso_strict),
        docxcontenttype.DiagramDrawing,
        "/word/diagrams/drawing{0}.xml"
    )

    writer.push_builder(part_builder)
    dmldiagramdrawingwriter.write(drawing, writer)
    writer.pop_builder()

    return rel_id


def write_diagram_layout(layout: DmlDiagramLayout, writer: DocxDocumentWriterBase) -> str:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    part_builder, rel_id = create_child_part(
        writer,
        DocxRelationshipTypes.get_type(DocxRelationshipType.DiagramLayout, is_iso_strict),
        docxcontenttype.DiagramLayout,
        "/word/diagrams/layout{0}.xml"
    )

    writer.push_builder(part_builder)
    dmldiagramlayoutwriter.write(layout, writer)
    writer.pop_builder()

    return rel_id


def write_diagram_style(styleDefinition: DmlDiagramStyleDefinition, writer: DocxDocumentWriterBase) -> str:
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict
    part_builder, rel_id = create_child_part(
        writer,
        DocxRelationshipTypes.get_type(DocxRelationshipType.DiagramStyle, is_iso_strict),
        docxcontenttype.DiagramStyle,
        "/word/diagrams/quickStyle{0}.xml"
    )

    writer.push_builder(part_builder)
    dmldiagramstylewriter.write(styleDefinition, writer)
    writer.pop_builder()

    return rel_id