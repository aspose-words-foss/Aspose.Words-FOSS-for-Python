from __future__ import annotations

from typing import overload

from aspose.words_foss.model.saving.saveoptions import SaveOptions
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.saving.ooxmlcompliance import OoxmlCompliance
    from aspose.words_foss.model.saving.compressionlevel import CompressionLevel
    from aspose.words_foss.model.saving.zip64mode import Zip64Mode
    from aspose.words_foss.model.saving.digitalsignaturedetails import DigitalSignatureDetails
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    OoxmlCompliance = _lazy_import(globals(), 'OoxmlCompliance', 'aspose.words_foss.model.saving.ooxmlcompliance', 'OoxmlCompliance')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.words_foss.model.saving.compressionlevel', 'CompressionLevel')
    Zip64Mode = _lazy_import(globals(), 'Zip64Mode', 'aspose.words_foss.model.saving.zip64mode', 'Zip64Mode')


class OoxmlSaveOptions(SaveOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, saveFormat: SaveFormat, /) -> None: ...
    def __init__(self, saveFormat: SaveFormat = ..., /) -> None:
        super().__init__()
        self.__save_format: SaveFormat = SaveFormat.Unknown
        self.__compliance_core: OoxmlComplianceCore = OoxmlComplianceCore.Ecma376
        self.__compression_level: CompressionLevel = CompressionLevel.Normal
        self.__convert_dml_picture_to_vml: bool = False
        self.__digital_signature_details: DigitalSignatureDetails | None = None
        self.__keep_legacy_control_chars: bool = False
        self.__password: str | None = None
        self.__user_set_compliance: bool = False
        self.__write_2019_latent_style: bool = False
        self.__write_clr_scheme_mapping: bool = False
        self.__write_do_not_track_moves_correctly: bool = False
        self.__write_extended_ids: bool = False
        self.__write_latent_styles: bool = False
        self.__write_word_count_option: bool = False
        self.__zip_64_mode: Zip64Mode = Zip64Mode.Never
        if saveFormat is ...:
            saveFormat = SaveFormat.Docx
        self.write_clr_scheme_mapping = True
        self.write_word_count_option = True
        self.write_do_not_track_moves_correctly = True
        self.write_extended_ids = True
        self.write_2019_latent_style = True
        self.write_latent_styles = True
        self.compression_level = CompressionLevel.Normal
        self.zip_64_mode = Zip64Mode.Never
        self.set_save_format_core(saveFormat)

    @property
    def compliance(self) -> OoxmlCompliance:
        if self.compliance_core == OoxmlComplianceCore.Ecma376:
            return OoxmlCompliance.Ecma376_2006
        if self.compliance_core == OoxmlComplianceCore.IsoTransitional:
            return OoxmlCompliance.Iso29500_2008_Transitional
        if self.compliance_core == OoxmlComplianceCore.IsoStrict:
            return OoxmlCompliance.Iso29500_2008_Strict
        raise InvalidOperationException("Unknown OOXML version value.")

    @compliance.setter
    def compliance(self, value: OoxmlCompliance) -> None:
        if value == OoxmlCompliance.Ecma376_2006:
            self.compliance_core = OoxmlComplianceCore.Ecma376
        elif value == OoxmlCompliance.Iso29500_2008_Transitional:
            self.compliance_core = OoxmlComplianceCore.IsoTransitional
        elif value == OoxmlCompliance.Iso29500_2008_Strict:
            self.compliance_core = OoxmlComplianceCore.IsoStrict
        else:
            raise InvalidOperationException("Unknown OOXML version value.")

    @property
    def compliance_core(self) -> OoxmlComplianceCore:
        return self.__compliance_core

    @compliance_core.setter
    def compliance_core(self, value: OoxmlComplianceCore) -> None:
        self.__compliance_core = value
        self.__user_set_compliance = True

    @property
    def compression_level(self) -> CompressionLevel:
        return self.__compression_level

    @compression_level.setter
    def compression_level(self, value: CompressionLevel) -> None:
        self.__compression_level = value

    @property
    def convert_dml_picture_to_vml(self) -> bool:
        return self.__convert_dml_picture_to_vml

    @convert_dml_picture_to_vml.setter
    def convert_dml_picture_to_vml(self, value: bool) -> None:
        self.__convert_dml_picture_to_vml = value

    @property
    def digital_signature_details(self) -> DigitalSignatureDetails:
        return self.__digital_signature_details

    @digital_signature_details.setter
    def digital_signature_details(self, value: DigitalSignatureDetails) -> None:
        self.__digital_signature_details = value

    @staticmethod
    def docx_with_compliance(compliance: OoxmlComplianceCore) -> OoxmlSaveOptions:
        options = OoxmlSaveOptions(SaveFormat.Docx)
        options.compliance_core = compliance
        return options

    @property
    def keep_legacy_control_chars(self) -> bool:
        return self.__keep_legacy_control_chars

    @keep_legacy_control_chars.setter
    def keep_legacy_control_chars(self, value: bool) -> None:
        self.__keep_legacy_control_chars = value

    @property
    def password(self) -> str:
        return self.__password

    @password.setter
    def password(self, value: str) -> None:
        self.__password = value

    @property
    def save_format(self) -> SaveFormat:
        return self.__save_format

    @save_format.setter
    def save_format(self, value: SaveFormat) -> None:
        self.set_save_format_core(value)

    def set_save_format_core(self, saveFormat: SaveFormat) -> None:
        if saveFormat in (
            SaveFormat.Docx,
            SaveFormat.Docm,
            SaveFormat.Dotx,
            SaveFormat.Dotm,
            SaveFormat.FlatOpc,
            SaveFormat.FlatOpcMacroEnabled,
            SaveFormat.FlatOpcTemplate,
            SaveFormat.FlatOpcTemplateMacroEnabled,
        ):
            self.__save_format = saveFormat
        else:
            raise ArgumentException("An invalid SaveFormat for this options type was chosen.")

    def set_test_mode(self) -> None:
        super().set_test_mode()

        # We need it to avoid accepting lot of golds.
        self.write_clr_scheme_mapping = False
        self.write_word_count_option = False
        self.write_do_not_track_moves_correctly = False
        self.write_extended_ids = False
        self.write_2019_latent_style = False

    @property
    def user_set_compliance(self) -> bool:
        return self.__user_set_compliance

    @user_set_compliance.setter
    def user_set_compliance(self, value: bool) -> None:
        self.__user_set_compliance = value

    @property
    def write_2019_latent_style(self) -> bool:
        return self.__write_2019_latent_style

    @write_2019_latent_style.setter
    def write_2019_latent_style(self, value: bool) -> None:
        self.__write_2019_latent_style = value

    @property
    def write_clr_scheme_mapping(self) -> bool:
        return self.__write_clr_scheme_mapping

    @write_clr_scheme_mapping.setter
    def write_clr_scheme_mapping(self, value: bool) -> None:
        self.__write_clr_scheme_mapping = value

    @property
    def write_do_not_track_moves_correctly(self) -> bool:
        return self.__write_do_not_track_moves_correctly

    @write_do_not_track_moves_correctly.setter
    def write_do_not_track_moves_correctly(self, value: bool) -> None:
        self.__write_do_not_track_moves_correctly = value

    @property
    def write_extended_ids(self) -> bool:
        return self.__write_extended_ids

    @write_extended_ids.setter
    def write_extended_ids(self, value: bool) -> None:
        self.__write_extended_ids = value

    @property
    def write_latent_styles(self) -> bool:
        return self.__write_latent_styles

    @write_latent_styles.setter
    def write_latent_styles(self, value: bool) -> None:
        self.__write_latent_styles = value

    @property
    def write_word_count_option(self) -> bool:
        return self.__write_word_count_option

    @write_word_count_option.setter
    def write_word_count_option(self, value: bool) -> None:
        self.__write_word_count_option = value

    @property
    def zip_64_mode(self) -> Zip64Mode:
        return self.__zip_64_mode

    @zip_64_mode.setter
    def zip_64_mode(self, value: Zip64Mode) -> None:
        self.__zip_64_mode = value


from inspect import getattr_static as _static

OoxmlSaveOptions.__init__ = _api.keywords(_static(OoxmlSaveOptions, '__init__'), False, [[], ['saveFormat']])
