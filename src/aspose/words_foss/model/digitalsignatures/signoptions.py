from __future__ import annotations
import datetime

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.model.digitalsignatures.xmldsiglevel import XmlDsigLevel
else:
    XmlDsigLevel = _lazy_import(globals(), 'XmlDsigLevel', 'aspose.words_foss.model.digitalsignatures.xmldsiglevel', 'XmlDsigLevel')


class SignOptions:
    def __init__(self) -> None:
        self.__comments: str = ''
        self.__sign_time: datetime.datetime = datetime.datetime.now()
        self.__signature_line_id: str = '00000000-0000-0000-0000-000000000000'
        self.__provider_id: str = '00000000-0000-0000-0000-000000000000'
        self.__signature_line_image: list[int] = None
        self.__decryption_password: str = ''
        self.__xml_dsig_level: XmlDsigLevel = XmlDsigLevel(0)

    def apply_to(self, signature: DigitalSignature) -> None:
        signature.set_comments(self.comments)
        signature.set_sign_time(self.sign_time)
        signature.setup_id = self.signature_line_id
        signature.image_bytes = self.signature_line_image
        signature.provider_id = self.provider_id
        signature.xml_dsig_level = self.xml_dsig_level

    @property
    def comments(self) -> str:
        return self.__comments

    @comments.setter
    def comments(self, value: str) -> None:
        self.__comments = value

    @property
    def decryption_password(self) -> str:
        return self.__decryption_password

    @decryption_password.setter
    def decryption_password(self, value: str) -> None:
        self.__decryption_password = value

    @property
    def provider_id(self) -> str:
        return self.__provider_id

    @provider_id.setter
    def provider_id(self, value: str) -> None:
        self.__provider_id = value

    @property
    def sign_time(self) -> datetime.datetime:
        return self.__sign_time

    @sign_time.setter
    def sign_time(self, value: datetime.datetime) -> None:
        self.__sign_time = value

    @property
    def signature_line_id(self) -> str:
        return self.__signature_line_id

    @signature_line_id.setter
    def signature_line_id(self, value: str) -> None:
        self.__signature_line_id = value

    @property
    def signature_line_image(self) -> list[int]:
        return self.__signature_line_image

    @signature_line_image.setter
    def signature_line_image(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self.__signature_line_image = value

    @property
    def xml_dsig_level(self) -> XmlDsigLevel:
        return self.__xml_dsig_level

    @xml_dsig_level.setter
    def xml_dsig_level(self, value: XmlDsigLevel) -> None:
        self.__xml_dsig_level = value

    signature_line_image = _api.as_bytes(signature_line_image)
