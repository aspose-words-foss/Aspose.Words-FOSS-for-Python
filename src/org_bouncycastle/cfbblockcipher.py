"""Org.BouncyCastle.Crypto.Modes.CfbBlockCipher."""
from __future__ import annotations

from org_bouncycastle.iblockcipher import IBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class CfbBlockCipher(IBlockCipher):

    def __init__(self, cipher: IBlockCipher, bit_block_size: int) -> None:
        """CfbBlockCipher(IBlockCipher cipher, int bitBlockSize)."""
        if bit_block_size < 8 or bit_block_size % 8 != 0:
            raise ValueError("CFB" + str(bit_block_size) + " not supported")
        self._cipher = cipher
        self._block_size = bit_block_size // 8
        self._iv = bytearray(cipher.get_block_size())
        self._cfb_v = bytearray(cipher.get_block_size())
        self._cfb_out_v = bytearray(cipher.get_block_size())
        self._encrypting = False

    def get_underlying_cipher(self) -> IBlockCipher:
        return self._cipher

    @property
    def algorithm_name(self) -> str:
        return self._cipher.algorithm_name + "/CFB" + str(self._block_size * 8)

    @property
    def is_partial_block_okay(self) -> bool:
        return True

    def init(self, for_encryption: bool, parameters) -> None:
        from org_bouncycastle.parameterswithiv import ParametersWithIV
        self._encrypting = for_encryption
        if isinstance(parameters, ParametersWithIV):
            iv = parameters.get_iv()
            diff = len(self._iv) - len(iv)
            if diff < 0:
                self._iv[:] = iv[:len(self._iv)]
            else:
                self._iv[diff:] = iv
                _util.clear(self._iv, 0, diff)
            parameters = parameters.parameters
        self.reset()
        if parameters is not None:
            self._cipher.init(True, parameters)

    def get_block_size(self) -> int:
        return self._block_size

    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        if self._encrypting:
            return self._encrypt_block(input, in_off, output, out_off)
        return self._decrypt_block(input, in_off, output, out_off)

    def _encrypt_block(self, input, in_off: int, output, out_off: int) -> int:
        size = self._block_size
        _util.check_data_length(input, in_off, size, "input buffer too short")
        _util.check_output_length(output, out_off, size, "output buffer too short")
        self._cipher.process_block(self._cfb_v, 0, self._cfb_out_v, 0)
        for i in range(size):
            output[out_off + i] = self._cfb_out_v[i] ^ input[in_off + i]
        tail = len(self._cfb_v) - size
        self._cfb_v[:tail] = self._cfb_v[size:]
        self._cfb_v[tail:] = output[out_off:out_off + size]
        return size

    def _decrypt_block(self, input, in_off: int, output, out_off: int) -> int:
        size = self._block_size
        _util.check_data_length(input, in_off, size, "input buffer too short")
        _util.check_output_length(output, out_off, size, "output buffer too short")
        self._cipher.process_block(self._cfb_v, 0, self._cfb_out_v, 0)
        cipher_block = bytes(input[in_off:in_off + size])
        tail = len(self._cfb_v) - size
        self._cfb_v[:tail] = self._cfb_v[size:]
        self._cfb_v[tail:] = cipher_block
        for i in range(size):
            output[out_off + i] = self._cfb_out_v[i] ^ cipher_block[i]
        return size

    def get_current_iv(self) -> bytearray:
        return bytearray(self._cfb_v)

    def reset(self) -> None:
        self._cfb_v[:] = self._iv
        self._cipher.reset()
