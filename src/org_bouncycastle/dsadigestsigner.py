"""Org.BouncyCastle.Crypto.Signers.DsaDigestSigner — a DER SEQUENCE {r, s} signature."""
from __future__ import annotations

from org_bouncycastle.isigner import ISigner


class DsaDigestSigner(ISigner):

    def __init__(self, signer, digest) -> None:
        """DsaDigestSigner(IDsa signer, IDigest digest)."""
        self._dsa_signer = signer
        self._digest = digest
        self._for_signing = False

    @property
    def algorithm_name(self) -> str:
        return self._digest.algorithm_name + "with" + self._dsa_signer.algorithm_name

    def init(self, for_signing: bool, parameters) -> None:
        self._for_signing = for_signing
        key = parameters.parameters if type(parameters).__name__ == "ParametersWithRandom" else parameters
        if for_signing and not key.is_private:
            raise RuntimeError("Signing Requires Private Key.")
        if not for_signing and key.is_private:
            raise RuntimeError("Verification Requires Public Key.")
        self.reset()
        self._dsa_signer.init(for_signing, parameters)

    def update(self, input: int) -> None:
        self._digest.update(input)

    def block_update(self, input, in_off: int, length: int) -> None:
        self._digest.block_update(input, in_off, length)

    def generate_signature(self) -> bytearray:
        if not self._for_signing:
            raise RuntimeError("DSADigestSigner not initialised for signature generation.")
        from org_bouncycastle.asn1types import DerInteger
        from org_bouncycastle.dersequence import DerSequence
        hash_value = bytearray(self._digest.get_digest_size())
        self._digest.do_final(hash_value, 0)
        r, s = self._dsa_signer.generate_signature(hash_value)
        return DerSequence(DerInteger(r), DerInteger(s)).get_encoded()

    def verify_signature(self, signature) -> bool:
        if self._for_signing:
            raise RuntimeError("DSADigestSigner not initialised for verification")
        hash_value = bytearray(self._digest.get_digest_size())
        self._digest.do_final(hash_value, 0)
        try:
            from org_bouncycastle.asn1object import Asn1Object
            from org_bouncycastle.asn1types import DerInteger
            sequence = Asn1Object.from_byte_array(signature)
            if sequence.count != 2 or not all(isinstance(v, DerInteger) for v in sequence):
                return False
            return self._dsa_signer.verify_signature(hash_value, sequence[0].value, sequence[1].value)
        except Exception:
            return False

    def reset(self) -> None:
        self._digest.reset()
