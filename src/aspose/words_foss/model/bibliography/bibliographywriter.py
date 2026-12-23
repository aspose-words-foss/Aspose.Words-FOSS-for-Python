from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.model.bibliography.bibliography import Bibliography
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.bibliography import sourcewriter
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    Bibliography = _lazy_import(globals(), 'Bibliography', 'aspose.words_foss.model.bibliography.bibliography', 'Bibliography')
    CustomXmlPart = _lazy_import(globals(), 'CustomXmlPart', 'aspose.words_foss.model.markup.customxmlpart', 'CustomXmlPart')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    sourcewriter = _lazy_import(globals(), 'sourcewriter', 'aspose.words_foss.model.bibliography', 'sourcewriter')


def ensure_custom_xml_part(customXmlPart: CustomXmlPart, document: Document) -> CustomXmlPart:
    if customXmlPart is not None and document.custom_xml_parts.contains(customXmlPart):
        return customXmlPart

    customXmlPart = CustomXmlPart()
    document.custom_xml_parts.add(customXmlPart)

    return customXmlPart


@overload
def write(bibliography: Bibliography, document: Document, customXmlPart: CustomXmlPart, /) -> CustomXmlPart: ...
@overload
def write(bibliography: Bibliography, builder: AnyXmlBuilder, /) -> None: ...
def write(bibliography: Bibliography, document: Document | AnyXmlBuilder, customXmlPart: CustomXmlPart = ..., /) -> CustomXmlPart | None:
    if isinstance(document, AnyXmlBuilder):
        builder = document

        builder.start_document("b:Sources", False)

        builder.write_attribute_string("xmlns:b", Bibliography.XmlNameSpace)
        builder.write_attribute_string("xmlns", Bibliography.XmlNameSpace)
        builder.write_attribute_string("SelectedStyle", bibliography.bibliography_style)
        builder.write_attribute_string("StyleName", bibliography.style_name)
        builder.write_attribute_string("Version", bibliography.version)

        for source in bibliography.sources:
            sourcewriter.write(source, builder)

        builder.end_document()
        return None

    customXmlPart = ensure_custom_xml_part(customXmlPart, document)

    with MemoryStream() as stream:
        builder = AnyXmlBuilder(stream, True)

        write(bibliography, builder)

        customXmlPart.data = streamutil.copy_stream_to_byte_array(stream)

    return customXmlPart