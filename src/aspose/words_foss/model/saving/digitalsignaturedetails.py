from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.digitalsignatures.certificateholder import CertificateHolder
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.model.digitalsignatures.signoptions import SignOptions
else:
    DigitalSignature = _lazy_import(globals(), 'DigitalSignature', 'aspose.words_foss.model.digitalsignatures.digitalsignature', 'DigitalSignature')


class DigitalSignatureDetails:
    def __init__(self, certificateHolder: CertificateHolder, signOptions: SignOptions) -> None:
        self.certificate_holder = certificateHolder
        self.sign_options = signOptions

    @property
    def certificate_holder(self) -> CertificateHolder:
        return self.__certificate_holder

    @certificate_holder.setter
    def certificate_holder(self, value: CertificateHolder) -> None:
        self.__certificate_holder = value

    def get_digital_signature(self) -> DigitalSignature:
        if self.__certificate_holder is None:
            return None

        signature = DigitalSignature(self.__certificate_holder)

        if self.__sign_options is not None:
            self.__sign_options.apply_to(signature)

        return signature

    @property
    def sign_options(self) -> SignOptions:
        return self.__sign_options

    @sign_options.setter
    def sign_options(self, value: SignOptions) -> None:
        self.__sign_options = value


from inspect import getattr_static as _static

DigitalSignatureDetails.__init__ = _api.keywords(_static(DigitalSignatureDetails, '__init__'), False, [['certificateHolder', 'signOptions']])
