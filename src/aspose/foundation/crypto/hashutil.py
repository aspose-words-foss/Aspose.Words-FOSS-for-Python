import typing
from typing import overload

from aspose.foundation.crypto.cryptoutilpal import create_hash_algorithm
from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
from dotnet.encoding import streams
from dotnet.exceptions import ArgumentNullException
from aspose.foundation.crypto.idigest import IDigest


@overload
def compute_hash(digestAlgorithm: DigestAlgorithm, input: list[int], offset: int, length: int, /) -> list[int]: ...
@overload
def compute_hash(digestAlgorithm: DigestAlgorithm, input: list[int], /) -> list[int]: ...
@overload
def compute_hash(digest: IDigest, input: list[int], offset: int, length: int, /) -> list[int]: ...
@overload
def compute_hash(digest: IDigest, input: list[int], /) -> list[int]: ...
@overload
def compute_hash(digestAlgorithm: DigestAlgorithm, inputStream: typing.IO[bytes], /) -> list[int]: ...
def compute_hash(digestAlgorithm: DigestAlgorithm | IDigest, input: list[int] | typing.IO[bytes], offset: int = ..., length: int = ..., /) -> list[int]:
    if isinstance(digestAlgorithm, DigestAlgorithm):
        digest = create_hash_algorithm(digestAlgorithm)
    else:
        digest = digestAlgorithm
    if hasattr(input, "read"):
        digest.reset()
        buffer = [0] * 4096
        while True:
            bytes_read = streams.read(input, buffer, 0, 4096)
            if bytes_read > 0:
                digest.block_update(buffer, 0, bytes_read)
            if bytes_read <= 0:
                break
    else:
        if input is None:
            raise ArgumentNullException("input")
        if offset is ...:
            offset = 0
        if length is ...:
            length = len(input)
        digest.reset()
        digest.block_update(input, offset, length)
    digest_bytes = [0] * digest.get_digest_size()
    digest.do_final(digest_bytes, 0)
    return digest_bytes


def get_sha_512_hash(bytes: list[int]) -> "BytesHash":
    from aspose.foundation.collections.auto.byteshash import BytesHash

    return BytesHash(bytes)


def net_get_hash_code(str: str) -> int:
    def wrap(x: int) -> int:
        return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    units: list[int] = []
    for ch in str:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units.append(0xD800 + (code >> 10))
            units.append(0xDC00 + (code & 0x3FF))
        else:
            units.append(code)

    num = 352654597
    num2 = num
    num_ptr = 0
    i = len(units)
    while i > 0:
        int1 = units[num_ptr]
        int2 = units[num_ptr + 1] if i > 1 else 0
        int3 = units[num_ptr + 2] if i > 2 else 0
        int4 = units[num_ptr + 3] if i > 3 else 0

        intch1 = wrap((int2 << 16) + int1)
        intch2 = wrap((int4 << 16) + int3)

        num = wrap((((num << 5) + num) + (num >> 27)) ^ intch1)
        if i <= 2:
            break
        num2 = wrap((((num2 << 5) + num2) + (num2 >> 27)) ^ intch2)
        num_ptr += 4
        i -= 4
    return wrap(num + (num2 * 1566083941))