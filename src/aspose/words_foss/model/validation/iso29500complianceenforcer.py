from __future__ import annotations
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.settings.compatibilityoptions import CompatibilityOptions
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.document.warningstrings import Iso29500CompliancePageBorderArtChanged
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.settings.customcompatibilitysetting import CustomCompatibilitySetting
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.borders.pageborderart import PageBorderArt
    from aspose.words_foss.model.borders.pageborderartrepository import get_ecma_376_border_art
    from aspose.words_foss.model.borders.pageborderartrepository import get_iso_29500_border_art
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CustomCompatibilitySetting = _lazy_import(globals(), 'CustomCompatibilitySetting', 'aspose.words_foss.model.settings.customcompatibilitysetting', 'CustomCompatibilitySetting')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    PageBorderArt = _lazy_import(globals(), 'PageBorderArt', 'aspose.words_foss.model.borders.pageborderart', 'PageBorderArt')
    get_ecma_376_border_art = _lazy_import(globals(), 'get_ecma_376_border_art', 'aspose.words_foss.model.borders.pageborderartrepository', 'get_ecma_376_border_art')
    get_iso_29500_border_art = _lazy_import(globals(), 'get_iso_29500_border_art', 'aspose.words_foss.model.borders.pageborderartrepository', 'get_iso_29500_border_art')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class Iso29500ComplianceEnforcer:

    def __init__(self, saveOptions: SaveOptions, warningCallback: IWarningCallback, cinfo: OoxmlComplianceInfo) -> None:
        ooxml_save_options = saveOptions if isinstance(saveOptions, OoxmlSaveOptions) else None
        self.__compliance: OoxmlComplianceCore = OoxmlComplianceInfo.get_compliance(cinfo, ooxml_save_options)
        self.__is_compliance_set_by_user: bool = (ooxml_save_options is not None) and ooxml_save_options.user_set_compliance
        self.__warning_callback: IWarningCallback = warningCallback

    def enforce_compliant_border_line_style(self, border: Border) -> None:
        if border.is_page_border_art:
            border.line_style = self.get_compliant_line_style(border.line_style)

    def enforce_section_compliance(self, sections: Section) -> None:
        self.enforce_compliant_border_line_style(sections.sect_pr.border_top)
        self.enforce_compliant_border_line_style(sections.sect_pr.border_bottom)
        self.enforce_compliant_border_line_style(sections.sect_pr.border_left)
        self.enforce_compliant_border_line_style(sections.sect_pr.border_right)

    def get_compliant_line_style(self, lineStyle: LineStyle) -> LineStyle:
        result = lineStyle
        if self.is_iso_29500:
            # The following enumeration values were removed from the ST_Border simple type (§17.18.2):
            # tribal1, tribal2, tribal3, tribal4, tribal5, tribal6
            # so we need to map them to something when saving to ISO29500
            result = LineStyle(int(get_iso_29500_border_art(PageBorderArt(int(lineStyle)))))
        elif PageBorderArt(int(lineStyle)) >= PageBorderArt.Earth3:
            # The following enumeration values were added to the ST_Border simple type (§17.18.2):
            # earth3, triangle1, triangle2, triangleCircle1, triangleCircle2, shapes1, shapes2, custom
            # so we need to map them to something when saving to pre-ISO29500 formats.
            border_art = PageBorderArt(int(lineStyle))
            if border_art == PageBorderArt.Earth3:
                result = LineStyle(int(PageBorderArt.Earth2))
            elif border_art == PageBorderArt.Custom:
                result = LineStyle(int(PageBorderArt.TwistedLines1))
            else:
                result = LineStyle(int(get_ecma_376_border_art(border_art)))

        if result != lineStyle:
            self.warn(WarningType.MinorFormattingLoss, Iso29500CompliancePageBorderArtChanged)

        return result

    @staticmethod
    def get_target_compatibility_option_value(upgradeForIsoStrict: bool, mswVersion: MsWordVersionCore) -> str:
        # Force value to be 1 when upgrade for IsoStrict.
        if upgradeForIsoStrict:
            return "1"

        # For certain document versions write 0 if value is unspecified.
        if ((mswVersion == MsWordVersionCore.Word2007) or
                (mswVersion == MsWordVersionCore.Word2010) or
                (mswVersion == MsWordVersionCore.Unspecified)):
            return "0"

        # Write 1 if value is unspecified.
        return "1"

    @property
    def is_iso_29500(self) -> bool:
        return self.__compliance != OoxmlComplianceCore.Ecma376

    def update_compatibility_options(self, co: CompatibilityOptions) -> None:
        # Update the compatibility options to prevent showing Compatibility Mode info in MS Word 2013
        # on saving as Strict OOXML. Strict OOXML is supported since MS Word 2013.
        upgrade_for_iso_strict = (self.__is_compliance_set_by_user and
                                  (co.msw_version < MsWordVersionCore.Word2013) and
                                  (self.__compliance == OoxmlComplianceCore.IsoStrict))
        if upgrade_for_iso_strict:
            co.msw_version = MsWordVersionCore.Word2013

        schema_uri = "http://schemas.microsoft.com/office/word"

        # WORDSNET-4777 Add compatibilityMode in order to suppress "Compatibility Mode" ribbon in MS Word.
        if co.msw_version >= MsWordVersionCore.Word2003:
            self.verify_existence_or_set_property(
                co, "compatibilityMode", schema_uri,
                formatterpal.int_to_str(int(co.msw_version)), upgrade_for_iso_strict)

        if self.is_iso_29500 or (co.msw_version >= MsWordVersionCore.Word2013):
            # Without these MS Word 2013 turns compatibility mode on the document.

            # WORDSNET-13797 Do not force this setting to be 1 for Word2007 files unless we explicitly upgrade to ISO Strict.
            override_table_style_font_size_and_justification = self.get_target_compatibility_option_value(
                upgrade_for_iso_strict, co.msw_version)

            self.verify_existence_or_set_property(
                co, "overrideTableStyleFontSizeAndJustification", schema_uri,
                override_table_style_font_size_and_justification, upgrade_for_iso_strict)

            self.verify_existence_or_set_property(co, "enableOpenTypeFeatures", schema_uri, "1", upgrade_for_iso_strict)
            self.verify_existence_or_set_property(co, "doNotFlipMirrorIndents", schema_uri, "1", upgrade_for_iso_strict)
            self.verify_existence_or_set_property(co, "differentiateMultirowTableHeaders", schema_uri, "1", upgrade_for_iso_strict)

    @staticmethod
    def verify_existence_or_set_property(co: CompatibilityOptions, propertyName: str, uri: str, value: str, setProperty: bool) -> None:
        setting = co.custom_compatibility_settings[propertyName]

        if setting is None:
            co.custom_compatibility_settings.add(CustomCompatibilitySetting(propertyName, uri, value))
        elif setProperty:
            setting.value = value

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.__warning_callback is not None:
            self.__warning_callback.warning(WarningInfo(warningType, WarningSource.Docx, description))