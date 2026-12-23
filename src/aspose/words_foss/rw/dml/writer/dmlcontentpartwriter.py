from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlxfrmwriter
    from aspose.words_foss.model.drawing.core.dml.dmlcontentpart import DmlContentPart
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.nrx.docxrelationshiptype import DocxRelationshipType
    from aspose.words_foss.model.nrx.docxrelationshiptypes import DocxRelationshipTypes
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlxfrmwriter = _lazy_import(globals(), 'dmlxfrmwriter', 'aspose.words_foss.rw.dml.writer', 'dmlxfrmwriter')
    DocxDocumentWriterBase = _lazy_import(globals(), 'DocxDocumentWriterBase', 'aspose.words_foss.rw.docx.writer.docxdocumentwriterbase', 'DocxDocumentWriterBase')
    DocxRelationshipType = _lazy_import(globals(), 'DocxRelationshipType', 'aspose.words_foss.model.nrx.docxrelationshiptype', 'DocxRelationshipType')
    DocxRelationshipTypes = _lazy_import(globals(), 'DocxRelationshipTypes', 'aspose.words_foss.model.nrx.docxrelationshiptypes', 'DocxRelationshipTypes')


def write(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    content_part: DmlContentPart = dml.dml_node

    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element("w14:contentPart")
    builder.write_attribute("bwMode", dmlenum.bw_mode_to_dml(content_part.bw_mode))
    rel_id = write_content_part(content_part, writer)
    builder.write_attribute("r:id", rel_id)
    builder.write_attribute(
        "xmlns:r",
        DocxNamespaces.get_namespace(DocxNamespace.Relationships, is_iso_strict))
    builder.write_attribute(
        "xmlns:w14",
        DocxNamespaces.get_namespace(DocxNamespace.W14Markup, is_iso_strict))

    dmlnonvisualpropertieswriter.write_nv_pr("w14", content_part, writer)
    dmlxfrmwriter.write("w14:xfrm", content_part.transform, writer)

    dmlextensionlistwriter.write("w14", content_part.extensions, writer)

    builder.end_element("w14:contentPart")


def write_content_part(contentPart: DmlContentPart, writer: DocxDocumentWriterBase) -> str:
    content_type = contentPart.content_part.content_type
    rel_type = DocxRelationshipTypes.get_type(
        DocxRelationshipType.CustomXml,
        writer.compliance == OoxmlComplianceCore.IsoStrict)
    part_name = f"ink/ink{writer.get_next_embedded_part_number(rel_type)}.xml"
    new_content_part, rel_id = writer.package.create_child_part(
        writer.current_builder.part, part_name, content_type, rel_type, None)
    new_content_part.stream = contentPart.content_part.stream
    DocxDocumentWriterBase.write_unparsed_rels(
        contentPart.content_part, contentPart.related_parts, new_content_part, writer)

    return rel_id