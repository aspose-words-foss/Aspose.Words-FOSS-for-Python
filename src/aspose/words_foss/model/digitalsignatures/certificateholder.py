from __future__ import annotations

from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.cryptography import X509Certificate2
    from aspose.foundation.crypto.certificateholderinternal import CertificateHolderInternal
else:
    CertificateHolderInternal = _lazy_import(globals(), 'CertificateHolderInternal', 'aspose.foundation.crypto.certificateholderinternal', 'CertificateHolderInternal')


class CertificateHolder:
    def __init__(self, holderInternal: CertificateHolderInternal) -> None:
        self.__certificate_holder: CertificateHolderInternal = holderInternal

    @property
    def certificate(self) -> X509Certificate2:
        if self.__certificate_holder is not None:
            return self.__certificate_holder.certificate_native
        return None

    @overload
    @staticmethod
    def create(certBytes: list[int], password: str, /) -> CertificateHolder: ...

    @overload
    @staticmethod
    def create(fileName: str, password: str, /) -> CertificateHolder: ...

    @overload
    @staticmethod
    def create(fileName: str, password: str, alias: str, /) -> CertificateHolder: ...

    @staticmethod
    def create(certBytes: list[int] | str, password: str, alias: str = ..., /) -> CertificateHolder:
        if isinstance(certBytes, (bytes, bytearray, memoryview)):
            certBytes = list(certBytes)
        if alias is ...:
            return CertificateHolder(CertificateHolderInternal.create(certBytes, password))
        return CertificateHolder(CertificateHolderInternal.create(certBytes, password, alias))

    def to_internal(self) -> CertificateHolderInternal:
        return self.__certificate_holder


from inspect import getattr_static as _static

CertificateHolder.__init__ = _api.keywords(_static(CertificateHolder, '__init__'), False, [['holderInternal']])
CertificateHolder.create = _api.keywords(_static(CertificateHolder, 'create'), True, [['certBytes', 'password'], ['fileName', 'password'], ['fileName', 'password', 'alias']])
