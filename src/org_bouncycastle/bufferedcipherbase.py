"""Org.BouncyCastle.Crypto.BufferedCipherBase — IBufferedCipher overloads implemented through each other."""
from __future__ import annotations

from org_bouncycastle.ibufferedcipher import IBufferedCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle._exceptions import DataLengthException
else:
    DataLengthException = _lazy_import(globals(), 'DataLengthException', 'org_bouncycastle._exceptions', 'DataLengthException')


class BufferedCipherBase(IBufferedCipher):
    EmptyBuffer = bytearray()
    empty_buffer = EmptyBuffer

    def process_byte(self, *args):
        if len(args) == 1:
            return self._process_byte_to_array(args[0])
        if len(args) == 3:
            return self._process_byte_to_output(*args)
        raise TypeError("ProcessByte takes (input) or (input, output, outOff)")

    def process_bytes(self, *args):
        if len(args) == 1:
            return self._process_bytes_to_array(args[0], 0, len(args[0]))
        if len(args) == 3 and isinstance(args[1], int):
            return self._process_bytes_to_array(*args)
        if len(args) == 3:
            return self._process_bytes_to_output(args[0], 0, len(args[0]), args[1], args[2])
        if len(args) == 5:
            return self._process_bytes_to_output(*args)
        raise TypeError("no ProcessBytes overload takes " + str(len(args)) + " arguments")

    def do_final(self, *args):
        if len(args) == 0:
            return self._do_final_to_array()
        if len(args) == 1:
            return self._do_final_input_to_array(args[0], 0, len(args[0]))
        if len(args) == 2:
            return self._do_final_to_output(*args)
        if len(args) == 3 and isinstance(args[1], int):
            return self._do_final_input_to_array(*args)
        if len(args) == 3:
            return self._do_final_input_to_output(args[0], 0, len(args[0]), args[1], args[2])
        if len(args) == 5:
            return self._do_final_input_to_output(*args)
        raise TypeError("no DoFinal overload takes " + str(len(args)) + " arguments")

    @staticmethod
    def _copy_out(out_bytes, output, out_off: int) -> int:
        if out_bytes is None:
            return 0
        if out_off + len(out_bytes) > len(output):
            raise DataLengthException("output buffer too short")
        output[out_off:out_off + len(out_bytes)] = out_bytes
        return len(out_bytes)

    def _process_byte_to_array(self, input: int):
        raise NotImplementedError

    def _process_byte_to_output(self, input: int, output, out_off: int) -> int:
        return self._copy_out(self._process_byte_to_array(input), output, out_off)

    def _process_bytes_to_array(self, input, in_off: int, length: int):
        raise NotImplementedError

    def _process_bytes_to_output(self, input, in_off: int, length: int, output, out_off: int) -> int:
        return self._copy_out(self._process_bytes_to_array(input, in_off, length), output, out_off)

    def _do_final_to_array(self):
        raise NotImplementedError

    def _do_final_input_to_array(self, input, in_off: int, length: int):
        raise NotImplementedError

    def _do_final_to_output(self, output, out_off: int) -> int:
        return self._copy_out(self._do_final_to_array(), output, out_off)

    def _do_final_input_to_output(self, input, in_off: int, length: int, output, out_off: int) -> int:
        n = self._process_bytes_to_output(input, in_off, length, output, out_off)
        return n + self._do_final_to_output(output, out_off + n)
