from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.customxmlpropertycollection import CustomXmlPropertyCollection
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.model.markup.smarttag import SmartTag


def write_end(builder: DocxBuilder) -> None:
    builder.end_element()  # w:smartTag


def write_properties(props: CustomXmlPropertyCollection, builder: DocxBuilder) -> None:
    if props.count == 0:
        return

    builder.start_element("w:smartTagPr")

    for prop in props:
        builder.start_element("w:attr")
        builder.write_attribute("w:uri", prop.uri)
        builder.write_attribute("w:name", prop.name)
        builder.write_attribute("w:val", prop.value)
        builder.end_element()  # w:attr

    builder.end_element()  # w:smartTagPr


def write_start(smartTag: SmartTag, builder: DocxBuilder) -> None:
    builder.start_element("w:smartTag")

    builder.write_attribute("w:uri", smartTag.uri)
    builder.write_attribute("w:element", smartTag.element)

    write_properties(smartTag.properties, builder)