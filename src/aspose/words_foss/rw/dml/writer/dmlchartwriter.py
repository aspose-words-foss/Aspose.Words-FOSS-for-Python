from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.docx.writer import docxdocumentwriterbase
    from aspose.words_foss.model.nrx import docxnamespace
    from aspose.words_foss.model.nrx import docxnamespaces
    from aspose.words_foss.model.nrx import docxrelationshiptype
    from aspose.words_foss.model.nrx import docxrelationshiptypes
    from aspose.words_foss.rw.dml.writer import dmlchartspacewriter
    from aspose.words_foss.model.drawing.core.dml import dmlnodetype
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxnamespace = _lazy_import(globals(), 'docxnamespace', 'aspose.words_foss.model.nrx', 'docxnamespace')
    docxnamespaces = _lazy_import(globals(), 'docxnamespaces', 'aspose.words_foss.model.nrx', 'docxnamespaces')
    docxrelationshiptype = _lazy_import(globals(), 'docxrelationshiptype', 'aspose.words_foss.model.nrx', 'docxrelationshiptype')
    docxrelationshiptypes = _lazy_import(globals(), 'docxrelationshiptypes', 'aspose.words_foss.model.nrx', 'docxrelationshiptypes')
    dmlchartspacewriter = _lazy_import(globals(), 'dmlchartspacewriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartspacewriter')
    dmlnodetype = _lazy_import(globals(), 'dmlnodetype', 'aspose.words_foss.model.drawing.core.dml', 'dmlnodetype')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')


def write(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = (
        writer.compliance
        == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict
    )
    is_chart_ex = (
        dml.dml_node.dml_node_type
        == dmlnodetype.DmlNodeType.ChartEx
    )
    prefix = "cx" if is_chart_ex else "c"

    builder.start_element(prefix + ":chart")
    namespace = (
        docxnamespace.DocxNamespace.DrawingMLChartEx
        if is_chart_ex
        else docxnamespace.DocxNamespace.DrawingMLChart
    )
    builder.write_attribute(
        "xmlns:" + prefix,
        docxnamespaces.DocxNamespaces.get_namespace(namespace, is_iso_strict),
    )
    builder.write_attribute(
        "xmlns:r",
        docxnamespaces.DocxNamespaces.get_namespace(
            docxnamespace.DocxNamespace.Relationships, is_iso_strict
        ),
    )

    chart_rel_type = docxrelationshiptypes.DocxRelationshipTypes.get_type(
        docxrelationshiptype.DocxRelationshipType.ChartEx
        if is_chart_ex
        else docxrelationshiptype.DocxRelationshipType.Chart,
        is_iso_strict,
    )
    chart_part_number = writer.get_next_embedded_part_number(chart_rel_type)
    chart_kind = "chartEx" if is_chart_ex else "chart"
    chart_part_name = f"/word/charts/{chart_kind}{chart_part_number}.xml"

    chart_builder, rel_id = writer.create_child_part_and_builder(
        writer.current_builder.part,
        chart_part_name,
        docxcontenttype.ChartEx if is_chart_ex else docxcontenttype.Chart,
        chart_rel_type,
    )

    builder.write_attribute("r:id", rel_id)

    writer.push_builder(chart_builder)
    dmlchartspacewriter.write(dml, writer)
    writer.pop_builder()

    builder.end_element(prefix + ":chart")