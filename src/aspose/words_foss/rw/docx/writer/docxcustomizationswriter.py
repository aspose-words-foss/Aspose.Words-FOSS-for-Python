from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriter import DocxDocumentWriter
    from aspose.words_foss.model.document.fixedcommandidentifier import FixedCommandIdentifier
    from aspose.words_foss.model.document.keymaptype import KeyMapType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    FixedCommandIdentifier = _lazy_import(globals(), 'FixedCommandIdentifier', 'aspose.words_foss.model.document.fixedcommandidentifier', 'FixedCommandIdentifier')
    KeyMapType = _lazy_import(globals(), 'KeyMapType', 'aspose.words_foss.model.document.keymaptype', 'KeyMapType')


def format_acd_name(acdIndex: int) -> str:
    return "acd" + str(acdIndex)


def write(writer: DocxDocumentWriter) -> None:
    if not writer.document.has_customizations:
        return

    builder = writer.create_child_part_and_builder(
        "customizations.xml",
        docxcontenttype.Customizations,
        writer.rel_types.customizations)

    builder.start_document("wne:tcg")
    builder.write_attribute_string("xmlns:r", writer.docx_namespaces.relationships)
    builder.write_attribute_string("xmlns:wne", writer.docx_namespaces.wml_beta)

    write_key_maps(writer, builder)
    write_toolbars(writer, builder)
    write_acds(writer, builder)

    builder.end_document()


def write_acds(writer: DocxDocumentWriter, builder: NrxXmlBuilder) -> None:
    doc = writer.document
    if not doc.has_allocated_commands:
        return

    builder.start_element("wne:acds")
    for i in range(len(doc.allocated_commands)):
        acd = doc.allocated_commands[i]
        if acd.FciBasedOn != FixedCommandIdentifier.None_:
            builder.start_element("wne:acd")
            builder.write_attribute("wne:argValue", acd.ArgValue)
            builder.write_attribute("wne:acdName", format_acd_name(i))
            fci_index_based_on = int(acd.FciBasedOn)
            builder.write_attribute(
                "wne:fciIndexBasedOn",
                formatterpal.int_to_str_x_4(fci_index_based_on))
            builder.end_element()   # wne:acd
    builder.end_element()   # wne:acds


def write_key_map_key(xmlBuilder: NrxXmlBuilder, name: str, value: int) -> None:
    if value != 0:
        xmlBuilder.write_attribute(name, formatterpal.int_to_str_x_4(value))


def write_key_maps(writer: DocxDocumentWriter, builder: DocxBuilder) -> None:

    doc = writer.document
    if not doc.has_key_maps:
        return

    builder.start_element("wne:keymaps")

    for key_map in doc.key_maps:
        if key_map.KeymapType == KeyMapType.None_:
            continue

        builder.start_element("wne:keymap")

        if key_map.KeymapType == KeyMapType.Mask:
            builder.write_attribute("wne:mask", 1)

        write_key_map_key(builder, "wne:chmPrimary", key_map.ChmPrimary)
        write_key_map_key(builder, "wne:chmSecondary", key_map.ChmSecondary)
        write_key_map_key(builder, "wne:kcmPrimary", key_map.KcmPrimary)
        write_key_map_key(builder, "wne:kcmSecondary", key_map.KcmSecondary)

        kind = key_map.KeymapType
        if kind == KeyMapType.None_ or kind == KeyMapType.Mask:
            pass  # Do nothing, handled above.
        elif kind == KeyMapType.AllocatedCommand:
            builder.start_element("wne:acd")
            builder.write_attribute("wne:acdName", format_acd_name(key_map.AllocatedCommandIndex))
            builder.end_element()   # wne:acd
        elif kind == KeyMapType.FixedCommand:
            builder.start_element("wne:fci")
            fci_index = int(key_map.FixedCommandIdentifier)
            builder.write_attribute("wne:fciIndex", formatterpal.int_to_str_x_4(fci_index))
            builder.write_attribute("wne:swArg", formatterpal.int_to_str_x_4(key_map.FixedCommandArgument))
            builder.end_element()   # wne:fci
        elif kind == KeyMapType.Macro:
            builder.start_element("wne:macro")
            builder.write_attribute("wne:macroName", key_map.MacroName)
            builder.end_element()   # wne:macro
        elif kind == KeyMapType.InsertCharacter:
            builder.start_element("wne:wch")
            builder.write_attribute("wne:val", formatterpal.int_to_str_x_8(key_map.CharacterCode))
            builder.end_element()   # wne:wch
        elif kind == KeyMapType.LegacyMacro:
            builder.start_element("wne:wll")
            builder.write_attribute("wne:macroName", key_map.MacroName)
            builder.end_element()   # wne:wll
        else:
            raise InvalidOperationException("Unknown keymap type.")

        builder.end_element()   # wne:keymap

    builder.end_element()   # wne:keymaps


def write_toolbars(writer: DocxDocumentWriter, builder: DocxBuilder) -> None:

    doc = writer.document
    if not doc.has_allocated_commands and not doc.has_attached_toolbars:
        return

    builder.start_element("wne:toolbars")

    if doc.has_allocated_commands:
        builder.start_element("wne:acdManifest")
        for i in range(len(doc.allocated_commands)):
            builder.start_element("wne:acdEntry")
            builder.write_attribute("wne:acdName", format_acd_name(i))
            builder.end_element()   # wne:acdEntry
        builder.end_element()   # wne:acdManifest

    if doc.has_attached_toolbars:
        attached_toolbars_part, rel_id = writer.package.create_child_part(
            builder.part,
            "attachedToolbars.bin",
            docxcontenttype.AttachedToolbars,
            writer.rel_types.attached_toolbars, None)
        streams.write(
            attached_toolbars_part.stream,
            doc.attached_toolbars,
            0,
            len(doc.attached_toolbars))
        builder.write_relationship_id("wne:toolbarData", rel_id)

    builder.end_element()   # wne:toolbars