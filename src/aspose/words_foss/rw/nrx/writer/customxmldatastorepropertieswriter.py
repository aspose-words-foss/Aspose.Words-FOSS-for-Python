from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart


def write(customXmlPart: CustomXmlPart, builder: AnyXmlBuilder, isDocxIsoStrict: bool) -> None:
    builder.start_document("ds:datastoreItem")
    # Write attribute first, followed by the namespace URI, this is the way MS Word writes and makes the gold more similar to the original file.
    builder.write_attribute_string("ds:itemID", customXmlPart.id)

    builder.write_attribute_string(
        "xmlns:ds",
        DocxNamespaces.get_namespace(DocxNamespace.CustomXml, isDocxIsoStrict))

    builder.start_element("ds:schemaRefs")
    for namespace_uri in customXmlPart.schemas:
        builder.start_element("ds:schemaRef")
        builder.write_attribute_string("ds:uri", namespace_uri)
        builder.end_element("ds:schemaRef")
    builder.end_element("ds:schemaRefs")

    builder.end_document()