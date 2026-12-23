"""Common digest implementation of the package on top of pycryptodome."""
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class HashDigest:
    _NAME = ""
    _FACTORY = None
    _DIGEST_SIZE = 0
    _BYTE_LENGTH = 0

    def __init__(self, other=None) -> None:
        """Default or copy constructor: Sha1Digest(Sha1Digest t)."""
        if other is not None:
            if type(other) is not type(self):
                raise ValueError("Cannot copy from " + type(other).__name__)
            self._hash = other._hash.copy()
        else:
            self._hash = type(self)._FACTORY()

    @property
    def algorithm_name(self) -> str:
        return self._NAME

    def get_digest_size(self) -> int:
        return self._DIGEST_SIZE

    def get_byte_length(self) -> int:
        return self._BYTE_LENGTH

    def update(self, input: int) -> None:
        self._hash.update(bytes([input & 0xFF]))

    def block_update(self, input, in_off: int, length: int) -> None:
        self._hash.update(_util.as_bytes(input, in_off, length))

    def do_final(self, output, out_off: int) -> int:
        digest = self._hash.digest()
        _util.check_output_length(output, out_off, len(digest), "output buffer too short")
        output[out_off:out_off + len(digest)] = digest
        self.reset()
        return len(digest)

    def reset(self) -> None:
        self._hash = type(self)._FACTORY()

    def copy(self):
        return type(self)(self)
