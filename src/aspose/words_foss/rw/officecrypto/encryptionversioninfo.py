# generated from process group encryptionversioninfo
from __future__ import annotations
from enum import IntEnum

class EncryptionVersionInfo(IntEnum):

    RC4 = 65537
    CryptoApi = 131074
    CryptoApi2007 = 131075
    CryptoApi2010 = 131076
    Standard = 131075
    Standard2010 = 131076
    Extensible = 196611
    Extensible2010 = 196612
    Agile = 262148

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
