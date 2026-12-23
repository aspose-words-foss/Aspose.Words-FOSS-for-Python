from __future__ import annotations
from aspose.words_foss.model.nrx.docxdopenum import docx_to_auto_format_document_type, docx_to_kinsoku_justification, docx_to_style_pane_sort_method, docx_to_view_type
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.docx.reader.docxsettingsreader_partial_part_1 import read_footnote_pr
from aspose.words_foss.rw.docx.reader.docxsettingsreader_partial_part_2 import read_compat, read_math_properties
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.settings.stylepaneformatfiltersettings import StylePaneFormatFilterSettings
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.settings.viewtype import ViewType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ViewType = _lazy_import(globals(), 'ViewType', 'aspose.words_foss.model.settings.viewtype', 'ViewType')


def read(reader: 'DocxDocumentReaderBase') -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_settings(reader) is not _fast_paths.DECLINED:
            return
    _read_settings_port(reader)

def _read_settings_port(reader: 'DocxDocumentReaderBase') -> None:
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss.rw.docx.reader import docxsettingsreader
    from aspose.words_foss.rw.nrx.reader import nrxsettingsreader
    from aspose.words_foss.rw.nrx.reader import nrxshapedefaultsreader
    from aspose.words_foss.model.nrx import nrxxmlutil

    xmlReader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.settings)
    if xmlReader is None:
        return

    doc = reader.document

    docPr = doc.doc_pr
    viewOptions = docPr.ViewOptions
    compat = docPr.CompatibilityOptions
    hyphenationOptions = docPr.HyphenationOptions
    complianceInfo = reader.compliance_info

    # Need to set some defaults here.
    docPr.PunctuationKerning = True
    viewOptions.view_type = ViewType.PageLayout

    while xmlReader.read_child("settings"):  # w:settings
        localName = xmlReader.local_name
        if localName == "doNotIncludeSubdocsInStats":
            docPr.DoNotIncludeSubDocsInStats = xmlReader.read_bool_val()
        elif localName == "writeProtection":
            docxsettingsreader.read_write_protection(xmlReader, docPr, reader.compliance_info)
        elif localName == "alwaysMergeEmptyNamespace":
            docPr.AlwaysMergeEmptyNamespace = xmlReader.read_bool_val()
        elif localName == "alwaysShowPlaceholderText":
            docPr.AlwaysShowPlaceholderText = xmlReader.read_bool_val()
        elif localName == "autoFormatOverride":
            docPr.DocumentProtection.auto_format_override = xmlReader.read_bool_val()
        elif localName in ("bookFoldPrinting", "bookFoldRevPrinting", "mirrorMargins", "printTwoOnOne"):
            nrxsettingsreader.read_multiple_pages_type(reader, docPr)
        elif localName == "bookFoldPrintingSheets":
            docPr.BookFoldPrintingSheets = xmlReader.read_int_val()
        elif localName == "embedSystemFonts":
            docPr.EmbedSystemFonts = xmlReader.read_bool_val()
        elif localName == "printFractionalCharacterWidth":
            docPr.PrintFractionalCharacterWidth = xmlReader.read_bool_val()
        elif localName == "printPostScriptOverText":
            docPr.PrintPostScriptOverText = xmlReader.read_bool_val()
        elif localName == "removePersonalInformation":
            docPr.RemovePersonalInformation = xmlReader.read_bool_val()
        elif localName == "removeDateAndTime":
            docPr.RemoveDateAndTime = xmlReader.read_bool_val()
        elif localName == "showEnvelope":
            docPr.ShowEnvelope = xmlReader.read_bool_val()
        elif localName == "doNotValidateAgainstSchema":
            docPr.ValidateAgainstSchema = not xmlReader.read_bool_val()
        elif localName == "saveInvalidXml":
            # Note DOCX name difference.
            docPr.SaveInvalidXml = xmlReader.read_bool_val()
        elif localName == "saveXmlDataOnly":
            docPr.SaveXmlDataOnly = xmlReader.read_bool_val()
        elif localName == "showXMLTags":
            docPr.ShowXmlTags = xmlReader.read_bool_val()
        elif localName == "ignoreMixedContent":
            docPr.IgnoreMixedContent = xmlReader.read_bool_val()
        elif localName == "useXSLTWhenSaving":
            docPr.UseXsltWhenSaving = xmlReader.read_bool_val()
        elif localName == "saveThroughXslt":
            # Note DOCX name difference.
            docPr.SaveThroughXslt = reader.get_relationship_target(xmlReader.read_id())
        elif localName == "view":
            viewOptions.view_type = docx_to_view_type(xmlReader.read_val())
        elif localName == "zoom":
            docxsettingsreader.read_zoom(xmlReader, viewOptions)
        elif localName == "doNotDisplayPageBoundaries":
            viewOptions.do_not_display_page_boundaries = xmlReader.read_bool_val()
        elif localName == "displayBackgroundShape":
            viewOptions.display_background_shape = xmlReader.read_bool_val()
        elif localName == "printFormsData":
            docPr.PrintFormsData = xmlReader.read_bool_val()
        elif localName == "embedTrueTypeFonts":
            docPr.EmbedTrueTypeFonts = xmlReader.read_bool_val()
        elif localName == "saveSubsetFonts":
            docPr.SaveSubsetFonts = xmlReader.read_bool_val()
        elif localName == "saveFormsData":
            docPr.SaveFormsData = xmlReader.read_bool_val()
        elif localName == "alignBordersAndEdges":
            docPr.AlignBordersAndEdges = xmlReader.read_bool_val()
        elif localName == "bordersDoNotSurroundHeader":
            docPr.BordersDoNotSurroundHeader = xmlReader.read_bool_val()
        elif localName == "bordersDoNotSurroundFooter":
            docPr.BordersDoNotSurroundFooter = xmlReader.read_bool_val()
        elif localName == "doNotDemarcateInvalidXml":
            docPr.DoNotUnderlineInvalidXml = xmlReader.read_bool_val()
        elif localName == "doNotEmbedSmartTags":
            docPr.DoNotEmbedSmartTags = xmlReader.read_bool_val()
        elif localName == "gutterAtTop":
            docPr.GutterAtTop = xmlReader.read_bool_val()
        elif localName == "proofState":
            docxsettingsreader.read_proof_state(xmlReader, docPr)
        elif localName == "formsDesign":
            viewOptions.forms_design = xmlReader.read_bool_val()
        elif localName == "attachedTemplate":
            docPr.AttachedTemplate = reader.get_relationship_target(xmlReader.read_id())
        elif localName == "linkStyles":
            docPr.LinkStyles = xmlReader.read_bool_val()
        elif localName == "documentType":
            docPr.DocumentType = docx_to_auto_format_document_type(xmlReader.read_val())
        elif localName == "mailMerge":
            docxreaderfactory.mail_merge_pr_reader().read(reader, docPr.MailMergeSettings)
        elif localName == "mathPr":
            read_math_properties(xmlReader, docPr.MathProperties, complianceInfo)
        elif localName == "styleLockQFSet":
            docPr.StyleLockQuickFormatSet = xmlReader.read_bool_val()
        elif localName == "styleLockTheme":
            docPr.StyleLockTheme = xmlReader.read_bool_val()
        elif localName == "stylePaneFormatFilter":
            elValue = xmlReader.read_val()
            if stringutil.has_chars(elValue):
                docPr.StylePaneFormatFilterSettings.data = nrxxmlutil.hex_to_int(elValue)

            docPr.StylePaneFormatFilterSettings = StylePaneFormatFilterSettings(
                docPr.StylePaneFormatFilterSettings.data)
            docxsettingsreader.read_style_pane_format_filter_settings(
                xmlReader, docPr.StylePaneFormatFilterSettings, xmlReader.compliance_info)
        elif localName == "stylePaneSortMethod":
            docPr.StylePaneSortMethod = docx_to_style_pane_sort_method(
                xmlReader.read_val(), reader.compliance_info)
        elif localName == "trackRevisions":
            docPr.TrackRevisions = xmlReader.read_bool_val()
        elif localName == "doNotTrackMoves":
            docPr.DoNotTrackMoves = xmlReader.read_bool_val()
        elif localName == "doNotTrackFormatting":
            docPr.DoNotTrackFormatting = xmlReader.read_bool_val()
        elif localName == "documentProtection":
            docxsettingsreader.read_document_protection(
                xmlReader, docPr.DocumentProtection, reader.compliance_info)
        elif localName == "defaultTabStop":
            docPr.DefaultTabStop = xmlReader.read_val_as_twips(complianceInfo)
        elif localName == "autoHyphenation":
            hyphenationOptions.auto_hyphenation = xmlReader.read_bool_val()
        elif localName == "consecutiveHyphenLimit":
            hyphenationOptions.set_consecutive_hyphen_limit_safe(xmlReader.read_int_val())
        elif localName == "hyphenationZone":
            hyphenationOptions.set_hyphenation_zone_safe(xmlReader.read_val_as_twips(complianceInfo))
        elif localName == "doNotHyphenateCaps":
            hyphenationOptions.hyphenate_caps = not xmlReader.read_bool_val()
        elif localName == "evenAndOddHeaders":
            docPr.EvenAndOddHeaders = xmlReader.read_bool_val()
        elif localName == "drawingGridHorizontalSpacing":
            docPr.DrawingGridHorizontalSpacing = xmlReader.read_val_as_twips(complianceInfo)
        elif localName == "drawingGridVerticalSpacing":
            docPr.DrawingGridVerticalSpacing = xmlReader.read_val_as_twips(complianceInfo)
        elif localName == "displayHorizontalDrawingGridEvery":
            docPr.DisplayHorizontalDrawingGridEvery = xmlReader.read_int_val()
        elif localName == "displayVerticalDrawingGridEvery":
            docPr.DisplayVerticalDrawingGridEvery = xmlReader.read_int_val()
        elif localName == "doNotUseMarginsForDrawingGridOrigin":
            docPr.UseMarginsForDrawingGridOrigin = not xmlReader.read_bool_val()
        elif localName == "drawingGridHorizontalOrigin":
            docPr.DrawingGridHorizontalOrigin = xmlReader.read_val_as_twips(complianceInfo)
        elif localName == "drawingGridVerticalOrigin":
            docPr.DrawingGridVerticalOrigin = xmlReader.read_val_as_twips(complianceInfo)
        elif localName == "doNotShadeFormData":
            docPr.DoNotShadeFormData = xmlReader.read_bool_val()
        elif localName == "noPunctuationKerning":
            docPr.PunctuationKerning = not xmlReader.read_bool_val()
        elif localName == "characterSpacingControl":
            docPr.CharacterSpacingType = docx_to_kinsoku_justification(xmlReader.read_val())
        elif localName == "strictFirstAndLastChars":
            docPr.StrictFirstAndLastChars = xmlReader.read_bool_val()
        elif localName == "noLineBreaksAfter":
            docPr.NoLineBreaksAfter = docxsettingsreader.read_no_line_breaks(xmlReader, docPr)
        elif localName == "noLineBreaksBefore":
            docPr.NoLineBreaksBefore = docxsettingsreader.read_no_line_breaks(xmlReader, docPr)
        elif localName in ("footnotePr", "endnotePr"):
            read_footnote_pr(reader, xmlReader.local_name, docPr.FootnotePr)
        elif localName == "compat":
            read_compat(xmlReader, compat, reader.compliance_info)
        elif localName == "docVars":
            docxsettingsreader.read_vars(xmlReader, doc.variables)
        elif localName == "uiCompat97To2003":
            compat.ui_compat_97_to_2003 = xmlReader.read_bool_val()
        elif localName == "revisionView":
            docxsettingsreader.read_revision_view(xmlReader, docPr)
        elif localName == "themeFontLang":
            docxsettingsreader.read_theme_font_lang(xmlReader, docPr.ThemeFontLanguages)
        elif localName == "clrSchemeMapping":
            # We do not read this element but write ClrSchemeMapping with default values to Settings.
            xmlReader.ignore_element_no_warn()
        elif localName == "attachedSchema":
            docPr.XmlSchemaReferences.add(xmlReader.read_val(), None)
        elif localName == "schemaLibrary":
            docxsettingsreader.read_attached_schema_library(xmlReader, docPr)
        elif localName == "hideSpellingErrors":
            docPr.HideSpellingErrors = xmlReader.read_bool_val()
        elif localName == "hideGrammaticalErrors":
            docPr.HideGrammaticalErrors = xmlReader.read_bool_val()
        elif localName in ("shapeDefaults", "hdrShapeDefaults"):
            nrxshapedefaultsreader.read(xmlReader, reader.ConnectorRules)
        elif localName in ("decimalSymbol", "listSeparator"):
            # Word ignores these elements and always reads the system locale settings
            # to get the values of the radix point symbol and the list item separator.
            xmlReader.ignore_element_no_warn()
        elif localName == "savePreviewPicture":
            # Looks like MS Word just removes this option (and a thumbnail), so ignore it.
            xmlReader.ignore_element_no_warn()
        elif localName == "clickAndTypeStyle":
            reader.ClickAndTypeStyleId = xmlReader.read_val()
        elif localName == "defaultTableStyle":
            reader.DefaultTableStyleId = xmlReader.read_val()
        elif localName == "doNotAutoCompressPictures":
            docPr.DoNotAutoCompressPictures = xmlReader.read_bool_val()
        elif localName == "updateFields":
            docPr.UpdateFields = xmlReader.read_bool_val()
        elif localName == "forceUpgrade":
            docPr.ForceUpgrade = xmlReader.read_bool_val()
        elif localName == "chartTrackingRefBased":  # w15:chartTrackingRefBased
            complianceInfo.is_docx_extensions = True
            docPr.ChartTrackingRefBased = xmlReader.read_bool_val()
        elif localName == "docId":
            if xmlReader.namespace_uri == DocxNamespaces.get_namespace(
                    DocxNamespace.W15Markup,
                    complianceInfo.compliance == OoxmlComplianceCore.IsoStrict):
                complianceInfo.is_docx_extensions = True
                docPr.DocumentSetId = xmlReader.read_val()
            elif xmlReader.namespace_uri == DocxNamespaces.get_namespace(
                    DocxNamespace.W14Markup,
                    complianceInfo.compliance == OoxmlComplianceCore.IsoStrict):
                complianceInfo.is_docx_extensions = True
                docPr.DocId = xmlReader.read_val()
            else:
                xmlReader.ignore_element()
        elif localName == "discardImageEditingData":  # w14:discardImageEditingData
            complianceInfo.is_docx_extensions = True
            docPr.DiscardImageEditingData = xmlReader.read_bool_val()
        elif localName == "defaultImageDpi":  # w14:defaultImageDpi
            complianceInfo.is_docx_extensions = True
            docPr.DefaultImageDpi = xmlReader.read_int_val()
        elif localName == "rsids":
            nrxsettingsreader.read_rsids(xmlReader, docPr)
        else:
            xmlReader.ignore_element()

    reader.restore_part_reader()
