# generated from process group xmldsiglevel
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class XmlDsigLevel(IntEnum):

    XML_D_SIG = 0
    XmlDSig = XML_D_SIG
    X_AD_ES_EPES = 1
    XAdEsEpes = X_AD_ES_EPES

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


XmlDsigLevel.name = _api.names({'X_AD_ES_EPES': 'XAdEsEpes', 'XML_D_SIG': 'XmlDSig'})
