"""Org.BouncyCastle.Crypto.Paddings.PaddedBufferedBlockCipher."""
from __future__ import annotations

from org_bouncycastle.bufferedblockcipher import BufferedBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
    from org_bouncycastle._exceptions import DataLengthException
    from org_bouncycastle._exceptions import OutputLengthException
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')
    DataLengthException = _lazy_import(globals(), 'DataLengthException', 'org_bouncycastle._exceptions', 'DataLengthException')
    OutputLengthException = _lazy_import(globals(), 'OutputLengthException', 'org_bouncycastle._exceptions', 'OutputLengthException')


class PaddedBufferedBlockCipher(BufferedBlockCipher):

    def __init__(self, cipher, padding=None) -> None:
        """PaddedBufferedBlockCipher(IBlockCipher cipher, IBlockCipherPadding padding),
        PaddedBufferedBlockCipher(IBlockCipher cipher) — with Pkcs7Padding."""
        super().__init__(cipher)
        if padding is None:
            from org_bouncycastle.pkcs7padding import Pkcs7Padding
            padding = Pkcs7Padding()
        self.padding = padding

    @property
    def algorithm_name(self) -> str:
        return self.cipher.algorithm_name

    def init(self, for_encryption: bool, parameters) -> None:
        self.for_encryption = for_encryption
        init_random = None
        if type(parameters).__name__ == "ParametersWithRandom":
            init_random = parameters.random
            parameters = parameters.parameters
        self.reset()
        self.padding.init(init_random)
        self.cipher.init(for_encryption, parameters)

    def get_output_size(self, length: int) -> int:
        total = length + self.buf_off
        left_over = total % len(self.buf)
        if left_over == 0:
            return total + len(self.buf) if self.for_encryption else total
        return total - left_over + len(self.buf)

    def get_update_output_size(self, length: int) -> int:
        total = length + self.buf_off
        left_over = total % len(self.buf)
        if left_over == 0:
            return max(0, total - len(self.buf))
        return total - left_over

    def _process_byte_to_output(self, input: int, output, out_off: int) -> int:
        result_len = 0
        if self.buf_off == len(self.buf):
            result_len = self.cipher.process_block(self.buf, 0, output, out_off)
            self.buf_off = 0
        self.buf[self.buf_off] = input & 0xFF
        self.buf_off += 1
        return result_len

    def _process_bytes_to_output(self, input, in_off: int, length: int, output, out_off: int) -> int:
        if length < 0:
            raise ValueError("Can't have a negative input length!")
        block_size = self.get_block_size()
        out_length = self.get_update_output_size(length)
        if out_length > 0:
            _util.check_output_length(output, out_off, out_length, "output buffer too short")
        result_len = 0
        gap_len = len(self.buf) - self.buf_off
        if length > gap_len:
            _util.array_copy(input, in_off, self.buf, self.buf_off, gap_len)
            result_len += self.cipher.process_block(self.buf, 0, output, out_off)
            self.buf_off = 0
            length -= gap_len
            in_off += gap_len
            while length > len(self.buf):
                result_len += self.cipher.process_block(input, in_off, output, out_off + result_len)
                length -= block_size
                in_off += block_size
        _util.array_copy(input, in_off, self.buf, self.buf_off, length)
        self.buf_off += length
        return result_len

    def _do_final_to_output(self, output, out_off: int) -> int:
        block_size = self.cipher.get_block_size()
        result_len = 0
        if self.for_encryption:
            if self.buf_off == block_size:
                if out_off + 2 * block_size > len(output):
                    self.reset()
                    raise OutputLengthException("output buffer too short")
                result_len = self.cipher.process_block(self.buf, 0, output, out_off)
                self.buf_off = 0
            self.padding.add_padding(self.buf, self.buf_off)
            _util.check_output_length(output, out_off + result_len, block_size, "output buffer too short")
            result_len += self.cipher.process_block(self.buf, 0, output, out_off + result_len)
            self.reset()
        else:
            if self.buf_off == block_size:
                result_len = self.cipher.process_block(self.buf, 0, self.buf, 0)
                self.buf_off = 0
            else:
                self.reset()
                raise DataLengthException("last block incomplete in decryption")
            try:
                result_len -= self.padding.pad_count(self.buf)
                _util.array_copy(self.buf, 0, output, out_off, result_len)
            finally:
                self.reset()
        return result_len
