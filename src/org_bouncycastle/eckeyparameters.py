"""Org.BouncyCastle.Crypto.Parameters.ECKeyParameters."""
from __future__ import annotations

from org_bouncycastle.asymmetrickeyparameter import AsymmetricKeyParameter

_ALGORITHMS = ("EC", "ECDSA", "ECDH", "ECDHC", "ECGOST3410", "ECMQV")


class ECKeyParameters(AsymmetricKeyParameter):

    def __init__(self, algorithm: str, is_private: bool, parameters) -> None:
        """ECKeyParameters(string algorithm, bool isPrivate, ECDomainParameters parameters)
        and ECKeyParameters(string algorithm, bool isPrivate, DerObjectIdentifier publicKeyParamSet)."""
        super().__init__(is_private)
        if algorithm is None:
            raise ValueError("Value cannot be null.\nParameter name: algorithm")
        if algorithm.upper() not in _ALGORITHMS:
            raise ValueError("unrecognised algorithm: " + algorithm)
        from org_bouncycastle.derobjectidentifier import DerObjectIdentifier
        self._algorithm = algorithm.upper()
        self._public_key_param_set = None
        if isinstance(parameters, DerObjectIdentifier):
            from org_bouncycastle import _keys
            self._public_key_param_set = parameters
            parameters = _keys.domain_by_oid(parameters.id)
        if parameters is None:
            raise ValueError("Value cannot be null.\nParameter name: parameters")
        self._parameters = parameters

    @property
    def algorithm_name(self) -> str:
        return self._algorithm

    @property
    def parameters(self):
        return self._parameters

    @property
    def public_key_param_set(self):
        return self._public_key_param_set

    def equals(self, obj) -> bool:
        return (isinstance(obj, ECKeyParameters) and super().equals(obj)
                and obj._parameters.equals(self._parameters))

    def get_hash_code(self) -> int:
        return hash((self.is_private, self._parameters))
