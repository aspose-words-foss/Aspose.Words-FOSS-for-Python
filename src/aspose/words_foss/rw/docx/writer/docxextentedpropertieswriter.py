from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import nrxxmlutil
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxwriter import DocxWriter
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')


def write(writer: DocxWriter) -> None:
    builder = writer.create_part_and_builder(
        "/docProps/app.xml",
        docxcontenttype.ExtendedProperties,
        writer.rel_types.extended_properties,
    )
    builder.start_extended_properties_document_part()

    doc = writer.document
    props = doc.built_in_document_properties

    builder.write_optional_element("Template", props.template)

    builder.write_element("TotalTime", props.total_editing_time)
    builder.write_element("Pages", props.pages)
    builder.write_element("Words", props.words)
    builder.write_element("Characters", props.characters)
    builder.write_element("Application", "Microsoft Office Word")
    builder.write_element("DocSecurity", int(props.security))
    builder.write_element("Lines", props.lines)
    builder.write_element("Paragraphs", props.paragraphs)
    builder.write_element("ScaleCrop", "false")
    write_heading_pairs(builder, props.heading_pairs)
    write_titles_of_parts(builder, props.titles_of_parts)
    builder.write_optional_element("Manager", props.manager)
    builder.write_element("Company", props.company)
    builder.write_element("LinksUpToDate", "false")
    builder.write_element("CharactersWithSpaces", props.characters_with_spaces)
    builder.write_element("SharedDoc", "false")
    # "HLinks" we do not support.
    builder.write_optional_element("HyperlinkBase", props.hyperlink_base)
    builder.write_element("HyperlinksChanged", "false")

    # High 16 bits contains version number.
    version = MsWordVersionCore(props.version >> 16)

    # WORDSNET-8723 MS Word 2007 SP2 does not like earlier versions written. If they fix it,
    # it could be a good idea to change this code back to writing props.Version.
    # WORDSNET-15407 Do not change AppVersion for MSW version higher then Word2007.
    builder.write_element(
        "AppVersion",
        "12.0000"
        if version <= MsWordVersionCore.Word2007
        else nrxxmlutil.version_number_to_xml(props.version),
    )

    builder.end_document()


def write_heading_pairs(builder: DocxBuilder, headingPairs: list[object]) -> None:
    if len(headingPairs) == 0:
        return

    builder.start_element("HeadingPairs")
    builder.start_element("vt:vector")
    builder.write_attribute("size", len(headingPairs))
    builder.write_attribute("baseType", "variant")

    for o in headingPairs:
        builder.start_element("vt:variant")

        if isinstance(o, str):
            builder.write_element("vt:lpstr", o)
        elif isinstance(o, int) and not isinstance(o, bool):
            builder.write_element("vt:i4", o)
        else:
            raise InvalidOperationException("Unexpected value type in heading pairs.")

        builder.end_element()  # vt:variant

    builder.end_element()  # vt:vector
    builder.end_element()  # HeadingPairs


def write_titles_of_parts(builder: DocxBuilder, titlesOfParts: list[str]) -> None:
    if len(titlesOfParts) == 0:
        return

    builder.start_element("TitlesOfParts")
    builder.start_element("vt:vector")
    builder.write_attribute("size", len(titlesOfParts))
    builder.write_attribute("baseType", "lpstr")

    for s in titlesOfParts:
        builder.write_element("vt:lpstr", s)

    builder.end_element()  # vt:vector
    builder.end_element()  # TitlesOfParts