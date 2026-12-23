from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter


def _get(values: list[int], index: int) -> int:
    # A C# array read: a negative index is out of range, it does not count from the end.
    if 0 <= index < len(values):
        return values[index]
    raise IndexError("Index was outside the bounds of the array.")


def _put(values: list[int], index: int, value: int) -> None:
    # A C# array store, with the same bounds test.
    if 0 <= index < len(values):
        values[index] = value
        return
    raise IndexError("Index was outside the bounds of the array.")


class LZWEncoder:
    __EOF: int = -1
    __BITS: int = 12
    __HSIZE: int = 5003  # 80% occupancy

    def __init__(self, width: int, height: int, pixels: list[int], color_depth: int) -> None:
        self.__img_w: int = width
        self.__img_h: int = height
        self.__pix_ary: list[int] = pixels
        self.__init_code_size: int = max(2, color_depth)
        self.__remaining: int = 0
        self.__cur_pixel: int = 0
        self.__n_bits: int = 0  # number of bits/code
        self.__maxbits: int = LZWEncoder.__BITS  # user settable max # bits/code
        self.__maxcode: int = 0  # maximum code, given n_bits
        self.__maxmaxcode: int = 1 << LZWEncoder.__BITS  # should NEVER generate this code
        self.__htab: list[int] = [0] * LZWEncoder.__HSIZE
        self.__codetab: list[int] = [0] * LZWEncoder.__HSIZE
        self.__hsize: int = LZWEncoder.__HSIZE  # for dynamic table sizing
        self.__free_ent: int = 0  # first unused entry
        self.__clear_flg: bool = False
        self.__g_init_bits: int = 0
        self.__clear_code: int = 0
        self.__eof_code: int = 0
        self.__cur_accum: int = 0
        self.__cur_bits: int = 0
        self.__masks: list[int] = [
            0x0000, 0x0001, 0x0003, 0x0007, 0x000F, 0x001F, 0x003F, 0x007F, 0x00FF,
            0x01FF, 0x03FF, 0x07FF, 0x0FFF, 0x1FFF, 0x3FFF, 0x7FFF, 0xFFFF,
        ]
        self.__a_count: int = 0
        self.__accum: list[int] = [0] * 256

    def char_out(self, c: int, outs: BinaryWriter) -> None:
        _put(self.__accum, self.__a_count, c)
        self.__a_count += 1
        if self.__a_count >= 254:
            self.flush_char(outs)

    def cl_block(self, outs: BinaryWriter) -> None:
        self.cl_hash(self.__hsize)
        self.__free_ent = self.__clear_code + 2
        self.__clear_flg = True
        self.output(self.__clear_code, outs)

    def cl_hash(self, hsize: int) -> None:
        for i in range(hsize):
            _put(self.__htab, i, -1)

    def compress(self, init_bits: int, outs: BinaryWriter) -> None:
        # Set up the globals: g_init_bits - initial number of bits
        self.__g_init_bits = init_bits

        # Set up the necessary values
        self.__clear_flg = False
        self.__n_bits = self.__g_init_bits
        self.__maxcode = self.MAXCODE(self.__n_bits)

        self.__clear_code = 1 << (init_bits - 1)
        self.__eof_code = self.__clear_code + 1
        self.__free_ent = self.__clear_code + 2

        self.__a_count = 0  # clear packet

        ent = self.next_pixel()

        hshift = 0
        fcode = self.__hsize
        while fcode < 65536:
            hshift += 1
            fcode *= 2
        hshift = 8 - hshift  # set hash code range bound

        hsize_reg = self.__hsize
        self.cl_hash(hsize_reg)  # clear hash table

        self.output(self.__clear_code, outs)

        while True:
            c = self.next_pixel()
            if c == LZWEncoder.__EOF:
                break
            fcode = (c << self.__maxbits) + ent
            i = (c << hshift) ^ ent  # xor hashing

            if _get(self.__htab, i) == fcode:
                ent = _get(self.__codetab, i)
                continue
            elif _get(self.__htab, i) >= 0:  # non-empty slot
                disp = hsize_reg - i  # secondary hash (after G. Knott)
                if i == 0:
                    disp = 1

                continue_outer_loop = False
                while True:
                    i -= disp
                    if i < 0:
                        i += hsize_reg

                    if _get(self.__htab, i) == fcode:
                        ent = _get(self.__codetab, i)
                        continue_outer_loop = True
                        break
                    if _get(self.__htab, i) < 0:
                        break

                if continue_outer_loop:
                    continue

            self.output(ent, outs)
            ent = c
            if self.__free_ent < self.__maxmaxcode:
                _put(self.__codetab, i, self.__free_ent)  # code -> hashtable
                self.__free_ent += 1
                _put(self.__htab, i, fcode)
            else:
                self.cl_block(outs)

        self.output(ent, outs)
        self.output(self.__eof_code, outs)

    def encode(self, os: BinaryWriter) -> None:
        os.write_byte(self.__init_code_size & 0xFF)  # write "initial code size" byte

        self.__remaining = self.__img_w * self.__img_h  # reset navigation variables
        self.__cur_pixel = 0

        self.compress(self.__init_code_size + 1, os)  # compress and write the pixel data

        os.write_byte(0)  # write block terminator
        os.flush()

    def flush_char(self, outs: BinaryWriter) -> None:
        if self.__a_count > 0:
            outs.write_byte(self.__a_count & 0xFF)
            outs.write_bytes(self.__accum, 0, self.__a_count)
            self.__a_count = 0

    def MAXCODE(self, n_bits: int) -> int:
        return (1 << n_bits) - 1

    def next_pixel(self) -> int:
        if self.__remaining == 0:
            return LZWEncoder.__EOF

        self.__remaining -= 1

        pix = _get(self.__pix_ary, self.__cur_pixel)
        self.__cur_pixel += 1

        return pix & 0xFF

    def output(self, code: int, outs: BinaryWriter) -> None:
        self.__cur_accum &= _get(self.__masks, self.__cur_bits)

        if self.__cur_bits > 0:
            self.__cur_accum |= code << self.__cur_bits
        else:
            self.__cur_accum = code

        self.__cur_bits += self.__n_bits

        while self.__cur_bits >= 8:
            self.char_out(self.__cur_accum & 0xFF, outs)
            self.__cur_accum >>= 8
            self.__cur_bits -= 8

        # If the next entry is going to be too big for the code size,
        # then increase it, if possible.
        if self.__free_ent > self.__maxcode or self.__clear_flg:
            if self.__clear_flg:
                self.__n_bits = self.__g_init_bits
                self.__maxcode = self.MAXCODE(self.__n_bits)
                self.__clear_flg = False
            else:
                self.__n_bits += 1
                if self.__n_bits == self.__maxbits:
                    self.__maxcode = self.__maxmaxcode
                else:
                    self.__maxcode = self.MAXCODE(self.__n_bits)

        if code == self.__eof_code:
            # At EOF, write the rest of the buffer.
            while self.__cur_bits > 0:
                self.char_out(self.__cur_accum & 0xFF, outs)
                self.__cur_accum >>= 8
                self.__cur_bits -= 8

            self.flush_char(outs)