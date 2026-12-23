"""Org.BouncyCastle.Crypto.Parameters.RsaKeyParameters."""
from __future__ import annotations

from org_bouncycastle.asymmetrickeyparameter import AsymmetricKeyParameter


class RsaKeyParameters(AsymmetricKeyParameter):

    def __init__(self, is_private: bool, modulus, exponent) -> None:
        """RsaKeyParameters(bool isPrivate, BigInteger modulus, BigInteger exponent)."""
        super().__init__(is_private)
        if modulus is None:
            raise ValueError("Value cannot be null.\nParameter name: modulus")
        if exponent is None:
            raise ValueError("Value cannot be null.\nParameter name: exponent")
        if modulus.sign_value <= 0:
            raise ValueError("Not a valid RSA modulus\nParameter name: modulus")
        if exponent.sign_value <= 0:
            raise ValueError("Not a valid RSA exponent\nParameter name: exponent")
        self._modulus = modulus
        self._exponent = exponent

    @property
    def modulus(self):
        return self._modulus

    @property
    def exponent(self):
        return self._exponent

    def equals(self, obj) -> bool:
        return (isinstance(obj, RsaKeyParameters) and obj.is_private == self.is_private
                and obj._modulus.equals(self._modulus) and obj._exponent.equals(self._exponent))

    def get_hash_code(self) -> int:
        return hash((self._modulus, self._exponent, self.is_private))
