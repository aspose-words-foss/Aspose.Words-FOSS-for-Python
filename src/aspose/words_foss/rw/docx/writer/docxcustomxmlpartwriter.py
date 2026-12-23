from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from aspose.foundation.opcpackaging import opccontenttype
    from aspose.words_foss.rw.nrx.writer import customxmldatastorepropertieswriter
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.saving import ooxmlcompliancecore
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    customxmldatastorepropertieswriter = _lazy_import(globals(), 'customxmldatastorepropertieswriter', 'aspose.words_foss.rw.nrx.writer', 'customxmldatastorepropertieswriter')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter


def write(writer: DocxDocumentWriter) -> None:
    custom_xml_part_id = 1
    custom_xml_props_part_id = 1
    for custom_xml_part in writer.document.custom_xml_parts:
        # Add Custom XML Data Storage Part as a child of the Main Document Part.
        opc_data_part_name = f"/customXml/item{custom_xml_part_id}.xml"
        custom_xml_part_id += 1
        opc_data_part = writer.package.create_child_part(
            writer.document_part,
            opc_data_part_name,
            opccontenttype.Xml,
            writer.rel_types.custom_xml,
        )

        opc_data_part.stream = MemoryStream(custom_xml_part.data)

        # Add Custom XML Data Storage Properties Parts as children of the Custom XML Data Storage Part.
        props_part_name = f"/customXml/itemProps{custom_xml_props_part_id}.xml"
        custom_xml_props_part_id += 1
        builder, dummy_rel_id = writer.create_child_part_and_builder(
            opc_data_part,
            props_part_name,
            docxcontenttype.CustomXmlProperties,
            writer.rel_types.custom_xml_properties,
        )

        customxmldatastorepropertieswriter.write(
            custom_xml_part,
            builder,
            builder.ooxml_compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict,
        )