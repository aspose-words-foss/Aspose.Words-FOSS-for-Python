"""Org.BouncyCastle.Crypto.AsymmetricKeyParameter."""
from __future__ import annotations

from org_bouncycastle.icipherparameters import ICipherParameters


class AsymmetricKeyParameter(ICipherParameters):

    def __init__(self, private_key: bool) -> None:
        self._private_key = private_key

    @property
    def is_private(self) -> bool:
        return self._private_key

    def equals(self, obj) -> bool:
        return isinstance(obj, AsymmetricKeyParameter) and obj._private_key == self._private_key

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def get_hash_code(self) -> int:
        return hash(self._private_key)

    def __hash__(self) -> int:
        return self.get_hash_code()
