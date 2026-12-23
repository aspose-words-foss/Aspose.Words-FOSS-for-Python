"""Org.BouncyCastle.Pkcs.AsymmetricKeyEntry."""
from __future__ import annotations

from org_bouncycastle.pkcs12entry import Pkcs12Entry


class AsymmetricKeyEntry(Pkcs12Entry):

    def __init__(self, key, attributes: dict | None = None) -> None:
        """AsymmetricKeyEntry(AsymmetricKeyParameter key[, IDictionary attributes])."""
        super().__init__(attributes)
        self._key = key

    @property
    def key(self):
        return self._key

    def equals(self, obj) -> bool:
        return isinstance(obj, AsymmetricKeyEntry) and obj._key.equals(self._key)

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def __hash__(self) -> int:
        return hash(("AsymmetricKeyEntry", self._key))
