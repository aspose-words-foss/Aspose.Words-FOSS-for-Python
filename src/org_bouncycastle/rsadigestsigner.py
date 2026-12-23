"""Org.BouncyCastle.Crypto.Signers.RsaDigestSigner — PKCS#1 v1.5 with DigestInfo."""
from __future__ import annotations

from org_bouncycastle.isigner import ISigner

_DIGEST_OIDS = {
    "MD2": "1.2.840.113549.2.2", "MD4": "1.2.840.113549.2.4", "MD5": "1.2.840.113549.2.5",
    "SHA-1": "1.3.14.3.2.26", "SHA-224": "2.16.840.1.101.3.4.2.4", "SHA-256": "2.16.840.1.101.3.4.2.1",
    "SHA-384": "2.16.840.1.101.3.4.2.2", "SHA-512": "2.16.840.1.101.3.4.2.3",
    "SHA-512/224": "2.16.840.1.101.3.4.2.5", "SHA-512/256": "2.16.840.1.101.3.4.2.6",
    "RIPEMD128": "1.3.36.3.2.2", "RIPEMD160": "1.3.36.3.2.1", "RIPEMD256": "1.3.36.3.2.3",
}


class RsaDigestSigner(ISigner):

    def __init__(self, digest, digest_oid=None) -> None:
        """RsaDigestSigner(IDigest digest), RsaDigestSigner(IDigest digest, DerObjectIdentifier digestOid)."""
        from org_bouncycastle.derobjectidentifier import DerObjectIdentifier
        self._digest = digest
        if digest_oid is None:
            oid = _DIGEST_OIDS.get(digest.algorithm_name)
            digest_oid = DerObjectIdentifier(oid) if oid else None
        self._algorithm_oid = digest_oid
        self._for_signing = False
        self._key = None

    @property
    def algorithm_name(self) -> str:
        return self._digest.algorithm_name + "withRSA"

    def init(self, for_signing: bool, parameters) -> None:
        from org_bouncycastle.securityexceptions import InvalidKeyException
        self._for_signing = for_signing
        key = parameters.parameters if type(parameters).__name__ == "ParametersWithRandom" else parameters
        if for_signing and not key.is_private:
            raise InvalidKeyException("Signing requires private key.")
        if not for_signing and key.is_private:
            raise InvalidKeyException("Verification requires public key.")
        self._key = key
        self.reset()

    def update(self, input: int) -> None:
        self._digest.update(input)

    def block_update(self, input, in_off: int, length: int) -> None:
        self._digest.block_update(input, in_off, length)

    def _modulus_bytes(self) -> int:
        return (self._key.modulus.bit_length + 7) // 8

    def _digest_info(self, hash_value: bytes, with_null: bool = True) -> bytes:
        from org_bouncycastle.asn1types import DerNull, DerOctetString
        from org_bouncycastle.dersequence import DerSequence
        if self._algorithm_oid is None:
            return bytes(hash_value)
        algorithm = (DerSequence(self._algorithm_oid, DerNull.instance) if with_null
                     else DerSequence(self._algorithm_oid))
        return bytes(DerSequence(algorithm, DerOctetString(hash_value)).get_encoded())

    def generate_signature(self) -> bytearray:
        from org_bouncycastle._exceptions import DataLengthException
        if not self._for_signing:
            raise RuntimeError("RsaDigestSigner not initialised for signature generation.")
        hash_value = bytearray(self._digest.get_digest_size())
        self._digest.do_final(hash_value, 0)
        data = self._digest_info(bytes(hash_value))
        k = self._modulus_bytes()
        input_block = (self._key.modulus.bit_length - 1) // 8
        if len(data) > input_block - 10:
            raise DataLengthException("input data too large")
        block = b"\x01" + b"\xff" * (input_block - len(data) - 2) + b"\x00" + data
        n = self._key.modulus.to_int()
        m = int.from_bytes(block, "big")
        return bytearray(pow(m, self._key.exponent.to_int(), n).to_bytes(k, "big"))

    def verify_signature(self, signature) -> bool:
        if self._for_signing:
            raise RuntimeError("RsaDigestSigner not initialised for verification")
        hash_value = bytearray(self._digest.get_digest_size())
        self._digest.do_final(hash_value, 0)
        n = self._key.modulus.to_int()
        s = int.from_bytes(bytes(signature), "big")
        if s >= n:
            return False
        decoded = pow(s, self._key.exponent.to_int(), n)
        block = decoded.to_bytes((decoded.bit_length() + 7) // 8, "big")
        expected_len = (self._key.modulus.bit_length - 1) // 8
        if len(block) != expected_len or block[0] != 0x01:
            return False
        separator = block.find(b"\x00", 1)
        if separator < 9 or any(b != 0xFF for b in block[1:separator]):
            return False
        data = block[separator + 1:]
        if data == self._digest_info(bytes(hash_value)):
            return True
        return self._algorithm_oid is not None and data == self._digest_info(bytes(hash_value), with_null=False)

    def reset(self) -> None:
        self._digest.reset()
