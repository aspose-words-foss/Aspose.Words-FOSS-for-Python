"""Org.BouncyCastle.Crypto.BufferedBlockCipher."""
from __future__ import annotations

from org_bouncycastle.bufferedcipherbase import BufferedCipherBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
    from org_bouncycastle._exceptions import DataLengthException
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')
    DataLengthException = _lazy_import(globals(), 'DataLengthException', 'org_bouncycastle._exceptions', 'DataLengthException')


class BufferedBlockCipher(BufferedCipherBase):

    def __init__(self, cipher) -> None:
        """BufferedBlockCipher(IBlockCipher cipher)."""
        if cipher is None:
            raise ValueError("Value cannot be null.\nParameter name: cipher")
        self.cipher = cipher
        self.buf = bytearray(cipher.get_block_size())
        self.buf_off = 0
        self.for_encryption = False
        name = cipher.algorithm_name
        idx = name.find("/") + 1
        self._pgp_cfb = idx > 0 and name.startswith("PGP", idx)
        if self._pgp_cfb or cipher.is_partial_block_okay:
            self.partial_block_okay = True
        else:
            self.partial_block_okay = idx > 0 and any(
                name.startswith(mode, idx) for mode in ("OpenPGP", "SIC", "GCTR", "CFB", "OFB"))

    def get_underlying_cipher(self):
        return self.cipher

    @property
    def algorithm_name(self) -> str:
        return self.cipher.algorithm_name

    def init(self, for_encryption: bool, parameters) -> None:
        self.for_encryption = for_encryption
        self.reset()
        self.cipher.init(for_encryption, parameters)

    def get_block_size(self) -> int:
        return self.cipher.get_block_size()

    def get_update_output_size(self, length: int) -> int:
        total = length + self.buf_off
        if self._pgp_cfb:
            left_over = total % len(self.buf) - (self.cipher.get_block_size() + 2)
        else:
            left_over = total % len(self.buf)
        return total - left_over

    def get_output_size(self, length: int) -> int:
        return length + self.buf_off

    def _process_byte_to_output(self, input: int, output, out_off: int) -> int:
        self.buf[self.buf_off] = input & 0xFF
        self.buf_off += 1
        if self.buf_off == len(self.buf):
            if out_off + len(self.buf) > len(output):
                raise DataLengthException("output buffer too short")
            self.buf_off = 0
            return self.cipher.process_block(self.buf, 0, output, out_off)
        return 0

    def _process_byte_to_array(self, input: int):
        out_length = self.get_update_output_size(1)
        out_bytes = bytearray(out_length) if out_length > 0 else None
        pos = self._process_byte_to_output(input, out_bytes, 0)
        if out_length > 0 and pos < out_length:
            out_bytes = out_bytes[:pos]
        return out_bytes

    def _process_bytes_to_array(self, input, in_off: int, length: int):
        if input is None:
            raise ValueError("Value cannot be null.\nParameter name: input")
        if length < 1:
            return None
        out_length = self.get_update_output_size(length)
        out_bytes = bytearray(out_length) if out_length > 0 else None
        pos = self._process_bytes_to_output(input, in_off, length, out_bytes, 0)
        if out_length > 0 and pos < out_length:
            out_bytes = out_bytes[:pos]
        return out_bytes

    def _process_bytes_to_output(self, input, in_off: int, length: int, output, out_off: int) -> int:
        if length < 1:
            if length < 0:
                raise ValueError("Can't have a negative input length!")
            return 0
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
        if self.buf_off == len(self.buf):
            result_len += self.cipher.process_block(self.buf, 0, output, out_off + result_len)
            self.buf_off = 0
        return result_len

    def _do_final_to_array(self):
        out_bytes = self.EmptyBuffer
        length = self.get_output_size(0)
        if length > 0:
            out_bytes = bytearray(length)
            pos = self._do_final_to_output(out_bytes, 0)
            if pos < len(out_bytes):
                out_bytes = out_bytes[:pos]
        else:
            self.reset()
        return bytearray(out_bytes)

    def _do_final_input_to_array(self, input, in_off: int, in_len: int):
        if input is None:
            raise ValueError("Value cannot be null.\nParameter name: input")
        length = self.get_output_size(in_len)
        out_bytes = self.EmptyBuffer
        if length > 0:
            out_bytes = bytearray(length)
            pos = self._process_bytes_to_output(input, in_off, in_len, out_bytes, 0) if in_len > 0 else 0
            pos += self._do_final_to_output(out_bytes, pos)
            if pos < len(out_bytes):
                out_bytes = out_bytes[:pos]
        else:
            self.reset()
        return bytearray(out_bytes)

    def _do_final_to_output(self, output, out_off: int) -> int:
        try:
            if self.buf_off != 0:
                _util.check_data_length(output, out_off, self.buf_off, "output buffer too short for DoFinal()")
                if not self.partial_block_okay:
                    raise DataLengthException("data not block size aligned")
                self.cipher.process_block(self.buf, 0, self.buf, 0)
                result_len = self.buf_off
                self.buf_off = 0
                output[out_off:out_off + result_len] = self.buf[:result_len]
                return result_len
            return 0
        finally:
            self.reset()

    def reset(self) -> None:
        _util.clear(self.buf)
        self.buf_off = 0
        self.cipher.reset()
