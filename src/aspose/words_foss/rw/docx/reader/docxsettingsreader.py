from __future__ import annotations
from aspose.words_foss.rw.docx.reader.docxsettingsreader_partial_part_1 import read_footnote_pr
from aspose.words_foss.rw.docx.reader.docxsettingsreader_partial_part_2 import read_compat, read_math_properties
from aspose.words_foss.rw.docx.reader.docxsettingsreader_partial_part_3 import read
from aspose.words_foss.model.nrx import docxdopenum
from aspose.foundation.base.language import Language
from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.settings.documentprotection import DocumentProtection
from aspose.words_foss.model.settings.stylepaneformatfiltersettings import StylePaneFormatFilterSettings
from aspose.words_foss.model.settings.themefontlanguages import ThemeFontLanguages
from aspose.words_foss.model.settings.viewoptions import ViewOptions
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxsettingsreader_partial_part_1
    from aspose.words_foss.rw.docx.reader import docxsettingsreader_partial_part_2
    from aspose.words_foss.rw.docx.reader import docxsettingsreader_partial_part_3
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.settings.customcompatibilitysetting import CustomCompatibilitySetting
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.settings.passwordhash import PasswordHash
    from aspose.words_foss.model.document.variablecollection import VariableCollection
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CustomCompatibilitySetting = _lazy_import(globals(), 'CustomCompatibilitySetting', 'aspose.words_foss.model.settings.customcompatibilitysetting', 'CustomCompatibilitySetting')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    PasswordHash = _lazy_import(globals(), 'PasswordHash', 'aspose.words_foss.model.settings.passwordhash', 'PasswordHash')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def read_attached_schema_library(xmlReader: NrxXmlReader, docPr: DocPr) -> None:
    from aspose.words_foss.model.document.xmlnamespace import XmlNamespace
    uri = None
    manifestLocation = None
    schemaLanguage = None
    schemaLocation = None
    while xmlReader.read_child("schemaLibrary"):
        if xmlReader.local_name == "schema":
            while xmlReader.move_to_next_attribute():
                local = xmlReader.local_name
                if local == "uri":
                    uri = xmlReader.value
                elif local == "manifestLocation":
                    manifestLocation = xmlReader.value
                elif local == "schemaLanguage":
                    schemaLanguage = xmlReader.value
                elif local == "schemaLocation":
                    schemaLocation = xmlReader.value
                else:
                    xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, xmlReader.value)
            xmlNamespace = XmlNamespace(uri, manifestLocation, schemaLanguage, schemaLocation)
            docPr.XmlNamespaces.add(xmlNamespace)
        else:
            xmlReader.ignore_element()


def read_custom_compatibility_setting(compat: CompatibilityOptions, xmlReader: NrxXmlReader, cInfo: OoxmlComplianceInfo) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_custom_compatibility_setting(compat, xmlReader, cInfo) is not _fast_paths.DECLINED:
            return
    _read_custom_compatibility_setting_port(compat, xmlReader, cInfo)

def _read_custom_compatibility_setting_port(compat: CompatibilityOptions, xmlReader: NrxXmlReader, cInfo: OoxmlComplianceInfo) -> None:
    name = ""
    uri = ""
    val = ""
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "name":
            name = xmlReader.value
        elif local == "uri":
            uri = xmlReader.value
        elif local == "val":
            val = xmlReader.value
        else:
            # We don't know this attribute. Skip it.
            xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)
    cInfo.mark_as_iso_transitional()
    if name == "compatibilityMode":
        compat.msw_version = OoxmlComplianceInfo.ms_word_version_from_compatibility_mode(val)
    compat.custom_compatibility_settings.add(CustomCompatibilitySetting(name, uri, val))


def read_document_protection(xmlReader: NrxXmlReader, docProt: DocumentProtection, cInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "edit":
            docProt.edit = docxdopenum.docx_to_protection_type(xmlReader.value)
        elif local == "formatting":
            docProt.formatting = xmlReader.value_as_bool
        elif local == "enforcement":
            docProt.enforcement = xmlReader.value_as_bool
        else:
            read_password_hash_attr(xmlReader, docProt.password_hash, cInfo)


def read_no_line_breaks(xmlReader: NrxXmlReader, docPr: DocPr) -> str:
    value = ""
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "val":
            value = xmlReader.value
        elif local == "lang":
            docPr.NoLineBreaksLanguage = Language(localeconverter.docx_tag_to_locale(xmlReader.value))
        else:
            # We don't know this attribute. Skip it.
            xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, xmlReader.value)
    return value


def read_password_hash_attr(xmlReader: NrxXmlReader, passwordHash: PasswordHash, cInfo: OoxmlComplianceInfo) -> None:
    local = xmlReader.local_name
    if local == "cryptProviderType":
        # RK This can be "rsaAES" or "rsaFull" according to the spec.
        # I don't understand what this can be used for, lets ignore.
        pass
    elif local == "cryptAlgorithmClass":
        # RK In current OOXML spec this can only be "hash". Lets ignore.
        pass
    elif local == "cryptAlgorithmType":
        # RK In the current OOXML spec this can only be "typeAny". Lets ignore.
        pass
    elif local == "cryptAlgorithmSid":
        passwordHash.CryptAlgorithmSid = xmlReader.value_as_int
    elif local == "algorithmName":
        cInfo.mark_as_iso_transitional()
        passwordHash.CryptAlgorithmSid = PasswordHash.crypt_algorithm_sid_from_algorithm_name(xmlReader.value)
    elif local == "cryptSpinCount":
        passwordHash.CryptSpinCount = xmlReader.value_as_int
    elif local == "spinCount":
        # ISO 29500 defined attribute.
        cInfo.mark_as_iso_transitional()
        passwordHash.CryptSpinCount = xmlReader.value_as_int
    elif local == "hash":
        passwordHash.Hash = try_convert_from_base_64(xmlReader)
    elif local == "hashValue":
        # ISO 29500 defined attribute.
        cInfo.mark_as_iso_transitional()
        passwordHash.Hash = try_convert_from_base_64(xmlReader)
    elif local == "salt":
        passwordHash.Salt = try_convert_from_base_64(xmlReader)
    elif local == "saltValue":
        # ISO 29500 defined attribute.
        cInfo.mark_as_iso_transitional()
        passwordHash.Salt = try_convert_from_base_64(xmlReader)
    else:
        xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, xmlReader.local_name)
        # Do nothing.


def read_proof_state(xmlReader: NrxXmlReader, docPr: DocPr) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "spelling":
            docPr.ProofStateSpelling = docxdopenum.docx_to_proof_state(xmlReader.value)
        elif local == "grammar":
            docPr.ProofStateGrammar = docxdopenum.docx_to_proof_state(xmlReader.value)
        else:
            # We don't know this attribute. Skip it.
            xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)


def read_revision_view(xmlReader: NrxXmlReader, docPr: DocPr) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "comments":
            docPr.ShowAnnotations = xmlReader.value_as_bool
        elif local == "formatting":
            docPr.ShowFormatting = xmlReader.value_as_bool
        elif local == "inkAnnotations":
            docPr.ShowInkAnnotations = xmlReader.value_as_bool
        elif local == "insDel":
            docPr.ShowInsertionsDeletions = xmlReader.value_as_bool
        elif local == "markup":
            docPr.ShowMarkup = xmlReader.value_as_bool
        else:
            xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)


def read_style_pane_format_filter_settings(xmlReader: NrxXmlReader, settings: StylePaneFormatFilterSettings, complianceInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.move_to_next_attribute():
        is_unknown_attribute = False
        local = xmlReader.local_name
        if local == "allStyles":
            settings.all_styles = xmlReader.value_as_bool
        elif local == "alternateStyleNames":
            settings.alternate_style_names = xmlReader.value_as_bool
        elif local == "clearFormatting":
            settings.clear_formatting = xmlReader.value_as_bool
        elif local == "customStyles":
            settings.custom_styles = xmlReader.value_as_bool
        elif local == "directFormattingOnNumbering":
            settings.direct_formatting_on_numbering = xmlReader.value_as_bool
        elif local == "directFormattingOnParagraphs":
            settings.direct_formatting_on_paragraphs = xmlReader.value_as_bool
        elif local == "directFormattingOnRuns":
            settings.direct_formatting_on_runs = xmlReader.value_as_bool
        elif local == "directFormattingOnTables":
            settings.direct_formatting_on_tables = xmlReader.value_as_bool
        elif local == "headingStyles":
            settings.heading_styles = xmlReader.value_as_bool
        elif local == "latentStyles":
            settings.latent_styles = xmlReader.value_as_bool
        elif local == "numberingStyles":
            settings.numbering_styles = xmlReader.value_as_bool
        elif local == "stylesInUse":
            settings.styles_in_use = xmlReader.value_as_bool
        elif local == "tableStyles":
            settings.table_styles = xmlReader.value_as_bool
        elif local == "top3HeadingStyles":
            settings.top_3_heading_styles = xmlReader.value_as_bool
        elif local == "visibleStyles":
            settings.visible_styles = xmlReader.value_as_bool
        else:
            # We don't know this attribute. Skip it.
            is_unknown_attribute = True
            xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, xmlReader.value)

        if not is_unknown_attribute:
            complianceInfo.mark_as_iso_transitional()


def read_theme_font_lang(xmlReader: NrxXmlReader, languages: ThemeFontLanguages) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "bidi":
            languages.Bidi = Language(localeconverter.docx_tag_to_locale(xmlReader.value))
        elif local == "eastAsia":
            languages.EastAsia = Language(localeconverter.docx_tag_to_locale(xmlReader.value))
        elif local == "val":
            languages.Latin = Language(localeconverter.docx_tag_to_locale(xmlReader.value))
        else:
            xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)


def read_vars(xmlReader: NrxXmlReader, vars: VariableCollection) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_vars(xmlReader, vars) is not _fast_paths.DECLINED:
            return
    _read_vars_port(xmlReader, vars)

def _read_vars_port(xmlReader: NrxXmlReader, vars: VariableCollection) -> None:
    while xmlReader.read_child("docVars"):
        local = xmlReader.local_name
        if local == "docVar":
            name = None
            val = None
            while xmlReader.move_to_next_attribute():
                attr = xmlReader.local_name
                if attr == "name":
                    name = xmlReader.value
                elif attr == "val":
                    # WORDSNET-9275/9830/11735
                    val = (xmlReader.value
                           .replace("_x000d_", "\r")
                           .replace("_x000D_", "\r")
                           .replace("_x000b_", "\v")
                           .replace("_x000B_", "\v"))
                else:
                    # We don't know this attribute. Skip it.
                    xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)
            if name is not None:
                vars.add(name, val)
        elif local == "docVars":
            # WORDSNET-6248 Nested 'docVars' elements.
            # MS Word loads file successfully and has access to variables so we have to read it.
            read_vars(xmlReader, vars)
        else:
            xmlReader.ignore_element()


def read_write_protection(xmlReader: NrxXmlReader, docPr: DocPr, ciInfo: OoxmlComplianceInfo) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "recommended":
            docPr.WriteProtection.read_only_recommended = xmlReader.value_as_bool
        else:
            read_password_hash_attr(xmlReader, docPr.WriteProtection.password_hash, ciInfo)


def read_zoom(xmlReader: DocxXmlReader, viewOptions: ViewOptions) -> None:
    while xmlReader.move_to_next_attribute():
        local = xmlReader.local_name
        if local == "val":
            viewOptions.zoom_type = docxdopenum.docx_to_zoom_type(xmlReader.value)
        elif local == "percent":
            viewOptions.zoom_percent = NrxXmlReader.xml_to_percent(xmlReader.value, xmlReader.compliance_info)
        else:
            # We don't know this attribute. Skip it.
            xmlReader.warn(WarningType.MinorFormattingLoss, WarningSource.Docx, xmlReader.local_name)


def try_convert_from_base_64(xmlReader: NrxXmlReader) -> list[int]:
    base64String = xmlReader.value
    data = stringutil.convert_from_base_64_safe(base64String)

    if len(data) == 0:
        # WORDSNET-27395 We have to inform the user that the password to protect the document is corrupted.
        xmlReader.warn(WarningType.UnexpectedContent, WarningSource.Docx, warningstrings.UnexpectedBase64)

        return None

    return data