from __future__ import annotations
from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.nrx.writer import nrxcellprwriter
    from aspose.words_foss.rw.nrx.writer import nrxparaprwriter
    from aspose.words_foss.rw.nrx.writer import nrxrowprwriter
    from aspose.words_foss.rw.nrx.writer import nrxrunprwriterbase
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleidentifier
    from aspose.words_foss.model.styles import styletype
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import wordutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    nrxcellprwriter = _lazy_import(globals(), 'nrxcellprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxcellprwriter')
    nrxparaprwriter = _lazy_import(globals(), 'nrxparaprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxparaprwriter')
    nrxrowprwriter = _lazy_import(globals(), 'nrxrowprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxrowprwriter')
    nrxrunprwriterbase = _lazy_import(globals(), 'nrxrunprwriterbase', 'aspose.words_foss.rw.nrx.writer', 'nrxrunprwriterbase')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleidentifier = _lazy_import(globals(), 'styleidentifier', 'aspose.words_foss.model.styles', 'styleidentifier')
    styletype = _lazy_import(globals(), 'styletype', 'aspose.words_foss.model.styles', 'styletype')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')


def write_latent_styles(writer: DocxDocumentWriterBase) -> None:
    doc = writer.document
    latent_styles = doc.styles.latent_styles
    builder = writer.current_builder

    builder.start_element("w:latentStyles")

    builder.write_attribute("w:defLockedState", latent_styles.default_locked_state)
    builder.write_attribute("w:defUIPriority", latent_styles.default_ui_priority)
    builder.write_attribute("w:defSemiHidden", latent_styles.default_semi_hidden)
    builder.write_attribute("w:defUnhideWhenUsed", latent_styles.default_unhide_when_used)
    builder.write_attribute("w:defQFormat", latent_styles.default_quick_format)
    builder.write_attribute("w:count", latent_styles.known_styles_count)

    # andrnosk: WORDSNET-5562 If latent styles latentStyle are missing, let's build defaults.
    if latent_styles.count <= 0:
        latent_styles.init_to_word_2007_default()

    for i in range(latent_styles.count):
        latent_style = latent_styles[i]

        name = styleconvertutil.style_identifier_to_xml(latent_style.style_identifier, "")
        if not stringutil.has_chars(name):
            continue

        # WORDSNET-19842 Used to avoid accepting lot of golds.
        if not writer.save_options.write_2019_latent_style and (
            latent_style.style_identifier == styleidentifier.StyleIdentifier.Mention
            or latent_style.style_identifier == styleidentifier.StyleIdentifier.SmartHyperlink
            or latent_style.style_identifier == styleidentifier.StyleIdentifier.Hashtag
            or latent_style.style_identifier == styleidentifier.StyleIdentifier.UnresolvedMention
        ):
            continue

        builder.start_element("w:lsdException")

        builder.write_attribute_string("w:name", name)

        if latent_style.locked != latent_styles.default_locked_state:
            builder.write_attribute("w:locked", latent_style.locked)

        if latent_style.semi_hidden != latent_styles.default_semi_hidden:
            builder.write_attribute("w:semiHidden", latent_style.semi_hidden)

        if latent_style.ui_priority != latent_styles.default_ui_priority:
            builder.write_attribute("w:uiPriority", latent_style.ui_priority)

        if latent_style.unhide_when_used != latent_styles.default_unhide_when_used:
            builder.write_attribute("w:unhideWhenUsed", latent_style.unhide_when_used)

        if latent_style.quick_style != latent_styles.default_quick_format:
            builder.write_attribute("w:qFormat", latent_style.quick_style)

        builder.end_element()  # w:lsdException

    builder.end_element()  # w:latentStyles


def write_style(writer: DocxDocumentWriterBase, style: Style) -> None:
    if not wordutil.check_valid_and_warn(
        style, writer.document.warning_callback, warningsource.WarningSource.Docx
    ):
        return

    builder = writer.current_builder

    builder.start_element("w:style")

    builder.write_attribute_string("w:type", docxenum.style_type_to_docx(style.type_))

    identifier = style.style_identifier
    if identifier in (
        styleidentifier.StyleIdentifier.Normal,
        styleidentifier.StyleIdentifier.DefaultParagraphFont,
        styleidentifier.StyleIdentifier.NoList,
        styleidentifier.StyleIdentifier.TableNormal,
    ):
        # Don't know if the default styles could be redefined and where to get info for it.
        # I will always write these styles as default for the time being.
        builder.write_attribute_string("w:default", "1")
    elif identifier == styleidentifier.StyleIdentifier.User:
        # These are all custom styles.
        builder.write_attribute_string("w:customStyle", "1")
    else:
        # All others are built-in styles. Do nothing.
        pass

    builder.write_attribute_string("w:styleId", writer.get_style_id(style.istd))

    builder.write_val(
        "w:name",
        styleconvertutil.style_identifier_to_xml(style.style_identifier, style.name),
    )
    builder.write_val("w:aliases", style.styles.get_aliases(style, False))

    if wordutil.is_valid_istd(style.based_on_istd):
        builder.write_val("w:basedOn", writer.get_style_id(style.based_on_istd))

    if style.next_istd != style.istd and wordutil.is_valid_istd(style.next_istd):
        builder.write_val("w:next", writer.get_style_id(style.next_istd))

    if wordutil.is_valid_istd(style.linked_istd):
        builder.write_val("w:link", writer.get_style_id(style.linked_istd))

    builder.write_val_if_true("w:autoRedefine", style.automatically_update)
    builder.write_val_if_true("w:hidden", style.hidden)

    # DOCX only attribute.
    builder.write_val_if_positive("w:uiPriority", style.priority)

    builder.write_val_if_true("w:semiHidden", style.semi_hidden)

    # DOCX only attributes.
    builder.write_val_if_true("w:unhideWhenUsed", style.unhide_when_used)
    builder.write_val_if_true("w:qFormat", style.is_quick_style)

    builder.write_val_if_true("w:locked", style.locked)

    builder.write_val_if_true("w:personal", style.personal)
    builder.write_val_if_true("w:personalCompose", style.personal_compose)
    builder.write_val_if_true("w:personalReply", style.personal_reply)

    if style.rsid != 0:
        builder.write_val("w:rsid", nrxxmlutil.int_to_hex(style.rsid))

    if style.para_pr.tab_stops is not None and style.para_pr.tab_stops.count <= 0:
        style.para_pr.remove(paraattr.TabStops)

    if style.type_ != styletype.StyleType.Character:
        nrxparaprwriter.write(style.para_pr, writer)

    nrxrunprwriterbase.NrxRunPrWriterBase.write_for_styles(style.run_pr, style, writer)

    if style.type_ == styletype.StyleType.Table:
        from aspose.words_foss.rw.docx.writer import docxstyleswriter

        table_style = style
        nrxrowprwriter.write(table_style.table_pr, True, True, writer)
        nrxrowprwriter.write(table_style.row_pr, False, True, writer)
        nrxcellprwriter.write(table_style.cell_pr, writer)

        for conditional_style in table_style.conditional_styles.defined_styles:
            docxstyleswriter.write_conditional_style(conditional_style, writer)

    builder.end_element()  # w:style


def write_styles(writer: DocxDocumentWriterBase) -> None:
    styles = writer.document.styles
    for i in range(styles.count):
        write_style(writer, styles[i])