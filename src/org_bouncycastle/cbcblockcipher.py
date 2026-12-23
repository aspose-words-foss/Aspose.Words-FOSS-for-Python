"""Org.BouncyCastle.Crypto.Modes.CbcBlockCipher."""
from __future__ import annotations

from org_bouncycastle.iblockcipher import IBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class CbcBlockCipher(IBlockCipher):

    def __init__(self, cipher: IBlockCipher) -> None:
        self._cipher = cipher
        self._block_size = cipher.get_block_size()
        self._iv = bytearray(self._block_size)
        self._cbc_v = bytearray(self._block_size)
        self._cbc_next_v = bytearray(self._block_size)
        self._encrypting = False

    def get_underlying_cipher(self) -> IBlockCipher:
        return self._cipher

    @property
    def algorithm_name(self) -> str:
        return self._cipher.algorithm_name + "/CBC"

    @property
    def is_partial_block_okay(self) -> bool:
        return False

    def init(self, for_encryption: bool, parameters) -> None:
        from org_bouncycastle.parameterswithiv import ParametersWithIV
        old_encrypting = self._encrypting
        self._encrypting = for_encryption
        if isinstance(parameters, ParametersWithIV):
            iv = parameters.get_iv()
            if len(iv) != self._block_size:
                raise ValueError("initialisation vector must be the same length as block size")
            self._iv[:] = iv
            parameters = parameters.parameters
        self.reset()
        if parameters is not None:
            self._cipher.init(for_encryption, parameters)
        elif old_encrypting != for_encryption:
            raise ValueError("cannot change encrypting state without providing key.")

    def get_block_size(self) -> int:
        return self._cipher.get_block_size()

    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        if self._encrypting:
            return self._encrypt_block(input, in_off, output, out_off)
        return self._decrypt_block(input, in_off, output, out_off)

    def reset(self) -> None:
        self._cbc_v[:] = self._iv
        _util.clear(self._cbc_next_v)
        self._cipher.reset()

    def _encrypt_block(self, input, in_off: int, output, out_off: int) -> int:
        size = self._block_size
        _util.check_data_length(input, in_off, size, "input buffer too short")
        for i in range(size):
            self._cbc_v[i] ^= input[in_off + i]
        length = self._cipher.process_block(self._cbc_v, 0, output, out_off)
        self._cbc_v[:] = output[out_off:out_off + size]
        return length

    def _decrypt_block(self, input, in_off: int, output, out_off: int) -> int:
        size = self._block_size
        _util.check_data_length(input, in_off, size, "input buffer too short")
        self._cbc_next_v[:] = input[in_off:in_off + size]
        length = self._cipher.process_block(input, in_off, output, out_off)
        for i in range(size):
            output[out_off + i] ^= self._cbc_v[i]
        self._cbc_v, self._cbc_next_v = self._cbc_next_v, self._cbc_v
        return length
