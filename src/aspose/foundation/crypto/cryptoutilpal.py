from __future__ import annotations
from aspose.foundation.crypto.cryptoutilpal_partial_part_1 import convert_der_to_ieee_1363, create_from_byte_array, create_holder, create_holder_for_pkcs_12, get_crypto_algorithm, get_crypto_algorithm_by_private_key, is_bytes_base_64, to_native_certificate
from aspose.foundation.crypto.cryptoutilpal_partial_part_2 import create_hash_algorithm, generate_dsa_signature, generate_ec_signature, generate_rsa_signature, generate_signature, get_crypto_algorithm_by_public_key, get_digest_algorithm_by_private_key, verify_ec_dsa_signature, verify_rsa_signature, verify_signature

from typing import overload

from dotnet.encoding import Encoding, UTF8Encoding
from dotnet.exceptions import ArgumentNullException, InvalidOperationException
from org_bouncycastle import (
    AsymmetricKeyParameter,
    DigestRandomGenerator,
    ECKeyParameters,
    HMac,
    MD2Digest,
    MD5Digest,
    RsaKeyParameters,
    Sha1Digest,
    Sha224Digest,
    Sha256Digest,
    Sha384Digest,
    Sha512Digest,
    X509Certificate,
)
from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
from aspose.foundation.crypto.dsaparameters import DsaParameters
from aspose.foundation.crypto.idigest import IDigest
from aspose.foundation.crypto.imac import IMac
from aspose.foundation.crypto.irandomgenerator import IRandomGenerator
from aspose.foundation.crypto.macwrapperpal import MacWrapperPal
from aspose.foundation.crypto.randomgeneratorwrapperpal import RandomGeneratorWrapperPal
from aspose.foundation.crypto.rsa import Rsa

__cr: int = 13
__nl: int = 10
__pad: int = 61
__base_64_alphabet: list[int] = Encoding.ASCII.get_bytes("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwx yz0123456789+/")


def convert_to_unsecure_string(securePassword: str) -> str:
    if securePassword is None:
        raise ArgumentNullException("securePassword")
    return securePassword


@overload
def create_h_mac(digestAlgorithm: DigestAlgorithm, /) -> IMac: ...
@overload
def create_h_mac(algorithm: str, /) -> IMac: ...
@overload
def create_h_mac(digestAlgorithm: DigestAlgorithm, key: list[int], /) -> IMac: ...
@overload
def create_h_mac(digestAlgorithm: DigestAlgorithm, key: str, /) -> IMac: ...
def create_h_mac(digestAlgorithm: DigestAlgorithm | str, key: list[int] | str = ..., /) -> IMac:
    if key is ...:
        if isinstance(digestAlgorithm, str):
            return create_h_mac(string_to_digest_algorithm(digestAlgorithm))
        return MacWrapperPal(HMac(create_hash_algorithm_native(digestAlgorithm)))
    if isinstance(key, str):
        key = UTF8Encoding().get_bytes(key)
    mac = create_h_mac(digestAlgorithm)
    mac.init(key)
    return mac


def create_hash_algorithm_native(algorithm: DigestAlgorithm) -> IDigest:
    if algorithm == DigestAlgorithm.Sha1:
        return Sha1Digest()
    if algorithm == DigestAlgorithm.Sha224:
        return Sha224Digest()
    if algorithm == DigestAlgorithm.Sha256:
        return Sha256Digest()
    if algorithm == DigestAlgorithm.Sha384:
        return Sha384Digest()
    if algorithm == DigestAlgorithm.Sha512:
        return Sha512Digest()
    if algorithm == DigestAlgorithm.MD2:
        return MD2Digest()
    if algorithm == DigestAlgorithm.MD5:
        return MD5Digest()
    raise InvalidOperationException("Unsupported hash algorithm.")


def create_random_generator(digestAlgorithm: DigestAlgorithm) -> IRandomGenerator:
    return RandomGeneratorWrapperPal(DigestRandomGenerator(create_hash_algorithm_native(digestAlgorithm)))


def create_rsa_from_public_key(certificateHolder: "CertificateHolderInternal") -> Rsa:
    pub_key = get_public_key(certificateHolder.certificate_bc)
    return Rsa(pub_key.modulus.to_byte_array_unsigned(), pub_key.exponent.to_byte_array_unsigned())


def get_digest_algorithm(key: AsymmetricKeyParameter) -> DigestAlgorithm:
    if isinstance(key, RsaKeyParameters):
        bit_length = key.modulus.bit_length
        if bit_length == 1792:
            return DigestAlgorithm.Sha224
        if bit_length == 2048:
            return DigestAlgorithm.Sha256
        if bit_length == 3072:
            return DigestAlgorithm.Sha384
        if bit_length == 4096:
            return DigestAlgorithm.Sha512
        return DigestAlgorithm.Sha1
    return DigestAlgorithm.Sha256 if isinstance(key, ECKeyParameters) else DigestAlgorithm.Sha1


def get_dsa_parameters_from_public_key(certificateHolder: "CertificateHolderInternal") -> DsaParameters:
    pub_key = get_public_key(certificateHolder.certificate_bc)
    parameters = DsaParameters()
    parameters.p = pub_key.parameters.p.to_byte_array_unsigned()
    parameters.q = pub_key.parameters.q.to_byte_array_unsigned()
    parameters.g = pub_key.parameters.g.to_byte_array_unsigned()
    parameters.y = pub_key.y.to_byte_array_unsigned()
    return parameters


def get_encoded_data(certificateHolder: "CertificateHolderInternal") -> list[int]:
    return certificateHolder.certificate_bc.get_encoded()


def get_issuer(certificateHolder: "CertificateHolderInternal") -> str:
    return certificateHolder.certificate_bc.issuer_dn.to_string()


def get_public_key(cert: X509Certificate) -> AsymmetricKeyParameter:
    return cert.get_public_key()


def get_serial_number(certificateHolder: "CertificateHolderInternal") -> str:
    return certificateHolder.certificate_bc.serial_number.to_string()


def string_to_digest_algorithm(algorithmName: str) -> DigestAlgorithm:
    if algorithmName == "SHA1":
        return DigestAlgorithm.Sha1
    if algorithmName == "SHA224":
        return DigestAlgorithm.Sha224
    if algorithmName in ("SHA256", "http://www.w3.org/2000/09/xmldsig#sha256"):
        return DigestAlgorithm.Sha256
    if algorithmName == "SHA384":
        return DigestAlgorithm.Sha384
    if algorithmName == "SHA512":
        return DigestAlgorithm.Sha512
    if algorithmName == "MD2":
        return DigestAlgorithm.MD2
    if algorithmName == "MD5":
        return DigestAlgorithm.MD5
    raise InvalidOperationException("Unsupported hash algorithm.")