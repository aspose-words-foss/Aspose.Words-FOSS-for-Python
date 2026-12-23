"""Org.BouncyCastle.Pkcs.Pkcs12Store — reading a PFX with aliases, as in BouncyCastle 1.7."""
from __future__ import annotations

import hashlib
import hmac

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _pkcs12
else:
    _pkcs12 = _lazy_import(globals(), '_pkcs12', 'org_bouncycastle', '_pkcs12')

DATA = "1.2.840.113549.1.7.1"
ENCRYPTED_DATA = "1.2.840.113549.1.7.6"
KEY_BAG = "1.2.840.113549.1.12.10.1.1"
SHROUDED_KEY_BAG = "1.2.840.113549.1.12.10.1.2"
CERT_BAG = "1.2.840.113549.1.12.10.1.3"
FRIENDLY_NAME = "1.2.840.113549.1.9.20"
LOCAL_KEY_ID = "1.2.840.113549.1.9.21"


class Pkcs12Store:

    def __init__(self, input=None, password=None) -> None:
        """Pkcs12Store(), Pkcs12Store(Stream input, char[] password)."""
        self._keys: dict = {}
        self._local_ids: dict = {}
        self._certs: dict = {}
        self._chain_certs: dict = {}
        self._key_certs: dict = {}
        self._unmarked_key_entry = None
        if input is not None:
            self.load(input, password)

    def load(self, input, password) -> None:
        """Load(Stream input, char[] password)."""
        from org_bouncycastle.asn1object import Asn1Object
        if input is None:
            raise ValueError("Value cannot be null.\nParameter name: input")
        if password is None:
            raise ValueError("Value cannot be null.\nParameter name: password")
        data = input.read() if hasattr(input, "read") else bytes(input)
        pfx = Asn1Object.from_byte_array(data)
        info = pfx[1]
        wrong_zero = False
        if pfx.count > 2:
            mac_data = pfx[2]
            digest_info = mac_data[0]
            hash_name = _pkcs12.DIGESTS.get(digest_info[0][0].id)
            if hash_name is None:
                raise NotImplementedError("PKCS12 MAC digest " + digest_info[0][0].id + " is not supported")
            expected = bytes(digest_info[1].get_octets())
            salt = bytes(mac_data[1].get_octets())
            iterations = mac_data[2].value.to_int() if mac_data.count > 2 else 1
            content = bytes(info[1].get_object().get_octets())
            if not hmac.compare_digest(_pkcs12.mac(hash_name, password, salt, iterations, content, False),
                                       expected):
                if len(password) > 0 or not hmac.compare_digest(
                        _pkcs12.mac(hash_name, password, salt, iterations, content, True), expected):
                    raise OSError("PKCS12 key store MAC invalid - wrong password or corrupted file.")
                wrong_zero = True

        self._keys.clear()
        self._local_ids.clear()
        self._unmarked_key_entry = None
        cert_bags = []
        if info[0].id == DATA:
            auth_safe = Asn1Object.from_byte_array(info[1].get_object().get_octets())
            for ci in auth_safe:
                octets = None
                if ci[0].id == DATA:
                    octets = bytes(ci[1].get_object().get_octets())
                elif ci[0].id == ENCRYPTED_DATA:
                    encrypted = ci[1].get_object()
                    content_info = encrypted[1]
                    octets = _pkcs12.decrypt(content_info[1], password, wrong_zero,
                                             content_info[2].get_content_octets())
                if octets is None:
                    continue
                for bag in Asn1Object.from_byte_array(octets):
                    bag_id = bag[0].id
                    attributes = bag[2] if bag.count > 2 else None
                    if bag_id == CERT_BAG:
                        cert_bags.append(bag)
                    elif bag_id == SHROUDED_KEY_BAG:
                        epki = bag[1].get_object()
                        der = _pkcs12.decrypt(epki[0], password, wrong_zero, bytes(epki[1].get_octets()))
                        self._load_key_bag(der, attributes)
                    elif bag_id == KEY_BAG:
                        self._load_key_bag(bytes(bag[1].get_object().get_encoded()), attributes)

        self._certs.clear()
        self._chain_certs.clear()
        self._key_certs.clear()
        from org_bouncycastle.x509certificateentry import X509CertificateEntry
        from org_bouncycastle.x509certificateparser import X509CertificateParser
        for bag in cert_bags:
            cert_bag = bag[1].get_object()
            cert = X509CertificateParser().read_certificate(bytes(cert_bag[1].get_object().get_octets()))
            attributes, alias, local_id = self._read_attributes(bag[2] if bag.count > 2 else None)
            entry = X509CertificateEntry(cert, attributes)
            cert_id = _subject_key_id(cert)
            self._chain_certs[cert_id] = entry
            if self._unmarked_key_entry is not None:
                if len(self._key_certs) == 0:
                    name = cert_id.hex()
                    self._key_certs[name] = entry
                    self._keys[name] = self._unmarked_key_entry
            else:
                if local_id is not None:
                    self._key_certs[local_id.hex()] = entry
                if alias is not None:
                    self._certs[alias] = entry

    @staticmethod
    def _read_attributes(bag_attributes):
        attributes, alias, local_id = {}, None, None
        if bag_attributes is None:
            return attributes, alias, local_id
        for attribute in bag_attributes:
            oid = attribute[0].id
            values = attribute[1]
            if values.count == 0:
                continue
            value = values[0]
            if oid in attributes:
                if not attributes[oid].equals(value):
                    raise OSError("attempt to add existing attribute with different value")
            else:
                attributes[oid] = value
            if oid == FRIENDLY_NAME:
                alias = value.get_string()
            elif oid == LOCAL_KEY_ID:
                local_id = bytes(value.get_octets())
        return attributes, alias, local_id

    def _load_key_bag(self, private_key_info: bytes, bag_attributes) -> None:
        from org_bouncycastle import _keys
        from org_bouncycastle.asymmetrickeyentry import AsymmetricKeyEntry
        key = _keys.from_private_key_info(private_key_info)
        attributes, alias, local_id = self._read_attributes(bag_attributes)
        entry = AsymmetricKeyEntry(key, attributes)
        if alias is not None:
            self._keys[alias] = entry
        if local_id is not None:
            name = local_id.hex()
            if alias is None:
                self._keys[name] = entry
            else:
                self._local_ids[alias] = name
        else:
            self._unmarked_key_entry = entry

    @property
    def aliases(self):
        """Aliases: certificate aliases, then key aliases."""
        table = dict.fromkeys(self._certs.keys(), "cert")
        for alias in self._keys.keys():
            table.setdefault(alias, "key")
        return iter(list(table.keys()))

    def contains_alias(self, alias: str) -> bool:
        return alias in self._certs or alias in self._keys

    @property
    def count(self) -> int:
        return len(set(self._certs) | set(self._keys))

    def get_key(self, alias: str):
        """GetKey(string alias) -> AsymmetricKeyEntry or None."""
        if alias is None:
            raise ValueError("Value cannot be null.\nParameter name: alias")
        return self._keys.get(alias)

    def is_certificate_entry(self, alias: str) -> bool:
        if alias is None:
            raise ValueError("Value cannot be null.\nParameter name: alias")
        return alias in self._certs and alias not in self._keys

    def is_key_entry(self, alias: str) -> bool:
        """IsKeyEntry(string alias)."""
        if alias is None:
            raise ValueError("Value cannot be null.\nParameter name: alias")
        return self._keys.get(alias) is not None

    def get_certificate(self, alias: str):
        """GetCertificate(string alias) -> X509CertificateEntry or None."""
        if alias is None:
            raise ValueError("Value cannot be null.\nParameter name: alias")
        entry = self._certs.get(alias)
        if entry is None:
            local_id = self._local_ids.get(alias)
            entry = self._key_certs.get(local_id if local_id is not None else alias)
        return entry

    def get_certificate_alias(self, cert):
        for alias, entry in self._certs.items():
            if entry.certificate.equals(cert):
                return alias
        for alias, entry in self._key_certs.items():
            if entry.certificate.equals(cert):
                return alias
        return None

    def get_certificate_chain(self, alias: str):
        if alias is None:
            raise ValueError("Value cannot be null.\nParameter name: alias")
        if not self.is_key_entry(alias):
            return None
        chain = []
        entry = self.get_certificate(alias)
        while entry is not None:
            chain.append(entry)
            cert = entry.certificate
            if str(cert.issuer_dn) == str(cert.subject_dn):
                break
            entry = next((c for c in self._chain_certs.values()
                          if str(c.certificate.subject_dn) == str(cert.issuer_dn) and c not in chain), None)
        return chain or None


def _subject_key_id(cert) -> bytes:
    spki = cert._spki
    bits = spki[1]
    return hashlib.sha1(bytes(bits.get_bytes())).digest()
