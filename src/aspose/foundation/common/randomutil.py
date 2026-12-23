import enum
import threading
import struct
import uuid

from aspose.foundation.base import arrayutil
from aspose.foundation.crypto import cryptoutilpal
from aspose.foundation.crypto import digestalgorithm
from aspose.foundation.crypto import hashutil
from dotnet.exceptions import InvalidOperationException
from org_bouncycastle import SecureRandom

__test_mode = threading.local()
__last_pseudorandom_initializer = threading.local()
__random_generator = threading.local()


def get_random_bytes_array(length: int) -> list[int]:
    if getattr(__random_generator, "value", None) is None:
        __random_generator.value = cryptoutilpal.create_random_generator(
            digestalgorithm.DigestAlgorithm.Sha256
        )
        if not getattr(__test_mode, "value", False):
            # WORDSNET-17450 Add seed to ensure random bytes are different every time it is generated.
            seed = SecureRandom.get_seed(length)
            __random_generator.value.add_seed_material(seed)

    bytes_ = [0] * length
    __random_generator.value.next_bytes(bytes_)
    return bytes_


def get_test_hash_code(value: object) -> int:
    if isinstance(value, (list, bytes, bytearray)):
        value = arrayutil.dump_array(value, 0, min(256, len(value)))

    if isinstance(value, str):
        return hashutil.net_get_hash_code(value)

    if isinstance(value, enum.Enum) or (isinstance(value, int) and not isinstance(value, bool)):
        return int(value)

    raise InvalidOperationException("Type of object is not supported.")


def new_guid(*initializers: object) -> str:
    if not getattr(__test_mode, "value", False):
        return str(uuid.uuid4())

    if len(initializers) == 0:
        initial = getattr(__last_pseudorandom_initializer, "value", 0)
        __last_pseudorandom_initializer.value = ((initial + 1 + 2**31) & 0xFFFFFFFF) - 2**31
        initializers = (initial,)

    guid = [0] * 16
    offset = 0
    for obj in initializers:
        new_hash = get_test_hash_code(obj) ^ int.from_bytes(
            bytes(guid[offset:offset + 4]), "little", signed=True
        )
        arrayutil.write_u_int_32_to_byte_array(new_hash, guid, offset)
        offset = (offset + 4) % 16

    part1 = int.from_bytes(bytes(guid[0:4]), "little")
    part2 = int.from_bytes(bytes(guid[4:6]), "little")
    part3 = int.from_bytes(bytes(guid[6:8]), "little")
    tail = bytes(guid[8:16]).hex()
    return f"{part1:08x}-{part2:04x}-{part3:04x}-{tail[:4]}-{tail[4:]}"


def reset() -> None:
    __last_pseudorandom_initializer.value = 0
    __random_generator.value = None


def reset_test_mode() -> None:
    __test_mode.value = False


def set_test_mode() -> None:
    __test_mode.value = True
    reset()

def guid_hash_code(guid: str) -> int:
    a, b, c, d = struct.unpack("<4i", uuid.UUID(guid).bytes_le)
    return a ^ b ^ c ^ d
