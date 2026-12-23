from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.docx import docxnumberingenum
    from aspose.words_foss.rw.dml.writer import dmldrawingwriter
    from aspose.words_foss.model.document import document as document_mod
    from aspose.words_foss.model.lists import listtrailingcharacter
    from aspose.words_foss.model.settings import mswordversioncore
    from aspose.words_foss.rw.nrx.writer import nrxparaprwriter
    from aspose.words_foss.rw.nrx.writer import nrxrunprwriterbase
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.numbering import numberstyle
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.model.drawing import shapemarkuplanguage
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.rw.vml import vmlshapewriter
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    docxnumberingenum = _lazy_import(globals(), 'docxnumberingenum', 'aspose.words_foss.rw.docx', 'docxnumberingenum')
    dmldrawingwriter = _lazy_import(globals(), 'dmldrawingwriter', 'aspose.words_foss.rw.dml.writer', 'dmldrawingwriter')
    document_mod = _lazy_import(globals(), 'document_mod', 'aspose.words_foss.model.document', 'document')
    listtrailingcharacter = _lazy_import(globals(), 'listtrailingcharacter', 'aspose.words_foss.model.lists', 'listtrailingcharacter')
    mswordversioncore = _lazy_import(globals(), 'mswordversioncore', 'aspose.words_foss.model.settings', 'mswordversioncore')
    nrxparaprwriter = _lazy_import(globals(), 'nrxparaprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxparaprwriter')
    nrxrunprwriterbase = _lazy_import(globals(), 'nrxrunprwriterbase', 'aspose.words_foss.rw.nrx.writer', 'nrxrunprwriterbase')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    numberstyle = _lazy_import(globals(), 'numberstyle', 'aspose.words_foss.model.numbering', 'numberstyle')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    shapemarkuplanguage = _lazy_import(globals(), 'shapemarkuplanguage', 'aspose.words_foss.model.drawing', 'shapemarkuplanguage')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    vmlshapewriter = _lazy_import(globals(), 'vmlshapewriter', 'aspose.words_foss.rw.vml', 'vmlshapewriter')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.lists.listlevel import ListLevel


def write(writer: DocxDocumentWriterBase) -> None:
    doc = writer.document

    if doc.lists.list_def_count == 0 and doc.lists.count == 0:
        return

    builder = writer.create_child_part_and_builder(
        "numbering.xml", docxcontenttype.Numbering, writer.rel_types.numbering)
    writer.push_builder(builder)

    builder.start_document_with_standard_namespaces("w:numbering")

    write_picture_bullets(doc, writer)
    write_list_defs(doc, writer)
    write_list_instances(doc, writer)
    write_num_id_mac_at_cleanup(doc, writer)

    builder.end_document()  # w:numbering
    writer.pop_builder()


def write_list_defs(doc: DocumentBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    document = doc if isinstance(doc, document_mod.Document) else None
    is_word_2013_up = (
        document is not None
        and document.compliance_info is not None
        and document.compliance_info.ms_word_extensions_version
        >= mswordversioncore.MsWordVersionCore.Word2013
    )

    for i in range(doc.lists.list_def_count):
        list_def = doc.lists.get_list_def_by_index(i)

        builder.start_element("w:abstractNum")

        builder.write_attribute("w:abstractNumId", i)

        if is_word_2013_up:
            builder.write_attribute(
                "w15:restartNumberingAfterBreak", list_def.is_restart_at_each_section)

        builder.write_val("w:nsid", nrxxmlutil.int_to_hex(list_def.list_def_id))
        builder.write_val(
            "w:multiLevelType", docxnumberingenum.list_type_to_docx(list_def.list_type))
        builder.write_val("w:tmpl", nrxxmlutil.int_to_hex(list_def.template_code))
        builder.write_val("w:name", list_def.name)

        if list_def.is_list_style_definition:
            builder.write_val("w:styleLink", writer.get_style_id(list_def.list_style_istd))

        if list_def.is_list_style_reference:
            builder.write_val("w:numStyleLink", writer.get_style_id(list_def.list_style_istd))
            # Do not write list levels for style reference.
        else:
            levels = list_def.levels
            for list_level_number in range(levels.count):
                write_list_level(levels[list_level_number], True, writer)

        builder.end_element()  # w:abstractNum


def write_list_instances(doc: DocumentBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for list_ in doc.lists:
        abstract_num_id = doc.lists.get_index_of_list_def_by_list_def_id(list_.list_def_id)
        # Let's not write a list when its list definition cannot be found.
        # A dummy list definition cannot be written, because the list
        # definitions have already been written.
        if abstract_num_id >= 0:
            builder.start_element("w:num")
            builder.write_attribute("w:numId", list_.list_id)

            if (list_.durable_id != 0
                    and writer.ms_word_extensions_version
                    >= mswordversioncore.MsWordVersionCore.Word2016):
                builder.write_attribute("w16cid:durableId", list_.durable_id)

            builder.write_val("w:abstractNumId", abstract_num_id)

            for level_override in list_.overrides:
                builder.start_element("w:lvlOverride")
                builder.write_attribute("w:ilvl", level_override.list_level.level_number)

                if level_override.IsStartAt:
                    builder.write_val_if_not_default(
                        "w:startOverride", level_override.StartAtRaw, 0)

                if level_override.IsFormatting:
                    write_list_level(level_override.list_level, level_override.WriteStartAt, writer)

                builder.end_element()  # w:lvlOverride

            builder.end_element()  # w:num


def write_list_level(level: ListLevel, writeStartAt: bool, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("w:lvl")
    builder.write_attribute("w:ilvl", level.level_number)

    # w:tplc attribute - not found in DOC

    builder.write_attribute("w:tentative", "1" if level.IsTentative else "")

    if writeStartAt:
        builder.write_val("w:start", level.start_at)

    write_number_style(level, writer)

    # Add one since it is 1-based in WordML.
    if level.is_restart_after_level_custom:
        builder.write_val("w:lvlRestart", level.restart_after_level + 1)

    if level.para_style_istd != styleindex.Nil:
        builder.write_val("w:pStyle", writer.get_style_id(level.para_style_istd))

    builder.write_val_if_true("w:isLgl", level.is_legal)

    if level.trailing_character != listtrailingcharacter.ListTrailingCharacter.Tab:
        builder.write_val(
            "w:suff",
            docxnumberingenum.list_trailing_character_to_docx(level.trailing_character))

    if stringutil.has_chars(level.number_format):
        builder.start_element("w:lvlText")
        builder.write_attribute_string(
            "w:val", nrxxmlutil.number_format_to_xml(level.number_format))
        # 'w:null' not seen in the current tests. Skip writing it, check later.
        builder.end_element()  # w:lvlText

    if level.has_picture_bullet:
        builder.write_val("w:lvlPicBulletId", level.picture_bullet_id)

    if level.legacy:
        builder.write_element_with_attributes(
            "w:legacy",
            "w:legacy", level.legacy,
            "w:legacySpace", level.legacy_space,
            "w:legacyIndent", level.legacy_indent)

    builder.write_val(
        "w:lvlJc",
        docxnumberingenum.list_level_alignment_to_docx(
            level.alignment,
            writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict))

    nrxparaprwriter.write(level.para_pr, writer)

    nrxrunprwriterbase.NrxRunPrWriterBase.write_for_styles(
        level.run_pr, level.run_pr, writer)

    builder.end_element()  # w:lvl


def write_num_id_mac_at_cleanup(doc: DocumentBase, writer: DocxDocumentWriterBase) -> None:
    num_id_mac = doc.lists.num_id_mac_at_cleanup
    if num_id_mac is not None:
        writer.current_builder.write_val("w:numIdMacAtCleanup", int(num_id_mac))


def write_number_style(level: ListLevel, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    if level.number_style == numberstyle.NumberStyle.Custom:
        builder.start_element("mc:AlternateContent")
        builder.start_element("mc:Choice")
        builder.write_attribute("Requires", "w14")

        builder.write_element_with_attributes(
            "w:numFmt",
            "w:val", docxenum.number_style_to_docx(level.number_style),
            "w:format",
            level.custom_number_style if stringutil.has_chars(level.custom_number_style) else None)

        builder.end_element("mc:Choice")
        builder.start_element("mc:Fallback")

        builder.write_val(
            "w:numFmt", docxenum.number_style_to_docx(numberstyle.NumberStyle.Arabic))

        builder.end_element("mc:Fallback")
        builder.end_element("mc:AlternateContent")
    else:
        builder.write_val("w:numFmt", docxenum.number_style_to_docx(level.number_style))


def write_picture_bullets(doc: DocumentBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    for i in range(doc.lists.picture_bullet_count):
        shape = doc.lists.get_picture_bullet(i)
        builder.start_element("w:numPicBullet")

        builder.write_attribute("w:numPicBulletId", i)

        if shape.fallback_shape is not None:
            writer.start_alternate_content(shape)

        if shape.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Vml:
            builder.start_element("w:pict")
            vmlshapewriter.write(shape, builder, writer)
            builder.end_element()  # writing the end tag is not automatic
            builder.end_element()  # pict
        else:
            dmldrawingwriter.write_start(shape, writer)
            dmldrawingwriter.write_end(shape, writer)

        if shape.fallback_shape is not None:
            writer.end_alternate_content(shape)

        builder.end_element()  # numPicBullet