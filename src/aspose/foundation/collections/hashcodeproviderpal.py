import struct
import uuid
from typing import overload
from aspose.foundation import _fast_paths


def _int32(value: int) -> int:
    value &= 0xFFFFFFFF
    return value - 0x100000000 if value & 0x80000000 else value


def _int_hash(value: int) -> int:
    # An int, short or byte hashes to itself; a long outside the int range
    # hashes its low and high halves together.
    if -0x80000000 <= value <= 0x7FFFFFFF:
        return value
    return _int32(value) ^ _int32(value >> 32)


def _double_hash(value: float) -> int:
    bits = struct.unpack("<q", struct.pack("<d", value))[0]
    # Every NaN, and both zeros, hash alike.
    if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
        bits &= 0x7FF0000000000000
    return _int32(bits) ^ _int32(bits >> 32)


def _char_hash(value: str) -> int:
    code = ord(value)
    return _int32(code | (code << 16))


def _guid_hash(value: str) -> int:
    # .NET folds a Guid as _a ^ (_b << 16 | _c) ^ (_f << 24 | _k); read from the
    # text, _a, _b and _c are the first three groups and _f, _k are bytes 10 and 15.
    raw = uuid.UUID(value).bytes
    a = int.from_bytes(raw[0:4], "big")
    b = int.from_bytes(raw[4:6], "big")
    c = int.from_bytes(raw[6:8], "big")
    return _int32(a ^ ((b << 16) | c) ^ ((raw[10] << 24) | raw[15]))


@overload
def get_hash_code(value: int, /) -> int: ...
@overload
def get_hash_code(value: float, /) -> int: ...
@overload
def get_hash_code(value: bool, /) -> int: ...
@overload
def get_hash_code(value: str, /) -> int: ...
def get_hash_code(value: int | float | bool | str, /) -> int:
    # Python cannot tell the C# overloads apart, so one body serves them. A bool
    # is tested first (it is an int); a float is a double; a one-character str is
    # a char; any other str is a Guid.
    if isinstance(value, bool):
        return 1 if value else 0
    if isinstance(value, int):
        return _int_hash(value)
    if isinstance(value, float):
        return _double_hash(value)
    if isinstance(value, str):
        return _char_hash(value) if len(value) == 1 else _guid_hash(value)
    raise TypeError(f"get_hash_code: no overload takes {type(value).__name__}")


def get_hash_code_ordinal_ignore_case(value: str) -> int:
    if _fast_paths.ENABLED and type(value) is str and value.isascii():
        h = _HASH_IGNORE_CASE_MEMO.get(value)
        if h is None:
            h = 0x811C9DC5
            for code in value.upper().encode("ascii"):
                h = ((h ^ code) * 0x01000193) & 0xFFFFFFFF
            h = _int32(h)
            if len(_HASH_IGNORE_CASE_MEMO) < 8192:
                _HASH_IGNORE_CASE_MEMO[value] = h
        return h
    return _get_hash_code_ordinal_ignore_case_port(value)


_HASH_IGNORE_CASE_MEMO: dict = {}

def _get_hash_code_ordinal_ignore_case_port(value: str) -> int:
    # Strings equal under ordinal ignore-case hash alike, so each character is
    # uppercased before it is folded into an FNV-1a hash.
    if not isinstance(value, str):
        raise TypeError("value must be a str")
    h = 0x811C9DC5
    for char in value:
        upper = char.upper()
        code = ord(upper if len(upper) == 1 else char)
        h = ((h ^ code) * 0x01000193) & 0xFFFFFFFF
    return _int32(h)
