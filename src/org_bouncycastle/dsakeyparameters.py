"""Org.BouncyCastle.Crypto.Parameters.DsaKeyParameters."""
from __future__ import annotations

from org_bouncycastle.asymmetrickeyparameter import AsymmetricKeyParameter


class DsaKeyParameters(AsymmetricKeyParameter):

    def __init__(self, is_private: bool, parameters) -> None:
        super().__init__(is_private)
        self._parameters = parameters

    @property
    def parameters(self):
        return self._parameters

    def equals(self, obj) -> bool:
        return (isinstance(obj, DsaKeyParameters) and super().equals(obj)
                and (obj._parameters.equals(self._parameters) if self._parameters is not None
                     else obj._parameters is None))

    def get_hash_code(self) -> int:
        return hash((self.is_private, self._parameters))
