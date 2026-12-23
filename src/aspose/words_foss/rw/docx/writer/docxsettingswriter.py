from __future__ import annotations
from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_2 import write
from aspose.words_foss.model.settings.mathproperties import MathProperties
from aspose.words_foss.model.settings.stylepaneformatfiltersettings import StylePaneFormatFilterSettings
from aspose.words_foss.model.settings.themefontlanguages import ThemeFontLanguages
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_clr_scheme_mapping
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_compat
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_custom_compat_settings
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_document_protection
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_password_hash_attrs
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_write_protection
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_zoom
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_2 import write_link
    from dotnet.collections import KeyValuePair
    from aspose.foundation.base import localeconverter
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.nrx.docxdopenum import math_break_on_binary_subtraction_to_docx
    from aspose.words_foss.model.nrx.docxdopenum import math_break_on_bynary_to_docx
    from aspose.words_foss.model.nrx.docxdopenum import proof_state_to_docx
    from aspose.words_foss.model.nrx.docxenum import math_justification_to_docx
    from aspose.words_foss.model.nrx.docxenum import math_limit_location_to_docx
    from aspose.words_foss.model.math.mathbreakonbinary import MathBreakOnBinary
    from aspose.words_foss.model.math.mathbreakonbinarysubtraction import MathBreakOnBinarySubtraction
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
    from aspose.words_foss.model.document.variablecollection import VariableCollection
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    math_break_on_binary_subtraction_to_docx = _lazy_import(globals(), 'math_break_on_binary_subtraction_to_docx', 'aspose.words_foss.model.nrx.docxdopenum', 'math_break_on_binary_subtraction_to_docx')
    math_break_on_bynary_to_docx = _lazy_import(globals(), 'math_break_on_bynary_to_docx', 'aspose.words_foss.model.nrx.docxdopenum', 'math_break_on_bynary_to_docx')
    proof_state_to_docx = _lazy_import(globals(), 'proof_state_to_docx', 'aspose.words_foss.model.nrx.docxdopenum', 'proof_state_to_docx')
    math_justification_to_docx = _lazy_import(globals(), 'math_justification_to_docx', 'aspose.words_foss.model.nrx.docxenum', 'math_justification_to_docx')
    math_limit_location_to_docx = _lazy_import(globals(), 'math_limit_location_to_docx', 'aspose.words_foss.model.nrx.docxenum', 'math_limit_location_to_docx')
    MathBreakOnBinary = _lazy_import(globals(), 'MathBreakOnBinary', 'aspose.words_foss.model.math.mathbreakonbinary', 'MathBreakOnBinary')
    MathBreakOnBinarySubtraction = _lazy_import(globals(), 'MathBreakOnBinarySubtraction', 'aspose.words_foss.model.math.mathbreakonbinarysubtraction', 'MathBreakOnBinarySubtraction')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')

__val: str = "w:val"


def is_any_revision_view_disabled(docPr: DocPr) -> bool:
    return (not docPr.ShowAnnotations or
            not docPr.ShowFormatting or
            not docPr.ShowInkAnnotations or
            not docPr.ShowInsertionsDeletions or
            not docPr.ShowMarkup)


def write_doc_vars(variables: VariableCollection, builder: NrxXmlBuilder) -> None:
    if variables.count > 0:
        builder.start_element("w:docVars")

        for var in variables:
            # WORDSNET-22135 The correct writing of the Line Break character for the 'w:docVar' element.
            # AM. Someday we need to move all these transformation into NrxXmlBuilder class.
            value = var.value.replace("\v", "_x000b_") if var.value is not None else None

            builder.write_element_with_attributes(
                "w:docVar",
                "w:name", var.key,
                __val, value)

        builder.end_element()  # w:docVars


def write_font_embedding_options(writer: DocxDocumentWriterBase) -> None:
    doc = writer.document
    builder = writer.current_builder
    doc_pr = doc.doc_pr

    builder.write_val_if_true("w:embedTrueTypeFonts", doc_pr.EmbedTrueTypeFonts)
    builder.write_val_if_true("w:embedSystemFonts", doc_pr.EmbedSystemFonts)
    builder.write_val_if_true("w:saveSubsetFonts", doc_pr.SaveSubsetFonts)


def write_math_properties(mathPr: MathProperties, builder: NrxXmlBuilder) -> None:
    builder.start_element("m:mathPr")

    builder.write_val("m:mathFont", mathPr.default_font)

    if mathPr.break_on_binary != MathBreakOnBinary.Default:
        builder.write_val("m:brkBin", math_break_on_bynary_to_docx(mathPr.break_on_binary))

    if mathPr.break_on_binary_subtraction != MathBreakOnBinarySubtraction.Default:
        builder.write_val(
            "m:brkBinSub",
            math_break_on_binary_subtraction_to_docx(mathPr.break_on_binary_subtraction))

    builder.write_val_if_true("m:smallFrac", mathPr.is_small_fraction)

    if not mathPr.use_display_math_defaults:
        builder.write_val("m:dispDef", mathPr.use_display_math_defaults)

    builder.write_val_if_not_default("m:lMargin", mathPr.left_margin, 0)
    builder.write_val_if_not_default("m:rMargin", mathPr.right_margin, 0)

    if mathPr.default_justification != OfficeMathJustification.Default:
        builder.write_val("m:defJc", math_justification_to_docx(mathPr.default_justification))

    builder.write_val_if_not_default("m:preSp", mathPr.pre_paragraph_spacing, 0)
    builder.write_val_if_not_default("m:postSp", mathPr.post_paragraph_spacing, 0)
    builder.write_val_if_not_default("m:interSp", mathPr.inter_equation_spacing, 0)
    builder.write_val_if_not_default("m:intraSp", mathPr.intra_equation_spacing, 0)
    builder.write_val_if_not_default("m:wrapIndent", mathPr.wrap_indent, MathProperties.DefaultWrapIndent)
    builder.write_val_if_true("m:wrapRight", mathPr.wrap_right)

    if mathPr.integral_limit_location != MathLimitLocation.SubscriptSuperscript:
        builder.write_val("m:intLim", math_limit_location_to_docx(mathPr.integral_limit_location))

    if mathPr.nary_limit_location != MathLimitLocation.UnderOver:
        builder.write_val("m:naryLim", math_limit_location_to_docx(mathPr.nary_limit_location))

    builder.end_element()


def write_proof_state(docPr: DocPr, builder: NrxXmlBuilder) -> None:
    builder.write_element_with_attributes(
        "w:proofState",
        "w:spelling", proof_state_to_docx(docPr.ProofStateSpelling),
        "w:grammar", proof_state_to_docx(docPr.ProofStateGrammar))


def write_style_pane_format_filter_settings(builder: DocxBuilder, settings: StylePaneFormatFilterSettings) -> None:
    builder.write_attribute("w:allStyles", settings.all_styles)
    builder.write_attribute("w:alternateStyleNames", settings.alternate_style_names)
    builder.write_attribute("w:clearFormatting", settings.clear_formatting)
    builder.write_attribute("w:customStyles", settings.custom_styles)
    builder.write_attribute("w:directFormattingOnNumbering", settings.direct_formatting_on_numbering)
    builder.write_attribute("w:directFormattingOnParagraphs", settings.direct_formatting_on_paragraphs)
    builder.write_attribute("w:directFormattingOnRuns", settings.direct_formatting_on_runs)
    builder.write_attribute("w:directFormattingOnTables", settings.direct_formatting_on_tables)
    builder.write_attribute("w:headingStyles", settings.heading_styles)
    builder.write_attribute("w:latentStyles", settings.latent_styles)
    builder.write_attribute("w:numberingStyles", settings.numbering_styles)
    builder.write_attribute("w:stylesInUse", settings.styles_in_use)
    builder.write_attribute("w:tableStyles", settings.table_styles)
    builder.write_attribute("w:top3HeadingStyles", settings.top_3_heading_styles)
    builder.write_attribute("w:visibleStyles", settings.visible_styles)


def write_theme_font_lang(languages: ThemeFontLanguages, builder: NrxXmlBuilder) -> None:
    bidi = localeconverter.locale_to_docx_tag(int(languages.Bidi))
    east_asia = localeconverter.locale_to_docx_tag(int(languages.EastAsia))
    other = localeconverter.locale_to_docx_tag(int(languages.Latin))

    builder.write_element_with_attributes(
        "w:themeFontLang",
        __val, other,
        "w:eastAsia", east_asia,
        "w:bidi", bidi)