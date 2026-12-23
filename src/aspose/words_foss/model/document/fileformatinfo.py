from __future__ import annotations
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.words_foss.model.document.applicationtype import ApplicationType
    from aspose.words_foss.model.digitalsignatures.digitalsignaturetype import DigitalSignatureType
else:
    ApplicationType = _lazy_import(globals(), 'ApplicationType', 'aspose.words_foss.model.document.applicationtype', 'ApplicationType')
    DigitalSignatureType = _lazy_import(globals(), 'DigitalSignatureType', 'aspose.words_foss.model.digitalsignatures.digitalsignaturetype', 'DigitalSignatureType')


class FileFormatInfo:
    def __init__(self) -> None:
        self.EmbeddedInWordDocument: bool = False
        self.__load_format: LoadFormat = LoadFormat.Unknown
        self.__is_encrypted: bool = False
        self.__has_digital_signature: bool = False
        self.__encoding: Encoding = None
        self.__has_rtl_script: bool = False
        self.__digital_signature_type: DigitalSignatureType = DigitalSignatureType.Unknown
        self.__file_system: FileSystem = None
        self.__application: ApplicationType = ApplicationType.Unknown
        self.__has_macros: bool = False

    @property
    def application(self) -> ApplicationType:
        return self.__application

    @application.setter
    def application(self, value: ApplicationType) -> None:
        self.__application = value

    @property
    def digital_signature_type(self) -> DigitalSignatureType:
        return self.__digital_signature_type

    @digital_signature_type.setter
    def digital_signature_type(self, value: DigitalSignatureType) -> None:
        self.__digital_signature_type = value

    @_api.convert('web_name', 'dotnet.encoding:Encoding.get_encoding')  # integrate_port public_api
    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @property
    def file_system(self) -> FileSystem:
        return self.__file_system

    @file_system.setter
    def file_system(self, value: FileSystem) -> None:
        self.__file_system = value

    @property
    def has_digital_signature(self) -> bool:
        return self.__has_digital_signature

    @property
    def has_macros(self) -> bool:
        return self.__has_macros

    @has_macros.setter
    def has_macros(self, value: bool) -> None:
        self.__has_macros = value

    @property
    def has_rtl_script(self) -> bool:
        return self.__has_rtl_script

    @has_rtl_script.setter
    def has_rtl_script(self, value: bool) -> None:
        self.__has_rtl_script = value

    @property
    def is_document_template(self) -> bool:
        if self.__load_format in (
            LoadFormat.Dotx,
            LoadFormat.Dot,
            LoadFormat.Dotm,
            LoadFormat.FlatOpcTemplate,
            LoadFormat.FlatOpcTemplateMacroEnabled,
        ):
            return True
        return False

    @property
    def is_encrypted(self) -> bool:
        return self.__is_encrypted

    @property
    def load_format(self) -> LoadFormat:
        return self.__load_format

    def set_encoding(self, encoding: Encoding) -> None:
        self.__encoding = encoding

    def set_is_digital_signature_present(self, isDigitalSignaturePresent: bool) -> None:
        self.__has_digital_signature = isDigitalSignaturePresent

    def set_is_encrypted(self, isEncrypted: bool) -> None:
        self.__is_encrypted = isEncrypted

    def set_load_format(self, loadFormat: LoadFormat) -> None:
        self.__load_format = loadFormat
