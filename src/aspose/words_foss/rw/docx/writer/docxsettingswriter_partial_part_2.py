from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx import docxdopenum
from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation.base.language import Language
from aspose.words_foss.model.settings.hyphenationoptions import HyphenationOptions
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.settings.stylepaneformatfiltersettings import StylePaneFormatFilterSettings
from aspose.words_foss.model.settings.stylepanesortmethod import StylePaneSortMethod
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.nrx.writer import nrxdocpropertieswriter
    from aspose.words_foss.rw.nrx.writer import nrxsettingswriter
    from aspose.words_foss.rw.nrx.writer import nrxshapedefaultswriter
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.rw.docx.writer.docxmailmergeprwriter import DocxMailMergePrWriter
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_clr_scheme_mapping
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_compat
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_document_protection
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_write_protection
    from aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1 import write_zoom
    from aspose.words_foss.model.settings.multiplepagestype import MultiplePagesType
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxdocpropertieswriter = _lazy_import(globals(), 'nrxdocpropertieswriter', 'aspose.words_foss.rw.nrx.writer', 'nrxdocpropertieswriter')
    nrxsettingswriter = _lazy_import(globals(), 'nrxsettingswriter', 'aspose.words_foss.rw.nrx.writer', 'nrxsettingswriter')
    nrxshapedefaultswriter = _lazy_import(globals(), 'nrxshapedefaultswriter', 'aspose.words_foss.rw.nrx.writer', 'nrxshapedefaultswriter')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DocPr = _lazy_import(globals(), 'DocPr', 'aspose.words_foss.model.settings.docpr', 'DocPr')
    DocxMailMergePrWriter = _lazy_import(globals(), 'DocxMailMergePrWriter', 'aspose.words_foss.rw.docx.writer.docxmailmergeprwriter', 'DocxMailMergePrWriter')
    write_clr_scheme_mapping = _lazy_import(globals(), 'write_clr_scheme_mapping', 'aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1', 'write_clr_scheme_mapping')
    write_compat = _lazy_import(globals(), 'write_compat', 'aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1', 'write_compat')
    write_document_protection = _lazy_import(globals(), 'write_document_protection', 'aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1', 'write_document_protection')
    write_write_protection = _lazy_import(globals(), 'write_write_protection', 'aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1', 'write_write_protection')
    write_zoom = _lazy_import(globals(), 'write_zoom', 'aspose.words_foss.rw.docx.writer.docxsettingswriter_partial_part_1', 'write_zoom')
    MultiplePagesType = _lazy_import(globals(), 'MultiplePagesType', 'aspose.words_foss.model.settings.multiplepagestype', 'MultiplePagesType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase


def write(writer: DocxDocumentWriterBase) -> None:
    from aspose.words_foss.rw.docx.writer import docxsettingswriter

    doc = writer.document
    docPr = doc.doc_pr
    viewOptions = docPr.ViewOptions
    compliance = writer.compliance
    isIso = compliance != OoxmlComplianceCore.Ecma376

    builder = writer.create_child_part_and_builder(
        "settings.xml", docxcontenttype.Settings, writer.rel_types.settings
    )
    writer.push_builder(builder)

    builder.start_settings_document_part()

    builder.write_val_if_true("w:hideSpellingErrors", docPr.HideSpellingErrors)
    builder.write_val_if_true("w:hideGrammaticalErrors", docPr.HideGrammaticalErrors)

    write_write_protection(docPr.WriteProtection, builder)

    builder.write_val("w:view", docxdopenum.view_type_to_docx(viewOptions.view_type))
    write_zoom(viewOptions, builder, compliance)
    builder.write_val_if_true("w:removePersonalInformation", docPr.RemovePersonalInformation)
    builder.write_val_if_true("w:removeDateAndTime", docPr.RemoveDateAndTime)
    builder.write_val_if_true(
        "w:doNotDisplayPageBoundaries", viewOptions.do_not_display_page_boundaries
    )
    builder.write_val_if_true("w:displayBackgroundShape", viewOptions.display_background_shape)
    builder.write_val_if_true("w:printPostScriptOverText", docPr.PrintPostScriptOverText)
    builder.write_val_if_true(
        "w:printFractionalCharacterWidth", docPr.PrintFractionalCharacterWidth
    )
    builder.write_val_if_true("w:printFormsData", docPr.PrintFormsData)
    docxsettingswriter.write_font_embedding_options(writer)
    builder.write_val_if_true("w:saveFormsData", docPr.SaveFormsData)
    builder.write_val_if_true(
        "w:mirrorMargins", docPr.MultiplePages == MultiplePagesType.MirrorMargins
    )
    builder.write_val_if_true("w:alignBordersAndEdges", docPr.AlignBordersAndEdges)
    builder.write_val_if_true("w:bordersDoNotSurroundHeader", docPr.BordersDoNotSurroundHeader)
    builder.write_val_if_true("w:bordersDoNotSurroundFooter", docPr.BordersDoNotSurroundFooter)
    builder.write_val_if_true("w:gutterAtTop", docPr.GutterAtTop)
    docxsettingswriter.write_proof_state(docPr, builder)
    builder.write_val_if_true("w:formsDesign", viewOptions.forms_design)
    write_link(
        builder,
        "w:attachedTemplate",
        docPr.AttachedTemplate,
        writer.rel_types.attached_template,
    )
    builder.write_val_if_true("w:linkStyles", docPr.LinkStyles)

    if (
        docPr.StylePaneFormatFilterSettings.data
        != StylePaneFormatFilterSettings.StylePaneFormatFilterDefault
    ):
        builder.start_element("w:stylePaneFormatFilter")
        if compliance < OoxmlComplianceCore.IsoStrict:
            builder.write_attribute_string(
                docxsettingswriter.__val,
                formatterpal.int_to_str_x_4(docPr.StylePaneFormatFilterSettings.data),
            )

        if isIso:  # only for iso29500 and up
            docxsettingswriter.write_style_pane_format_filter_settings(
                builder, docPr.StylePaneFormatFilterSettings
            )

        builder.end_element()

    if docPr.StylePaneSortMethod != StylePaneSortMethod.Default:
        builder.write_val(
            "w:stylePaneSortMethod",
            formatterpal.int_to_str_x_4(
                styleconvertutil.style_pane_sort_method_to_int(docPr.StylePaneSortMethod)
            )
            if not isIso
            else docxdopenum.style_pane_sort_method_to_docx(docPr.StylePaneSortMethod),
        )

    builder.write_val(
        "w:documentType",
        docxdopenum.auto_format_document_type_to_docx(docPr.DocumentType),
    )

    mailMergePrWriter = DocxMailMergePrWriter()
    mailMergePrWriter.write(docPr.MailMergeSettings, writer)

    if docxsettingswriter.is_any_revision_view_disabled(docPr):
        builder.start_element("w:revisionView")
        builder.write_attribute("w:comments", docPr.ShowAnnotations)
        builder.write_attribute("w:formatting", docPr.ShowFormatting)
        builder.write_attribute("w:inkAnnotations", docPr.ShowInkAnnotations)
        builder.write_attribute("w:insDel", docPr.ShowInsertionsDeletions)
        builder.write_attribute("w:markup", docPr.ShowMarkup)
        builder.end_element()

    builder.write_val_if_true("w:trackRevisions", docPr.TrackRevisions)

    # WORDSNET-9070 To avoid accepting lot of golds we have to always write doNotTrackMoves in test mode.
    doNotTrackMoves = True
    if writer.save_options.write_do_not_track_moves_correctly:
        doNotTrackMoves = docPr.DoNotTrackMoves

    builder.write_val_if_true("w:doNotTrackMoves", doNotTrackMoves)
    builder.write_val_if_true("w:doNotTrackFormatting", docPr.DoNotTrackFormatting)

    write_document_protection(docPr.DocumentProtection, builder)
    builder.write_val_if_true(
        "w:autoFormatOverride", docPr.DocumentProtection.auto_format_override
    )
    builder.write_val_if_true("w:styleLockTheme", docPr.StyleLockTheme)
    builder.write_val_if_true("w:styleLockQFSet", docPr.StyleLockQuickFormatSet)
    builder.write_val("w:defaultTabStop", docPr.DefaultTabStop)

    istd = docPr.ClickTypeParaStyleIstd
    if istd != DocPr.ClickTypeParaStyleIstdDefault and doc.styles.get_by_istd(istd, False) is not None:
        builder.write_val("w:clickAndTypeStyle", writer.get_style_id(istd))
    istd = docPr.DefaultTableStyleIstd
    if istd != DocPr.DefaultTableStyleIstdDefault and doc.styles.get_by_istd(istd, False) is not None:
        builder.write_val("w:defaultTableStyle", writer.get_style_id(istd))

    builder.write_val_if_true("w:updateFields", docPr.UpdateFields)
    builder.write_val_if_true("w:forceUpgrade", docPr.ForceUpgrade)

    hyphenationOptions = docPr.HyphenationOptions
    builder.write_val_if_true("w:autoHyphenation", hyphenationOptions.auto_hyphenation)
    builder.write_val_if_positive(
        "w:consecutiveHyphenLimit", hyphenationOptions.consecutive_hyphen_limit
    )
    builder.write_val_if_not_default(
        "w:hyphenationZone",
        hyphenationOptions.hyphenation_zone,
        HyphenationOptions.HyphenationZoneDefault,
    )
    builder.write_val_if_true("w:doNotHyphenateCaps", not hyphenationOptions.hyphenate_caps)

    builder.write_val_if_true("w:showEnvelope", docPr.ShowEnvelope)
    builder.write_val_if_true("w:evenAndOddHeaders", docPr.EvenAndOddHeaders)

    bookFoldPrinting = docPr.MultiplePages == MultiplePagesType.BookFoldPrinting
    bookFoldPrintingReverse = docPr.MultiplePages == MultiplePagesType.BookFoldPrintingReverse

    builder.write_val_if_true("w:bookFoldRevPrinting", bookFoldPrintingReverse)
    builder.write_val_if_true("w:bookFoldPrinting", bookFoldPrinting)
    if bookFoldPrinting or bookFoldPrintingReverse:
        builder.write_val("w:bookFoldPrintingSheets", docPr.BookFoldPrintingSheets)

    builder.write_val_if_not_default(
        "w:drawingGridHorizontalSpacing",
        docPr.DrawingGridHorizontalSpacing,
        DocPr.DrawingGridHorizontalSpacingDefault,
    )
    builder.write_val_if_not_default(
        "w:drawingGridVerticalSpacing",
        docPr.DrawingGridVerticalSpacing,
        DocPr.DrawingGridVerticalSpacingDefault,
    )
    builder.write_val_if_not_default(
        "w:displayHorizontalDrawingGridEvery",
        docPr.DisplayHorizontalDrawingGridEvery,
        DocPr.DisplayHorizontalDrawingGridEveryDefault,
    )
    builder.write_val_if_not_default(
        "w:displayVerticalDrawingGridEvery",
        docPr.DisplayVerticalDrawingGridEvery,
        DocPr.DisplayVerticalDrawingGridEveryDefault,
    )
    # RK Note difference in DOCX name.
    builder.write_val_if_true(
        "w:doNotUseMarginsForDrawingGridOrigin", not docPr.UseMarginsForDrawingGridOrigin
    )
    if not docPr.UseMarginsForDrawingGridOrigin:
        builder.write_val_if_not_default(
            "w:drawingGridHorizontalOrigin",
            docPr.DrawingGridHorizontalOrigin,
            DocPr.DrawingGridHorizontalOriginDefault,
        )
        builder.write_val_if_not_default(
            "w:drawingGridVerticalOrigin",
            docPr.DrawingGridVerticalOrigin,
            DocPr.DrawingGridVerticalOriginDefault,
        )

    builder.write_val_if_true("w:doNotShadeFormData", docPr.DoNotShadeFormData)
    builder.write_val_if_true("w:noPunctuationKerning", not docPr.PunctuationKerning)
    builder.write_val(
        "w:characterSpacingControl",
        docxdopenum.kinsoku_justification_to_docx(docPr.CharacterSpacingType),
    )
    builder.write_val_if_true(
        "w:printTwoOnOne", docPr.MultiplePages == MultiplePagesType.TwoPagesPerSheet
    )
    builder.write_val_if_true("w:strictFirstAndLastChars", docPr.StrictFirstAndLastChars)

    nrxdocpropertieswriter.write_no_line_breaks(
        docPr,
        builder,
        "en-US"
        if docPr.NoLineBreaksLanguage == Language.LanguageNotSet
        else localeconverter.locale_to_docx_tag(int(docPr.NoLineBreaksLanguage)),
    )

    builder.write_val_if_true("w:doNotEmbedSmartTags", docPr.DoNotEmbedSmartTags)
    builder.write_val_if_true("w:showEnvelope", docPr.ShowEnvelope)
    builder.write_val_if_true("w:doNotValidateAgainstSchema", not docPr.ValidateAgainstSchema)
    builder.write_val_if_true("w:saveInvalidXml", docPr.SaveInvalidXml)
    builder.write_val_if_true("w:ignoreMixedContent", docPr.IgnoreMixedContent)
    builder.write_val_if_true("w:alwaysShowPlaceholderText", docPr.AlwaysShowPlaceholderText)
    builder.write_val_if_true("w:doNotDemarcateInvalidXml", docPr.DoNotUnderlineInvalidXml)
    builder.write_val_if_true("w:saveXmlDataOnly", docPr.SaveXmlDataOnly)
    builder.write_val_if_true("w:useXSLTWhenSaving", docPr.UseXsltWhenSaving)
    write_link(
        builder,
        "w:saveThroughXslt",
        docPr.SaveThroughXslt,
        writer.rel_types.save_through_xslt,
    )
    builder.write_val_if_true("w:showXMLTags", docPr.ShowXmlTags)
    builder.write_val_if_true("w:alwaysMergeEmptyNamespace", docPr.AlwaysMergeEmptyNamespace)
    writer.write_footnote_pr(docPr.FootnotePr, True)
    write_compat(docPr.CompatibilityOptions, builder, compliance)

    if writer.save_options.write_rsid_table:
        nrxsettingswriter.write_rsids(docPr, builder, SaveFormat.Docx)

    docxsettingswriter.write_doc_vars(doc.variables, builder)

    if docPr.MathProperties.is_non_default:  # at least one property is non default.
        # need to create mathPr section in the document.
        docxsettingswriter.write_math_properties(docPr.MathProperties, builder)

    if compliance == OoxmlComplianceCore.Ecma376:  # this element is removed from ISO29500 onward.
        builder.write_val_if_true(
            "w:uiCompat97To2003", docPr.CompatibilityOptions.ui_compat_97_to_2003
        )

    docxsettingswriter.write_theme_font_lang(docPr.ThemeFontLanguages, builder)

    # WORDSNET-4961 andrnosk: Add this section to make the document editable in MS Word Web App.
    if writer.save_options.write_clr_scheme_mapping:
        write_clr_scheme_mapping(builder)

    if writer.save_options.write_word_count_option:
        builder.write_val_if_true(
            "w:doNotIncludeSubdocsInStats", docPr.DoNotIncludeSubDocsInStats
        )

    builder.write_val_if_true("w:doNotEmbedSmartTags", docPr.DoNotEmbedSmartTags)
    builder.write_val_if_true("w:doNotAutoCompressPictures", docPr.DoNotAutoCompressPictures)

    if compliance < OoxmlComplianceCore.IsoStrict:
        nrxshapedefaultswriter.write(builder, writer.save_info, False)
        nrxshapedefaultswriter.write(builder, writer.save_info, True)

    if isIso:
        builder.write_val_if_true("w14:discardImageEditingData", docPr.DiscardImageEditingData)
        if docPr.DefaultImageDpi > 0:
            builder.write_element_with_attributes(
                "w14:defaultImageDpi", "w14:val", docPr.DefaultImageDpi
            )
        if writer.save_options.write_w_14_doc_id:
            builder.write_element_with_attributes("w14:docId", "w14:val", docPr.DocId)
        builder.write_val_if_true("w15:chartTrackingRefBased", docPr.ChartTrackingRefBased)
        builder.write_element_with_attributes("w15:docId", "w15:val", docPr.DocumentSetId)

    builder.end_document()  # w:settings
    writer.pop_builder()


def write_link(builder: DocxBuilder, elementName: str, value: str, relType: str) -> None:
    if stringutil.has_chars(value):
        # RK This value is escaped when adding to relationships.
        relId = builder.part.rels.add(relType, value, True)
        builder.start_element(elementName)
        builder.write_attribute_string("r:id", relId)
        builder.end_element()