from __future__ import annotations

from typing import overload


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.cryptography import X509Certificate2
    from dotnet.encoding import MemoryStream
    from org_bouncycastle import AsymmetricKeyParameter
    from org_bouncycastle import DerObjectIdentifier
    from org_bouncycastle import X509Certificate
    from org_bouncycastle import X509Name
    from aspose.foundation.crypto import cryptoutilpal
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    DerObjectIdentifier = _lazy_import(globals(), 'DerObjectIdentifier', 'org_bouncycastle', 'DerObjectIdentifier')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')


class CertificateHolderInternal:
    def __init__(self) -> None:
        self.__certificate_native: X509Certificate2 = None
        self.__certificate_bc: X509Certificate = None
        self.__private_key_bc: AsymmetricKeyParameter = None

    @property
    def certificate_bc(self) -> X509Certificate:
        return self.__certificate_bc

    @certificate_bc.setter
    def certificate_bc(self, value: X509Certificate) -> None:
        self.__certificate_bc = value
        self.certificate_native = cryptoutilpal.to_native_certificate(self.__certificate_bc)

    @property
    def certificate_native(self) -> X509Certificate2:
        return self.__certificate_native

    @certificate_native.setter
    def certificate_native(self, value: X509Certificate2) -> None:
        self.__certificate_native = value

    @overload
    @staticmethod
    def create(storeBytes: list[int], password: str, /) -> CertificateHolderInternal: ...
    @overload
    @staticmethod
    def create(storefileName: str, password: str, /) -> CertificateHolderInternal: ...
    @overload
    @staticmethod
    def create(storefileName: str, password: str, alias: str, /) -> CertificateHolderInternal: ...
    @overload
    @staticmethod
    def create() -> CertificateHolderInternal: ...
    @staticmethod
    def create(storeBytes: list[int] | str = ..., password: str = ..., alias: str = ..., /) -> CertificateHolderInternal:
        if storeBytes is ...:
            return CertificateHolderInternal()
        if isinstance(storeBytes, str):
            # WORDSNET-25903: the certificate file is opened read-only.
            with open(storeBytes, 'rb') as store_stream:
                if alias is ...:
                    return cryptoutilpal.create_holder_for_pkcs_12(store_stream, password)
                return cryptoutilpal.create_holder_for_pkcs_12(store_stream, password, alias)
        # SecureString is a str in this port, so the SecureString overload is this one too.
        with MemoryStream(storeBytes) as store_stream:
            password = cryptoutilpal.convert_to_unsecure_string(password)
            return cryptoutilpal.create_holder_for_pkcs_12(store_stream, password)

    @overload
    def get_subject_x_509_principal(self, name: DerObjectIdentifier, /) -> str: ...
    @overload
    def get_subject_x_509_principal(self, name: str, /) -> str: ...
    def get_subject_x_509_principal(self, name: DerObjectIdentifier | str, /) -> str:
        if isinstance(name, str):
            return self.get_subject_x_509_principal(DerObjectIdentifier(name))
        list_values = self.__certificate_bc.subject_dn.get_value_list(name)
        return str(list_values[0]) if list_values is not None and len(list_values) > 0 else None

    @property
    def private_key_bc(self) -> AsymmetricKeyParameter:
        return self.__private_key_bc

    @private_key_bc.setter
    def private_key_bc(self, value: AsymmetricKeyParameter) -> None:
        self.__private_key_bc = value