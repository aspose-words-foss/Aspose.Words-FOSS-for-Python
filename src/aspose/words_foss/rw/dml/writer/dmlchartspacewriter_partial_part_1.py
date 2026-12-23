from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.dml.writer import dmlchartcolorstylewriter
    from aspose.words_foss.rw.dml.writer import dmlchartcommonwriter
    from aspose.words_foss.rw.dml.writer import dmlchartstylewriter
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle import DmlChartColorStyle
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyle import DmlChartStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype import DmlChartUserShapeAnchorType
    from dotnet.drawing import PointF
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    dmlchartcolorstylewriter = _lazy_import(globals(), 'dmlchartcolorstylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcolorstylewriter')
    dmlchartcommonwriter = _lazy_import(globals(), 'dmlchartcommonwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartcommonwriter')
    dmlchartstylewriter = _lazy_import(globals(), 'dmlchartstylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartstylewriter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    DocxBuilder = _lazy_import(globals(), 'DocxBuilder', 'aspose.words_foss.rw.nrx.writer.docxbuilder', 'DocxBuilder')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')
    DmlChartUserShapeAnchorType = _lazy_import(globals(), 'DmlChartUserShapeAnchorType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype', 'DmlChartUserShapeAnchorType')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')


def get_tag_name(localName: str, isChartEx: bool) -> str:
    return dmlchartcommonwriter.get_tag_name(localName, isChartEx)


def write_color_style(colorStyle: DmlChartColorStyle, writer: DocxDocumentWriterBase) -> None:
    if colorStyle is None:
        return

    content_type = docxcontenttype.ChartColorStyle
    rel_type = DocxRelationshipTypes.get_type(
        DocxRelationshipType.ChartColorStyle,
        writer.compliance == OoxmlComplianceCore.IsoStrict)
    part_name = f"chart/colors{writer.get_next_embedded_part_number(rel_type)}.xml"
    builder, dummy_rel_id = writer.create_child_part_and_builder(
        writer.current_builder.part, part_name, content_type, rel_type)

    writer.push_builder(builder)
    dmlchartcolorstylewriter.write(colorStyle, writer)
    writer.pop_builder()


def write_external_data(chartSpace: DmlChartSpace, writer: DocxDocumentWriterBase) -> None:
    # For now write only Ooxml embedded objects here. I never saw other types of data for charts.
    # So I think this is acceptable.
    rel_id = None
    is_chart_ex = chartSpace.is_chart_ex
    builder = writer.current_builder

    if chartSpace.embedded_data is not None:
        embedded_data = chartSpace.embedded_data
        ooxml_object = embedded_data if isinstance(embedded_data, OoxmlObject) else None
        is_ooxml_object = ooxml_object is not None

        content_type = (ooxml_object.content_type if is_ooxml_object
                        else docxcontenttype.OleObject)
        rel_type = (writer.rel_types.package if is_ooxml_object
                    else writer.rel_types.ole_object)

        part_name_format = ("/word/embeddings/Microsoft_Excel_Worksheet{0}{1}"
                            if is_ooxml_object
                            else "/word/embeddings/OleObject{0}{1}")

        # WORDSNET-14967 Preserve extension of the embedded object while re-saving the document.
        extension = docxenum.content_type_to_extension(content_type)

        # Sometimes content type for embedded data is octet stream, but MS Word still writes xlsx extension.
        if content_type == docxcontenttype.OctetStream:
            extension = docxenum.content_type_to_extension(docxcontenttype.Xlsx)

        part_name = part_name_format.format(
            writer.get_next_embedded_part_number(rel_type), extension)
        part, rel_id = writer.package.create_child_part(
            builder.part, part_name, content_type, rel_type, None)

        if is_ooxml_object:
            ooxml_object.stream.seek(0)
            streamutil.copy_stream(ooxml_object.stream, part.stream)
        else:
            fs = FileSystem(chartSpace.embedded_data.data)
            fs.save(part.stream)
    elif stringutil.has_chars(chartSpace.linked_data):
        rel_id = writer.add_external_ole_object_relationship(chartSpace.linked_data)

    if stringutil.has_chars(rel_id):
        builder.start_element(get_tag_name("externalData", is_chart_ex))
        # MS Word writes the id attribute with the Transitional OOXML relationships namespace on saving
        # a chartEx chart to Strict OOXML: let's do the same.
        if (writer.compliance == OoxmlComplianceCore.IsoStrict) and is_chart_ex:
            builder.write_attribute(
                "xmlns:p5",
                DocxNamespaces.get_namespace(DocxNamespace.Relationships, False))
            builder.write_attribute("p5:id", rel_id)
        else:
            builder.write_attribute("r:id", rel_id)
        if not chartSpace.auto_update:
            if is_chart_ex:
                builder.write_attribute(get_tag_name("autoUpdate", True), chartSpace.auto_update)
            else:
                builder.write_element_with_attributes(
                    get_tag_name("autoUpdate", False), "val", chartSpace.auto_update)
        builder.end_element(get_tag_name("externalData", is_chart_ex))


def write_point(tagName: str, point: PointF, builder: DocxBuilder) -> None:
    builder.start_element(tagName)
    builder.write_element("cdr:x", formatterpal.double_to_str_n_decimals(point.x, 5))
    builder.write_element("cdr:y", formatterpal.double_to_str_n_decimals(point.y, 5))
    builder.end_element(tagName)


@overload
def write_style(style: DmlChartStyle, writer: DocxDocumentWriterBase, /) -> None: ...
@overload
def write_style(chartSpace: DmlChartSpace, builder: DocxBuilder, /) -> None: ...
def write_style(style: DmlChartStyle | DmlChartSpace, writer: DocxDocumentWriterBase | DocxBuilder, /) -> None:
    if isinstance(writer, DocxBuilder):
        chart_space = style
        builder = writer
        is_chart_ex = chart_space.is_chart_ex
        if chart_space.word_2010_style < 0:
            # 2 is default style, MS Word does not write it.
            if chart_space.style_index != 2:
                builder.write_element_with_attributes(
                    get_tag_name("style", is_chart_ex), "val", chart_space.style_index)
        else:
            is_iso_strict = builder.ooxml_compliance == OoxmlComplianceCore.IsoStrict

            # In MS Word 2013 AlternateContent is written for style.
            builder.start_element("mc:AlternateContent")
            builder.write_attribute(
                "xmlns:mc",
                DocxNamespaces.get_namespace(DocxNamespace.MarkupCompatibility, is_iso_strict))

            builder.start_element("mc:Choice")
            builder.write_attribute("Requires", "c14")
            builder.write_attribute(
                "xmlns:c14",
                DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChart2007, is_iso_strict))
            builder.write_element_with_attributes("c14:style", "val", chart_space.word_2010_style)
            builder.end_element("mc:Choice")

            builder.start_element("mc:Fallback")
            builder.write_element_with_attributes(
                get_tag_name("style", is_chart_ex), "val", chart_space.style_index)
            builder.end_element("mc:Fallback")

            builder.end_element("mc:AlternateContent")
        return

    if style is None:
        return

    content_type = docxcontenttype.ChartStyle
    rel_type = DocxRelationshipTypes.get_type(
        DocxRelationshipType.ChartStyle,
        writer.compliance == OoxmlComplianceCore.IsoStrict)
    part_name = f"chart/style{writer.get_next_embedded_part_number(rel_type)}.xml"
    builder, dummy_rel_id = writer.create_child_part_and_builder(
        writer.current_builder.part, part_name, content_type, rel_type)

    writer.push_builder(builder)
    dmlchartstylewriter.write(style, writer)
    writer.pop_builder()


def write_user_shape_relative(shape: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    from aspose.words_foss.rw.dml.writer import dmlchartspacewriter

    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    tag_name = ("cdr:absSizeAnchor"
                if shape.anchor_type == DmlChartUserShapeAnchorType.Absolute
                else "cdr:relSizeAnchor")

    builder.start_element(tag_name)
    builder.write_attribute(
        "xmlns:cdr",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartDrawing, is_iso_strict))

    write_point("cdr:from", shape.from_, builder)
    write_point("cdr:to", shape.to, builder)

    dmlchartspacewriter.write_shape_core(shape, writer)

    builder.end_element(tag_name)


def write_user_shapes(dml: ShapeBase, writer: DocxDocumentWriterBase, isChartEx: bool) -> None:
    if dml.get_child_nodes(NodeType.Any, False).count == 0:
        return

    chart_drawing_rel_type = DocxRelationshipTypes.get_type(
        DocxRelationshipType.ChartDrawing,
        writer.compliance == OoxmlComplianceCore.IsoStrict)
    chart_drawing_part_number = writer.get_next_embedded_part_number(chart_drawing_rel_type)
    chart_drawing_part_name = f"/word/drawings/drawing{chart_drawing_part_number}.xml"

    user_shapes_builder, rel_id = writer.create_child_part_and_builder(
        writer.current_builder.part,
        chart_drawing_part_name,
        docxcontenttype.ChartDrawing,
        chart_drawing_rel_type)

    writer.current_builder.write_element_with_attributes(
        get_tag_name("userShapes", isChartEx), "r:id", rel_id)

    writer.push_builder(user_shapes_builder)
    write_user_shapes_core(dml, writer)
    writer.pop_builder()


def write_user_shapes_core(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("c:userShapes")
    builder.write_attribute(
        "xmlns:c",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChart, is_iso_strict))
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))
    for shape in dml.get_child_nodes(NodeType.Any, False):
        write_user_shape_relative(shape, writer)

    # Here we must actually write user shapes.
    builder.end_document()