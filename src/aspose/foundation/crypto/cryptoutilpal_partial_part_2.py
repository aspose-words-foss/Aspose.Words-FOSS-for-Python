from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto.cryptoalgorithm import CryptoAlgorithm
    from aspose.foundation.crypto.cryptoutilpal_partial_part_1 import convert_der_to_ieee_1363
    from aspose.foundation.crypto.cryptoutilpal_partial_part_1 import get_crypto_algorithm
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.crypto.digestwrapperpal import DigestWrapperPal
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.crypto.idigest import IDigest
    from org_bouncycastle import BigInteger
    from org_bouncycastle import DsaDigestSigner
    from org_bouncycastle import DsaPrivateKeyParameters
    from org_bouncycastle import DsaPublicKeyParameters
    from org_bouncycastle import DsaSigner
    from org_bouncycastle import ECDsaSigner
    from org_bouncycastle import ECPrivateKeyParameters
    from org_bouncycastle import ICipherParameters
    from org_bouncycastle import IDsa
    from org_bouncycastle import RsaDigestSigner
    from org_bouncycastle import RsaKeyParameters
    from org_bouncycastle import RsaPrivateCrtKeyParameters
else:
    CryptoAlgorithm = _lazy_import(globals(), 'CryptoAlgorithm', 'aspose.foundation.crypto.cryptoalgorithm', 'CryptoAlgorithm')
    convert_der_to_ieee_1363 = _lazy_import(globals(), 'convert_der_to_ieee_1363', 'aspose.foundation.crypto.cryptoutilpal_partial_part_1', 'convert_der_to_ieee_1363')
    get_crypto_algorithm = _lazy_import(globals(), 'get_crypto_algorithm', 'aspose.foundation.crypto.cryptoutilpal_partial_part_1', 'get_crypto_algorithm')
    DigestWrapperPal = _lazy_import(globals(), 'DigestWrapperPal', 'aspose.foundation.crypto.digestwrapperpal', 'DigestWrapperPal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    BigInteger = _lazy_import(globals(), 'BigInteger', 'org_bouncycastle', 'BigInteger')
    DsaDigestSigner = _lazy_import(globals(), 'DsaDigestSigner', 'org_bouncycastle', 'DsaDigestSigner')
    DsaPublicKeyParameters = _lazy_import(globals(), 'DsaPublicKeyParameters', 'org_bouncycastle', 'DsaPublicKeyParameters')
    DsaSigner = _lazy_import(globals(), 'DsaSigner', 'org_bouncycastle', 'DsaSigner')
    ECDsaSigner = _lazy_import(globals(), 'ECDsaSigner', 'org_bouncycastle', 'ECDsaSigner')
    RsaDigestSigner = _lazy_import(globals(), 'RsaDigestSigner', 'org_bouncycastle', 'RsaDigestSigner')
    RsaKeyParameters = _lazy_import(globals(), 'RsaKeyParameters', 'org_bouncycastle', 'RsaKeyParameters')


@overload
def create_hash_algorithm(digestAlgorithm: DigestAlgorithm, /) -> IDigest: ...
@overload
def create_hash_algorithm(algorithmName: str, /) -> IDigest: ...
def create_hash_algorithm(digestAlgorithm: DigestAlgorithm | str, /) -> IDigest:
    from aspose.foundation.crypto import cryptoutilpal

    if isinstance(digestAlgorithm, str):
        return create_hash_algorithm(cryptoutilpal.string_to_digest_algorithm(digestAlgorithm))
    return DigestWrapperPal(cryptoutilpal.create_hash_algorithm_native(digestAlgorithm))


def generate_dsa_signature(privateKey: DsaPrivateKeyParameters, digest: list[int], digestAlgorithm: DigestAlgorithm) -> list[int]:
    from aspose.foundation.crypto import cryptoutilpal

    dsa = DsaSigner()
    digest_signer = DsaDigestSigner(dsa, cryptoutilpal.create_hash_algorithm_native(digestAlgorithm))
    digest_signer.init(True, privateKey)
    digest_signer.block_update(digest, 0, len(digest))
    signature = digest_signer.generate_signature()

    return convert_der_to_ieee_1363(signature)


def generate_ec_signature(privateKey: ECPrivateKeyParameters, digest: list[int], digestAlgorithm: DigestAlgorithm) -> list[int]:
    from aspose.foundation.crypto import hashutil

    signer = ECDsaSigner()
    signer.init(True, privateKey)

    hash_ = hashutil.compute_hash(create_hash_algorithm(digestAlgorithm), digest)
    signature_sequence = signer.generate_signature(hash_)

    r = signature_sequence[0].to_byte_array()
    s = signature_sequence[1].to_byte_array()

    # In ECDSA the R and S are integers presenting cartesian coordinates, and their value is not always filling
    # all bytes of the field. Not filled bytes in R and S for ASN.1 should be filled with zeroes or 0xFF.
    length = privateKey.parameters.curve.field_size // 8 + 1
    signature = [0] * (length * 2)

    # Fill with R bytes.
    offset = length - len(r)
    signature[offset:offset + len(r)] = r

    # Fill with S bytes.
    offset = length + (length - len(s))
    signature[offset:offset + len(s)] = s

    return signature


def generate_rsa_signature(privateKey: RsaPrivateCrtKeyParameters, digest: list[int], digestAlgorithm: DigestAlgorithm) -> list[int]:
    from aspose.foundation.crypto import cryptoutilpal

    digest_signer = RsaDigestSigner(cryptoutilpal.create_hash_algorithm_native(digestAlgorithm))
    digest_signer.init(True, RsaKeyParameters(True, privateKey.modulus, privateKey.exponent))
    digest_signer.block_update(digest, 0, len(digest))
    return digest_signer.generate_signature()


def generate_signature(certificateHolder: "CertificateHolderInternal", digest: list[int], digestAlgorithm: DigestAlgorithm) -> list[int]:
    private_key = certificateHolder.private_key_bc
    algorithm = get_crypto_algorithm(private_key)

    if algorithm == CryptoAlgorithm.DSA:
        return generate_dsa_signature(private_key, digest, digestAlgorithm)
    if algorithm == CryptoAlgorithm.RSA:
        return generate_rsa_signature(private_key, digest, digestAlgorithm)
    if algorithm == CryptoAlgorithm.ECDSA:
        return generate_ec_signature(private_key, digest, digestAlgorithm)
    raise InvalidOperationException("Unexpected CryptoAlgorithm value.")


def get_crypto_algorithm_by_public_key(certificateHolder: "CertificateHolderInternal") -> CryptoAlgorithm:
    from aspose.foundation.crypto import cryptoutilpal

    return get_crypto_algorithm(cryptoutilpal.get_public_key(certificateHolder.certificate_bc))


def get_digest_algorithm_by_private_key(certificateHolder: "CertificateHolderInternal") -> DigestAlgorithm:
    from aspose.foundation.crypto import cryptoutilpal

    return cryptoutilpal.get_digest_algorithm(certificateHolder.private_key_bc)


def verify_ec_dsa_signature(publicKey: ICipherParameters, digestAlgorithm: DigestAlgorithm, signedInfoBytes: list[int], signature: list[int]) -> bool:
    from aspose.foundation.crypto import hashutil

    signer: IDsa = DsaSigner() if isinstance(publicKey, DsaPublicKeyParameters) else ECDsaSigner()
    signer.init(False, publicKey)

    hash_ = hashutil.compute_hash(create_hash_algorithm(digestAlgorithm), signedInfoBytes)

    length = len(signature) // 2
    r_bytes = signature[0:length]
    s_bytes = signature[length:2 * length]

    r = BigInteger(1, r_bytes)
    s = BigInteger(1, s_bytes)

    return signer.verify_signature(hash_, r, s)


def verify_rsa_signature(publicKey: RsaKeyParameters, digestAlgorithm: DigestAlgorithm, signedInfoBytes: list[int], signature: list[int]) -> bool:
    from aspose.foundation.crypto import cryptoutilpal

    digest_signer = RsaDigestSigner(cryptoutilpal.create_hash_algorithm_native(digestAlgorithm))
    digest_signer.init(False, RsaKeyParameters(False, publicKey.modulus, publicKey.exponent))
    digest_signer.block_update(signedInfoBytes, 0, len(signedInfoBytes))
    return digest_signer.verify_signature(signature)


def verify_signature(certificateHolder: "CertificateHolderInternal", digestAlgorithm: DigestAlgorithm, signedInfoBytes: list[int], signature: list[int]) -> bool:
    from aspose.foundation.crypto import cryptoutilpal

    public_key = cryptoutilpal.get_public_key(certificateHolder.certificate_bc)
    algorithm = get_crypto_algorithm(public_key)

    if algorithm in (CryptoAlgorithm.DSA, CryptoAlgorithm.ECDSA):
        return verify_ec_dsa_signature(public_key, digestAlgorithm, signedInfoBytes, signature)
    if algorithm == CryptoAlgorithm.RSA:
        return verify_rsa_signature(public_key, digestAlgorithm, signedInfoBytes, signature)
    raise InvalidOperationException("Unexpected CryptoAlgorithm value.")