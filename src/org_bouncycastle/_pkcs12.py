"""PKCS#12 (RFC 7292): key derivation, MAC and PBE decryption — as PbeUtilities in BouncyCastle."""
from __future__ import annotations

import hashlib
import hmac

from Crypto.Cipher import AES, ARC2, ARC4, DES3

PBE_SHA1 = {
    "1.2.840.113549.1.12.1.1": ("RC4", 16),
    "1.2.840.113549.1.12.1.2": ("RC4", 5),
    "1.2.840.113549.1.12.1.3": ("DES3", 24),
    "1.2.840.113549.1.12.1.4": ("DES3", 16),
    "1.2.840.113549.1.12.1.5": ("RC2", 16),
    "1.2.840.113549.1.12.1.6": ("RC2", 5),
}
PBES2 = "1.2.840.113549.1.5.13"
PBKDF2 = "1.2.840.113549.1.5.12"
PRF = {"1.2.840.113549.2.7": "sha1", "1.2.840.113549.2.8": "sha224", "1.2.840.113549.2.9": "sha256",
       "1.2.840.113549.2.10": "sha384", "1.2.840.113549.2.11": "sha512"}
SCHEMES = {"2.16.840.1.101.3.4.1.2": ("AES", 16), "2.16.840.1.101.3.4.1.22": ("AES", 24),
           "2.16.840.1.101.3.4.1.42": ("AES", 32), "1.2.840.113549.3.7": ("DES3", 24)}
DIGESTS = {"1.3.14.3.2.26": "sha1", "2.16.840.1.101.3.4.2.4": "sha224", "2.16.840.1.101.3.4.2.1": "sha256",
           "2.16.840.1.101.3.4.2.2": "sha384", "2.16.840.1.101.3.4.2.3": "sha512",
           "1.2.840.113549.2.5": "md5"}


def password_to_bytes(password, wrong_pkcs12_zero: bool = False) -> bytes:
    """Pkcs12PasswordToBytes: BMPString with two zero bytes at the end."""
    if password is None:
        return b""
    text = "".join(password)
    if len(text) == 0:
        return b"\x00\x00" if wrong_pkcs12_zero else b""
    return text.encode("utf-16-be") + b"\x00\x00"


def _fill(data: bytes, v: int) -> bytes:
    if not data:
        return b""
    n = v * ((len(data) + v - 1) // v)
    return (data * (n // len(data) + 1))[:n]


def kdf(hash_name: str, password: bytes, salt: bytes, ident: int, iterations: int, length: int) -> bytes:
    u = hashlib.new(hash_name).digest_size
    v = hashlib.new(hash_name).block_size
    d = bytes([ident]) * v
    i = bytearray(_fill(salt, v) + _fill(password, v))
    out = b""
    for _ in range((length + u - 1) // u):
        a = hashlib.new(hash_name, d + bytes(i)).digest()
        for _ in range(1, iterations):
            a = hashlib.new(hash_name, a).digest()
        out += a
        b = int.from_bytes((a * (v // u + 1))[:v], "big") + 1
        for j in range(0, len(i), v):
            block = (int.from_bytes(i[j:j + v], "big") + b) & ((1 << (8 * v)) - 1)
            i[j:j + v] = block.to_bytes(v, "big")
    return out[:length]


def mac(hash_name: str, password, salt: bytes, iterations: int, data: bytes, wrong_zero: bool) -> bytes:
    size = hashlib.new(hash_name).digest_size
    key = kdf(hash_name, password_to_bytes(password, wrong_zero), salt, 3, iterations, size)
    return hmac.new(key, data, hash_name).digest()


def _unpad(data: bytes, block: int) -> bytes:
    pad = data[-1] if data else 0
    if pad < 1 or pad > block or data[-pad:] != bytes([pad]) * pad:
        raise OSError("PKCS12 key store MAC invalid - wrong password or corrupted file.")
    return data[:-pad]


def decrypt(algorithm, password, wrong_zero: bool, data: bytes) -> bytes:
    """algorithm — AlgorithmIdentifier as DerSequence(OID, parameters)."""
    oid = algorithm[0].id
    params = algorithm[1] if algorithm.count > 1 else None
    if oid in PBE_SHA1:
        cipher, key_len = PBE_SHA1[oid]
        salt = bytes(params[0].get_octets())
        iterations = params[1].value.to_int()
        pwd = password_to_bytes(password, wrong_zero)
        key = kdf("sha1", pwd, salt, 1, iterations, key_len)
        if cipher == "RC4":
            return ARC4.new(key).decrypt(data)
        iv = kdf("sha1", pwd, salt, 2, iterations, 8)
        if cipher == "DES3":
            if key_len == 16:
                key = key + key[:8]
            return _unpad(DES3.new(DES3.adjust_key_parity(key), DES3.MODE_CBC, iv).decrypt(data), 8)
        return _unpad(ARC2.new(key, ARC2.MODE_CBC, iv, effective_keylen=key_len * 8).decrypt(data), 8)
    if oid == PBES2:
        kdf_alg, scheme = params[0], params[1]
        if kdf_alg[0].id != PBKDF2:
            raise NotImplementedError("PBES2 key derivation " + kdf_alg[0].id + " is not supported")
        kdf_params = kdf_alg[1]
        salt = bytes(kdf_params[0].get_octets())
        iterations = kdf_params[1].value.to_int()
        prf = "sha1"
        for extra in list(kdf_params)[2:]:
            if hasattr(extra, "count") and extra.count >= 1:
                prf = PRF.get(extra[0].id, prf)
        name, key_len = SCHEMES.get(scheme[0].id, (None, 0))
        if name is None:
            raise NotImplementedError("PBES2 encryption scheme " + scheme[0].id + " is not supported")
        iv = bytes(scheme[1].get_octets())
        text = "".join(password) if password is not None else ""
        key = hashlib.pbkdf2_hmac(prf, text.encode("utf-8"), salt, iterations, key_len)
        if name == "AES":
            return _unpad(AES.new(key, AES.MODE_CBC, iv).decrypt(data), 16)
        return _unpad(DES3.new(DES3.adjust_key_parity(key), DES3.MODE_CBC, iv).decrypt(data), 8)
    raise NotImplementedError("PBE algorithm " + oid + " is not supported")
