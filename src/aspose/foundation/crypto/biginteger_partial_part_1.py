from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import FormatException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')

if TYPE_CHECKING:
    from aspose.foundation.crypto.biginteger import BigInteger


class BigInteger_partial_part_1:

    @staticmethod
    def add(bi1: BigInteger, bi2: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.op_addition(bi1, bi2)

    def clear(self) -> None:
        for i in range(self._BigInteger__length):
            self._BigInteger__data[i] = 0

    def clear_bit(self, bitNum: int) -> None:
        self.set_bit(bitNum, False)

    def compare(self, bi: BigInteger) -> BigInteger.Sign:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.Kernel.compare(self, bi)

    @overload
    @staticmethod
    def divid(bi: BigInteger, i: int, /) -> BigInteger: ...
    @overload
    @staticmethod
    def divid(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @staticmethod
    def divid(bi: BigInteger, i: int | BigInteger, /) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.op_division(bi, i)

    def equals(self, obj: object) -> bool:
        from aspose.foundation.crypto.biginteger import BigInteger
        if obj is None:
            return False
        if isinstance(obj, int):
            return obj >= 0 and BigInteger.op_equality(self, obj)
        return BigInteger.Kernel.compare(self, obj) == 0

    def GCD(self, bi: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.Kernel.gcd(self, bi)

    def get_bytes(self) -> list[int]:
        from aspose.foundation.crypto.biginteger import BigInteger
        if BigInteger.op_equality(self, 0):
            return [0]

        num_bits = self.bit_count()
        num_bytes = num_bits >> 3
        if (num_bits & 0x7) != 0:
            num_bytes += 1

        result = [0] * num_bytes

        num_bytes_in_word = num_bytes & 0x3
        if num_bytes_in_word == 0:
            num_bytes_in_word = 4

        pos = 0
        for i in range(self._BigInteger__length - 1, -1, -1):
            val = self._BigInteger__data[i]
            for j in range(num_bytes_in_word - 1, -1, -1):
                result[pos + j] = val & 0xFF
                val >>= 8
            pos += num_bytes_in_word
            num_bytes_in_word = 4
        return result

    def get_hash_code(self) -> int:
        val = 0
        for i in range(self._BigInteger__length):
            val ^= self._BigInteger__data[i]
        return ((val + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    def lowest_set_bit(self) -> int:
        from aspose.foundation.crypto.biginteger import BigInteger
        if BigInteger.op_equality(self, 0):
            return -1
        i = 0
        while not self.test_bit(i):
            i += 1
        return i

    def mod_inverse(self, modulus: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.Kernel.mod_inverse(self, modulus)

    def mod_pow(self, exp: BigInteger, n: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        mr = BigInteger.ModulusRing(n)
        return mr.pow(self, exp)

    @overload
    @staticmethod
    def modulus(bi: BigInteger, i: int, /) -> int: ...
    @overload
    @staticmethod
    def modulus(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @staticmethod
    def modulus(bi: BigInteger, i: int | BigInteger, /) -> int | BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.op_modulus(bi, i)

    @overload
    @staticmethod
    def multiply(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @overload
    @staticmethod
    def multiply(bi: BigInteger, i: int, /) -> BigInteger: ...
    @staticmethod
    def multiply(bi1: BigInteger, bi2: BigInteger | int, /) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.op_multiply(bi1, bi2)

    @staticmethod
    def parse(number: str) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        if number is None:
            raise ArgumentNullException("number")

        n = len(number)
        if n == 0:
            from dotnet.exceptions import IndexOutOfRangeException
            raise IndexOutOfRangeException()

        i = 0
        digits_seen = False
        val = BigInteger(0)
        if number[i] == '+':
            i += 1
        elif number[i] == '-':
            raise ArgumentException(BigInteger._BigInteger__would_return_neg_val)

        while i < n:
            c = number[i]
            if c == '\0':
                i = n
                continue
            if '0' <= c <= '9':
                val = BigInteger.op_addition(
                    BigInteger.op_multiply(val, 10),
                    BigInteger(ord(c) - ord('0')),
                )
                digits_seen = True
            else:
                if c.isspace():
                    i += 1
                    while i < n:
                        if not number[i].isspace():
                            raise FormatException()
                        i += 1
                    break
                else:
                    raise FormatException()
            i += 1

        if not digits_seen:
            raise FormatException()
        return val

    @overload
    def set_bit(self, bitNum: int, /) -> None: ...
    @overload
    def set_bit(self, bitNum: int, value: bool, /) -> None: ...
    def set_bit(self, bitNum: int, value: bool = ..., /) -> None:
        if value is ...:
            value = True
        byte_pos = bitNum >> 5
        if 0 <= byte_pos < self._BigInteger__length:
            mask = (1 << (bitNum & 0x1F)) & 0xFFFFFFFF
            if value:
                self._BigInteger__data[byte_pos] |= mask
            else:
                self._BigInteger__data[byte_pos] &= ~mask

    @staticmethod
    def subtract(bi1: BigInteger, bi2: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.op_subtraction(bi1, bi2)

    def to_byte_array(self) -> list[int]:
        return self.get_bytes()

    @overload
    def to_string(self, radix: int, /) -> str: ...
    @overload
    def to_string(self, radix: int, characterSet: str, /) -> str: ...
    @overload
    def to_string(self) -> str: ...
    def to_string(self, radix: int = ..., characterSet: str = ..., /) -> str:
        from aspose.foundation.crypto.biginteger import BigInteger
        if radix is ...:
            radix = 10
        if characterSet is ...:
            characterSet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if len(characterSet) < radix:
            raise ArgumentException("charSet length less than radix", "characterSet")
        if radix == 1:
            raise ArgumentException("There is no such thing as radix one notation", "radix")

        if BigInteger.op_equality(self, 0):
            return "0"
        if BigInteger.op_equality(self, 1):
            return "1"

        result = ""
        a = BigInteger(self)
        while BigInteger.op_inequality(a, 0):
            rem = BigInteger.Kernel.single_byte_divide_in_place(a, radix)
            result = characterSet[rem] + result
        return result

    @staticmethod
    def op_addition(bi1: BigInteger, bi2: BigInteger) -> BigInteger:
        from aspose.foundation.crypto.biginteger import BigInteger
        if BigInteger.op_equality(bi1, 0):
            return BigInteger(bi2)
        elif BigInteger.op_equality(bi2, 0):
            return BigInteger(bi1)
        else:
            return BigInteger.Kernel.add_same_sign(bi1, bi2)

    @staticmethod
    def op_greater_than(bi1: BigInteger, bi2: BigInteger) -> bool:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.Kernel.compare(bi1, bi2) > 0

    @staticmethod
    def op_less_than(bi1: BigInteger, bi2: BigInteger) -> bool:
        from aspose.foundation.crypto.biginteger import BigInteger
        return BigInteger.Kernel.compare(bi1, bi2) < 0