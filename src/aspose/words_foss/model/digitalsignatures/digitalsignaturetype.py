# generated from process group digitalsignaturetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class DigitalSignatureType(IntEnum):

    UNKNOWN = 0
    Unknown = UNKNOWN
    CRYPTO_API = 1
    CryptoApi = CRYPTO_API
    XML_DSIG = 2
    XmlDsig = XML_DSIG

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


DigitalSignatureType.name = _api.names({'CRYPTO_API': 'CryptoApi', 'UNKNOWN': 'Unknown', 'XML_DSIG': 'XmlDsig'})
