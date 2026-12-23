from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.bibliography.source import Source
else:
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    Source = _lazy_import(globals(), 'Source', 'aspose.words_foss.model.bibliography.source', 'Source')

if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.bibliography import Bibliography
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.model.document.document import Document


def read(bibliography: "Bibliography", document: "Document") -> "CustomXmlPart":
    result = None

    for custom_xml_part in document.custom_xml_parts:
        if len(custom_xml_part.data) == 0:
            continue

        if read_xml_part_safe(bibliography, custom_xml_part):
            result = custom_xml_part

    return result


def read_bibliography(bibliography: "Bibliography", reader: AnyXmlReader) -> None:
    while reader.move_to_next_attribute():
        name = reader.local_name
        if name == "SelectedStyle":
            bibliography.bibliography_style = reader.value
        elif name == "StyleName":
            bibliography.style_name = reader.value
        elif name == "Version":
            bibliography.version = reader.value


def read_sources(bibliography: "Bibliography", reader: AnyXmlReader) -> None:
    # Subsequent sources overrides any previous one.
    bibliography.sources.clear()

    if not reader.read_child("Sources"):
        return

    while not reader.is_end_element("Sources"):
        name = reader.local_name
        if name == "Source":
            xml = reader.read_outer_xml()
            source = Source(xml)
            bibliography.sources.append(source)


def read_xml(bibliography: "Bibliography", reader: AnyXmlReader) -> bool:
    if reader.local_name != "Sources":
        return False

    read_bibliography(bibliography, reader)
    read_sources(bibliography, reader)

    return True


def read_xml_part_data(bibliography: "Bibliography", data: list[int]) -> bool:
    with MemoryStream(data) as stream:
        reader = AnyXmlReader(stream, True)
        return read_xml(bibliography, reader)


def read_xml_part_safe(bibliography: "Bibliography", customXmlPart: "CustomXmlPart") -> bool:
    try:
        return read_xml_part_data(bibliography, customXmlPart.data)
    except Exception:
        return False