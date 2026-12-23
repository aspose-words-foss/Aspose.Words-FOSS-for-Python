from __future__ import annotations

import datetime
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto.certificateholderinternal import CertificateHolderInternal
    from aspose.foundation.crypto.cryptoalgorithm import CryptoAlgorithm
    from aspose.words_foss.model.digitalsignatures.certificateholder import CertificateHolder
    from aspose.words_foss.model.digitalsignatures.digitalsignaturetype import DigitalSignatureType
    from aspose.words_foss.model.digitalsignatures.xmldsiglevel import XmlDsigLevel
else:
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    CertificateHolderInternal = _lazy_import(globals(), 'CertificateHolderInternal', 'aspose.foundation.crypto.certificateholderinternal', 'CertificateHolderInternal')
    CryptoAlgorithm = _lazy_import(globals(), 'CryptoAlgorithm', 'aspose.foundation.crypto.cryptoalgorithm', 'CryptoAlgorithm')
    CertificateHolder = _lazy_import(globals(), 'CertificateHolder', 'aspose.words_foss.model.digitalsignatures.certificateholder', 'CertificateHolder')
    DigitalSignatureType = _lazy_import(globals(), 'DigitalSignatureType', 'aspose.words_foss.model.digitalsignatures.digitalsignaturetype', 'DigitalSignatureType')
    XmlDsigLevel = _lazy_import(globals(), 'XmlDsigLevel', 'aspose.words_foss.model.digitalsignatures.xmldsiglevel', 'XmlDsigLevel')


class DigitalSignature:
    @overload
    def __init__(self, holder: CertificateHolder, /) -> None: ...
    @overload
    def __init__(self, sigType: DigitalSignatureType, /) -> None: ...
    @overload
    def __init__(self, holder: CertificateHolderInternal, /) -> None: ...
    def __init__(self, holder: CertificateHolder | DigitalSignatureType | CertificateHolderInternal, /) -> None:
        if isinstance(holder, CertificateHolder):
            self.__init_internal(holder.to_internal())
            self.__certificate_holder = holder
            self.__sign_time = datetime.datetime.now()
        elif isinstance(holder, DigitalSignatureType):
            self.__init_internal(CertificateHolderInternal.create())
            self.__signature_type = holder
            self.__sign_time = datetime.datetime.min
            self.__comments = ""
        else:
            self.__init_internal(holder)

    def __init_internal(self, holder: CertificateHolderInternal) -> None:
        self.__signature_type = DigitalSignatureType(0)
        self.__certificate_holder_internal = holder
        self.__certificate_holder = CertificateHolder(holder)
        self.__sign_time = datetime.datetime.min
        self.__comments = None
        self.__is_valid = False
        self.__image = None
        self.__image_valid = None
        self.__image_invalid = None
        self.__text = None
        self.__setup_id = "00000000-0000-0000-0000-000000000000"
        self.__provider_id = "00000000-0000-0000-0000-000000000000"
        self.__visible = False
        self.__signature_value = None
        self.__xml_dsig_level = XmlDsigLevel(0)
        self.set_xml_dsig_level()

    @property
    def certificate_holder(self) -> CertificateHolder:
        return self.__certificate_holder

    @property
    def certificate_holder_internal(self) -> CertificateHolderInternal:
        return self.__certificate_holder_internal

    @property
    def comments(self) -> str:
        return self.__comments

    @staticmethod
    def extract_cn(cn: str) -> str:
        idx1 = cn.find("CN=")
        if idx1 == -1:
            return cn
        idx2 = cn.find(",", idx1)
        if idx2 == -1:
            idx2 = len(cn)
        return cn[idx1 + 3:idx2]

    @staticmethod
    def get_objects_count(xmlDsigLevel: XmlDsigLevel) -> int:
        return 2 if xmlDsigLevel == XmlDsigLevel.XmlDSig else 3

    @property
    def image_bytes(self) -> list[int]:
        return self.__image

    @image_bytes.setter
    def image_bytes(self, value: list[int]) -> None:
        self.__image = value

    @property
    def image_bytes_invalid(self) -> list[int]:
        return self.__image_invalid

    @image_bytes_invalid.setter
    def image_bytes_invalid(self, value: list[int]) -> None:
        self.__image_invalid = value

    @property
    def image_bytes_valid(self) -> list[int]:
        return self.__image_valid

    @image_bytes_valid.setter
    def image_bytes_valid(self, value: list[int]) -> None:
        self.__image_valid = value

    @property
    def is_valid(self) -> bool:
        return self.__is_valid

    @property
    def issuer_name(self) -> str:
        return self.__certificate_holder_internal.certificate_bc.certificate_structure.issuer.to_string()

    @property
    def private_key(self) -> AsymmetricKeyParameter:
        return self.__certificate_holder_internal.private_key_bc

    @private_key.setter
    def private_key(self, value: AsymmetricKeyParameter) -> None:
        self.__certificate_holder_internal.private_key_bc = value

    @property
    def provider_id(self) -> str:
        return self.__provider_id

    @provider_id.setter
    def provider_id(self, value: str) -> None:
        self.__provider_id = value

    def set_certificate(self, certificate: CertificateHolderInternal) -> None:
        self.__certificate_holder_internal.certificate_bc = certificate.certificate_bc
        self.set_xml_dsig_level()

    def set_comments(self, comments: str) -> None:
        self.__comments = comments

    def set_is_valid(self, result: bool) -> None:
        self.__is_valid = result

    def set_sign_time(self, signTime: datetime.datetime) -> None:
        self.__sign_time = signTime

    def set_xml_dsig_level(self) -> None:
        algorithm = cryptoutilpal.get_crypto_algorithm_by_private_key(self.__certificate_holder_internal)
        if algorithm == CryptoAlgorithm.ECDSA:
            self.xml_dsig_level = XmlDsigLevel.XAdEsEpes

    @property
    def setup_id(self) -> str:
        return self.__setup_id

    @setup_id.setter
    def setup_id(self, value: str) -> None:
        self.__setup_id = value

    @property
    def sign_time(self) -> datetime.datetime:
        return self.__sign_time

    @property
    def signature_type(self) -> DigitalSignatureType:
        return self.__signature_type

    @property
    def signature_value(self) -> list[int]:
        return self.__signature_value

    @signature_value.setter
    def signature_value(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self.__signature_value = value

    @property
    def subject_name(self) -> str:
        return self.__certificate_holder_internal.certificate_bc.certificate_structure.subject.to_string()

    @property
    def text(self) -> str:
        return self.__text

    @text.setter
    def text(self, value: str) -> None:
        self.__text = value

    def to_string(self) -> str:
        certificate = self.__certificate_holder_internal.certificate_bc
        if certificate is not None:
            subject = self.extract_cn(certificate.certificate_structure.subject.to_string())
            issuer = self.extract_cn(certificate.certificate_structure.issuer.to_string())
            not_after = str(certificate.not_after)
        else:
            subject = "?"
            issuer = "?"
            not_after = "?"
        valid = "Valid" if self.__is_valid else "Not valid"
        sign_time = str(self.__sign_time) if self.__sign_time != datetime.datetime.min else "?"
        signature_type = self.__signature_type.name
        return f"Signature [{signature_type}, {valid}, {subject}/{issuer}, {sign_time}/{not_after}]"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def visible(self) -> bool:
        return self.__visible

    @visible.setter
    def visible(self, value: bool) -> None:
        self.__visible = value

    @property
    def xml_dsig_level(self) -> XmlDsigLevel:
        return self.__xml_dsig_level

    @xml_dsig_level.setter
    def xml_dsig_level(self, value: XmlDsigLevel) -> None:
        self.__xml_dsig_level = value

    signature_value = _api.as_bytes(signature_value)


from inspect import getattr_static as _static

DigitalSignature.__init__ = _api.keywords(_static(DigitalSignature, '__init__'), False, [['holder'], ['sigType'], ['holder']])
