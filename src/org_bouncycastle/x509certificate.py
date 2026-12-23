"""Org.BouncyCastle.X509.X509Certificate."""
from __future__ import annotations

import datetime

from cryptography import x509 as _x509
from cryptography.hazmat.primitives.asymmetric import dsa, ec, padding, rsa

from org_bouncycastle.x509extensionbase import X509ExtensionBase

_SIG_NAMES = {
    "1.2.840.113549.1.1.2": "MD2withRSA", "1.2.840.113549.1.1.4": "MD5withRSA",
    "1.2.840.113549.1.1.5": "SHA-1withRSA", "1.2.840.113549.1.1.14": "SHA-224withRSA",
    "1.2.840.113549.1.1.11": "SHA-256withRSA", "1.2.840.113549.1.1.12": "SHA-384withRSA",
    "1.2.840.113549.1.1.13": "SHA-512withRSA", "1.2.840.113549.1.1.10": "SHA-1withRSAandMGF1",
    "1.2.840.10040.4.3": "SHA-1withDSA", "2.16.840.1.101.3.4.3.1": "SHA-224withDSA",
    "2.16.840.1.101.3.4.3.2": "SHA-256withDSA", "1.2.840.10045.4.1": "SHA-1withECDSA",
    "1.2.840.10045.4.3.1": "SHA-224withECDSA", "1.2.840.10045.4.3.2": "SHA-256withECDSA",
    "1.2.840.10045.4.3.3": "SHA-384withECDSA", "1.2.840.10045.4.3.4": "SHA-512withECDSA",
    "1.3.101.112": "Ed25519",
}


class X509Certificate(X509ExtensionBase):

    def __init__(self, encoded) -> None:
        """X509Certificate(X509CertificateStructure c) — here from the certificate's DER encoding."""
        from org_bouncycastle.asn1object import Asn1Object
        self._der = bytes(encoded)
        self._structure = Asn1Object.from_byte_array(self._der)
        self._native = _x509.load_der_x509_certificate(self._der)
        tbs = self._structure[0]
        from org_bouncycastle.asn1types import DerTaggedObject
        items = list(tbs)
        self._version = 1
        if isinstance(items[0], DerTaggedObject) and items[0].tag_no == 0:
            self._version = items[0].get_object().value.to_int() + 1
            items = items[1:]
        self._serial, self._tbs_sig_alg, self._issuer, self._validity, self._subject, self._spki = items[:6]
        self._extensions = None
        for extra in items[6:]:
            if isinstance(extra, DerTaggedObject) and extra.tag_no == 3:
                self._extensions = self._parse_extensions(extra.get_object())

    @staticmethod
    def _parse_extensions(sequence) -> list:
        from org_bouncycastle.asn1types import DerBoolean
        out = []
        for ext in sequence:
            parts = list(ext)
            critical = len(parts) == 3 and isinstance(parts[1], DerBoolean) and parts[1].is_true
            out.append((parts[0].id, critical, parts[-1]))
        return out

    def _get_x509_extensions(self):
        return self._extensions

    @property
    def is_valid_now(self) -> bool:
        return self.is_valid(datetime.datetime.now(datetime.timezone.utc))

    def is_valid(self, time: datetime.datetime) -> bool:
        if time.tzinfo is None:
            time = time.replace(tzinfo=datetime.timezone.utc)
        return self.not_before <= time <= self.not_after

    def check_validity(self, time: datetime.datetime | None = None) -> None:
        if time is None:
            time = datetime.datetime.now(datetime.timezone.utc)
        if time.tzinfo is None:
            time = time.replace(tzinfo=datetime.timezone.utc)
        if time > self.not_after:
            raise ValueError("certificate expired on " + str(self.not_after))
        if time < self.not_before:
            raise ValueError("certificate not valid until " + str(self.not_before))

    @property
    def version(self) -> int:
        return self._version

    @property
    def serial_number(self):
        return self._serial.value

    @property
    def issuer_dn(self):
        from org_bouncycastle.x509name import X509Name
        return X509Name(self._issuer)

    @property
    def subject_dn(self):
        from org_bouncycastle.x509name import X509Name
        return X509Name(self._subject)

    @property
    def not_before(self) -> datetime.datetime:
        return self._native.not_valid_before_utc

    @property
    def not_after(self) -> datetime.datetime:
        return self._native.not_valid_after_utc

    def get_tbs_certificate(self) -> bytearray:
        return self._structure[0].get_encoded()

    def get_signature(self) -> bytearray:
        return bytearray(self._native.signature)

    @property
    def sig_alg_oid(self) -> str:
        return self._structure[1][0].id

    @property
    def sig_alg_name(self) -> str:
        return _SIG_NAMES.get(self.sig_alg_oid, self.sig_alg_oid)

    def get_sig_alg_params(self):
        algorithm = self._structure[1]
        return algorithm[1].get_encoded() if algorithm.count > 1 else None

    def get_key_usage(self):
        value = self.get_extension_value_bytes("2.5.29.15")
        if value is None:
            return None
        from org_bouncycastle.asn1object import Asn1Object
        bits = Asn1Object.from_byte_array(value)
        data = bits.get_bytes()
        length = max(9, len(data) * 8 - bits.pad_bits)
        return [bool(data[i // 8] & (0x80 >> (i % 8))) if i // 8 < len(data) else False
                for i in range(length)]

    def get_extension_value_bytes(self, oid: str):
        value = self.get_extension_value(oid)
        return None if value is None else bytes(value.get_octets())

    def get_public_key(self):
        """GetPublicKey() -> AsymmetricKeyParameter."""
        from org_bouncycastle import _keys
        return _keys.from_subject_public_key_info(self._spki.get_encoded())

    def get_encoded(self) -> bytearray:
        return bytearray(self._der)

    def verify(self, key) -> None:
        """Verify(AsymmetricKeyParameter key): raises on an invalid signature."""
        from cryptography.exceptions import InvalidSignature
        from org_bouncycastle import _keys
        from org_bouncycastle.securityexceptions import SignatureException
        native = _to_native_public(key)
        cert = self._native
        try:
            if isinstance(native, rsa.RSAPublicKey):
                native.verify(cert.signature, cert.tbs_certificate_bytes, padding.PKCS1v15(),
                              cert.signature_hash_algorithm)
            elif isinstance(native, ec.EllipticCurvePublicKey):
                native.verify(cert.signature, cert.tbs_certificate_bytes,
                              ec.ECDSA(cert.signature_hash_algorithm))
            elif isinstance(native, dsa.DSAPublicKey):
                native.verify(cert.signature, cert.tbs_certificate_bytes, cert.signature_hash_algorithm)
            else:
                native.verify(cert.signature, cert.tbs_certificate_bytes)
        except InvalidSignature:
            raise SignatureException("Public key presented not for certificate signature") from None

    def equals(self, obj) -> bool:
        return isinstance(obj, X509Certificate) and obj._der == self._der

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def get_hash_code(self) -> int:
        return hash(self._der) & 0x7FFFFFFF

    def __hash__(self) -> int:
        return self.get_hash_code()

    def to_string(self) -> str:
        lines = [
            "  [0]         Version: " + str(self.version),
            "         SerialNumber: " + str(self.serial_number),
            "             IssuerDN: " + str(self.issuer_dn),
            "           Start Date: " + str(self.not_before),
            "           Final Date: " + str(self.not_after),
            "            SubjectDN: " + str(self.subject_dn),
            "           Public Key: " + type(self.get_public_key()).__name__,
            "  Signature Algorithm: " + self.sig_alg_name,
        ]
        return "\n".join(lines) + "\n"

    def __str__(self) -> str:
        return self.to_string()


def _to_native_public(key):
    from org_bouncycastle.dsapublickeyparameters import DsaPublicKeyParameters
    from org_bouncycastle.ecpublickeyparameters import ECPublicKeyParameters
    from org_bouncycastle.rsakeyparameters import RsaKeyParameters
    if isinstance(key, RsaKeyParameters) and not key.is_private:
        return rsa.RSAPublicNumbers(key.exponent.to_int(), key.modulus.to_int()).public_key()
    if isinstance(key, DsaPublicKeyParameters):
        p = key.parameters
        numbers = dsa.DSAParameterNumbers(p.p.to_int(), p.q.to_int(), p.g.to_int())
        return dsa.DSAPublicNumbers(key.y.to_int(), numbers).public_key()
    if isinstance(key, ECPublicKeyParameters):
        name = key.parameters._name
        curve = getattr(ec, name.upper())()
        return ec.EllipticCurvePublicNumbers(key.q.affine_x_coord.to_big_integer().to_int(),
                                             key.q.affine_y_coord.to_big_integer().to_int(),
                                             curve).public_key()
    raise ValueError("public key expected")
