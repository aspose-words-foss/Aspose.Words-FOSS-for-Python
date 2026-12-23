"""Org.BouncyCastle.Pkcs.Pkcs12Entry — attributes of a PKCS#12 container."""
from __future__ import annotations


class Pkcs12Entry:

    def __init__(self, attributes: dict | None = None) -> None:
        self._attributes = dict(attributes or {})

    def __getitem__(self, oid):
        """this[DerObjectIdentifier oid], this[string oid]."""
        key = oid.id if hasattr(oid, "id") else str(oid)
        return self._attributes.get(key)

    def get_item(self, oid):
        return self[oid]

    @property
    def bag_attribute_keys(self):
        return iter(list(self._attributes.keys()))
