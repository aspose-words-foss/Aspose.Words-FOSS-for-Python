from __future__ import annotations

from enum import IntEnum
from typing import overload

from aspose.foundation.crypto.biginteger_partial_part_1 import BigInteger_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArithmeticException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
else:
    ArithmeticException = _lazy_import(globals(), 'ArithmeticException', 'dotnet.exceptions', 'ArithmeticException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

_U32 = 0xFFFFFFFF


def _scale_reduce(mod, result, b, odd):
    u = result._BigInteger__data
    i = 0
    mc = 0
    while True:
        mc += u[i] * b
        u[i] = mc & _U32
        mc >>= 32
        i += 1
        if not i < result._BigInteger__length:
            break
    if result._BigInteger__length < mod._BigInteger__length:
        if mc != 0:
            u[i] = mc & _U32
            result._BigInteger__length += 1
            while BigInteger.op_greater_than_or_equal(result, mod):
                BigInteger.Kernel.minus_eq(result, mod)
    elif mc != 0:
        cc = mc & _U32
        md = mod._BigInteger__data
        top = md[mod._BigInteger__length - 1]
        if odd and top == _U32:
            divisor = top
        else:
            divisor = top + 1
        div_estimate = (((cc << 32) | u[i - 1]) // divisor) & _U32
        i = 0
        mc = 0
        while True:
            mc += md[i] * div_estimate
            t = u[i]
            u[i] = (u[i] - (mc & _U32)) & _U32
            mc >>= 32
            if u[i] > t:
                mc += 1
            i += 1
            if not i < result._BigInteger__length:
                break
        cc = (cc - (mc & _U32)) & _U32
        if cc != 0:
            sc = 0
            j = 0
            while True:
                a = (md[j] + sc) & _U32
                c1 = a < sc
                u[j] = (u[j] - a) & _U32
                c2 = u[j] > (_U32 ^ a)
                sc = 1 if (c1 or c2) else 0
                j += 1
                if not j < result._BigInteger__length:
                    break
        while BigInteger.op_greater_than_or_equal(result, mod):
            BigInteger.Kernel.minus_eq(result, mod)
    else:
        while BigInteger.op_greater_than_or_equal(result, mod):
            BigInteger.Kernel.minus_eq(result, mod)


class BigInteger(BigInteger_partial_part_1):
    __DEFAULT_LEN: int = 20
    smallPrimes: list[int] = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
    101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193,
    197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307,
    311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421,
    431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547,
    557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659,
    661, 673, 677, 683, 691, 701, 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797,
    809, 811, 821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929,
    937, 941, 947, 953, 967, 971, 977, 983, 991, 997, 1009, 1013, 1019, 1021, 1031, 1033, 1039,
    1049, 1051, 1061, 1063, 1069, 1087, 1091, 1093, 1097, 1103, 1109, 1117, 1123, 1129, 1151, 1153,
    1163, 1171, 1181, 1187, 1193, 1201, 1213, 1217, 1223, 1229, 1231, 1237, 1249, 1259, 1277, 1279,
    1283, 1289, 1291, 1297, 1301, 1303, 1307, 1319, 1321, 1327, 1361, 1367, 1373, 1381, 1399, 1409,
    1423, 1427, 1429, 1433, 1439, 1447, 1451, 1453, 1459, 1471, 1481, 1483, 1487, 1489, 1493, 1499,
    1511, 1523, 1531, 1543, 1549, 1553, 1559, 1567, 1571, 1579, 1583, 1597, 1601, 1607, 1609, 1613,
    1619, 1621, 1627, 1637, 1657, 1663, 1667, 1669, 1693, 1697, 1699, 1709, 1721, 1723, 1733, 1741,
    1747, 1753, 1759, 1777, 1783, 1787, 1789, 1801, 1811, 1823, 1831, 1847, 1861, 1867, 1871, 1873,
    1877, 1879, 1889, 1901, 1907, 1913, 1931, 1933, 1949, 1951, 1973, 1979, 1987, 1993, 1997, 1999,
    2003, 2011, 2017, 2027, 2029, 2039, 2053, 2063, 2069, 2081, 2083, 2087, 2089, 2099, 2111, 2113,
    2129, 2131, 2137, 2141, 2143, 2153, 2161, 2179, 2203, 2207, 2213, 2221, 2237, 2239, 2243, 2251,
    2267, 2269, 2273, 2281, 2287, 2293, 2297, 2309, 2311, 2333, 2339, 2341, 2347, 2351, 2357, 2371,
    2377, 2381, 2383, 2389, 2393, 2399, 2411, 2417, 2423, 2437, 2441, 2447, 2459, 2467, 2473, 2477,
    2503, 2521, 2531, 2539, 2543, 2549, 2551, 2557, 2579, 2591, 2593, 2609, 2617, 2621, 2633, 2647,
    2657, 2659, 2663, 2671, 2677, 2683, 2687, 2689, 2693, 2699, 2707, 2711, 2713, 2719, 2729, 2731,
    2741, 2749, 2753, 2767, 2777, 2789, 2791, 2797, 2801, 2803, 2819, 2833, 2837, 2843, 2851, 2857,
    2861, 2879, 2887, 2897, 2903, 2909, 2917, 2927, 2939, 2953, 2957, 2963, 2969, 2971, 2999, 3001,
    3011, 3019, 3023, 3037, 3041, 3049, 3061, 3067, 3079, 3083, 3089, 3109, 3119, 3121, 3137, 3163,
    3167, 3169, 3181, 3187, 3191, 3203, 3209, 3217, 3221, 3229, 3251, 3253, 3257, 3259, 3271, 3299,
    3301, 3307, 3313, 3319, 3323, 3329, 3331, 3343, 3347, 3359, 3361, 3371, 3373, 3389, 3391, 3407,
    3413, 3433, 3449, 3457, 3461, 3463, 3467, 3469, 3491, 3499, 3511, 3517, 3527, 3529, 3533, 3539,
    3541, 3547, 3557, 3559, 3571, 3581, 3583, 3593, 3607, 3613, 3617, 3623, 3631, 3637, 3643, 3659,
    3671, 3673, 3677, 3691, 3697, 3701, 3709, 3719, 3727, 3733, 3739, 3761, 3767, 3769, 3779, 3793,
    3797, 3803, 3821, 3823, 3833, 3847, 3851, 3853, 3863, 3877, 3881, 3889, 3907, 3911, 3917, 3919,
    3923, 3929, 3931, 3943, 3947, 3967, 3989, 4001, 4003, 4007, 4013, 4019, 4021, 4027, 4049, 4051,
    4057, 4073, 4079, 4091, 4093, 4099, 4111, 4127, 4129, 4133, 4139, 4153, 4157, 4159, 4177, 4201,
    4211, 4217, 4219, 4229, 4231, 4241, 4243, 4253, 4259, 4261, 4271, 4273, 4283, 4289, 4297, 4327,
    4337, 4339, 4349, 4357, 4363, 4373, 4391, 4397, 4409, 4421, 4423, 4441, 4447, 4451, 4457, 4463,
    4481, 4483, 4493, 4507, 4513, 4517, 4519, 4523, 4547, 4549, 4561, 4567, 4583, 4591, 4597, 4603,
    4621, 4637, 4639, 4643, 4649, 4651, 4657, 4663, 4673, 4679, 4691, 4703, 4721, 4723, 4729, 4733,
    4751, 4759, 4783, 4787, 4789, 4793, 4799, 4801, 4813, 4817, 4831, 4861, 4871, 4877, 4889, 4903,
    4909, 4919, 4931, 4933, 4937, 4943, 4951, 4957, 4967, 4969, 4973, 4987, 4993, 4999, 5003, 5009,
    5011, 5021, 5023, 5039, 5051, 5059, 5077, 5081, 5087, 5099, 5101, 5107, 5113, 5119, 5147, 5153,
    5167, 5171, 5179, 5189, 5197, 5209, 5227, 5231, 5233, 5237, 5261, 5273, 5279, 5281, 5297, 5303,
    5309, 5323, 5333, 5347, 5351, 5381, 5387, 5393, 5399, 5407, 5413, 5417, 5419, 5431, 5437, 5441,
    5443, 5449, 5471, 5477, 5479, 5483, 5501, 5503, 5507, 5519, 5521, 5527, 5531, 5557, 5563, 5569,
    5573, 5581, 5591, 5623, 5639, 5641, 5647, 5651, 5653, 5657, 5659, 5669, 5683, 5689, 5693, 5701,
    5711, 5717, 5737, 5741, 5743, 5749, 5779, 5783, 5791, 5801, 5807, 5813, 5821, 5827, 5839, 5843,
    5849, 5851, 5857, 5861, 5867, 5869, 5879, 5881, 5897, 5903, 5923, 5927, 5939, 5953, 5981, 5987,
]
    __would_return_neg_val: str = "Operation would return a negative value"

    class Sign(IntEnum):
        Negative = -1
        Zero = 0
        Positive = 1

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, sign: BigInteger.Sign, len: int, /) -> None: ...
    @overload
    def __init__(self, bi: BigInteger, /) -> None: ...
    @overload
    def __init__(self, bi: BigInteger, len: int, /) -> None: ...
    @overload
    def __init__(self, inData: list[int], /) -> None: ...
    @overload
    def __init__(self, ui: int, /) -> None: ...
    def __init__(self, sign: BigInteger.Sign | BigInteger | list[int] | int = ..., len: int = ..., /) -> None:
        self.__length = 1
        self.__data = [0]
        if sign is ...:
            self.__data = [0] * BigInteger.__DEFAULT_LEN
            self.__length = BigInteger.__DEFAULT_LEN
        elif isinstance(sign, BigInteger.Sign):
            self.__data = [0] * len
            self.__length = len
        elif isinstance(sign, BigInteger):
            if len is ...:
                self.__data = list(sign.__data)
                self.__length = sign.__length
            else:
                self.__data = [0] * len
                for i in range(sign.__length):
                    self.__data[i] = sign.__data[i]
                self.__length = sign.__length
        elif isinstance(sign, list):
            n = sign.__len__()
            left = n & 3
            self.__length = n >> 2
            if left != 0:
                self.__length += 1
            self.__data = [0] * self.__length
            i = n - 1
            j = 0
            while i >= 3:
                self.__data[j] = ((sign[i - 3] << 24) | (sign[i - 2] << 16) | (sign[i - 1] << 8) | sign[i]) & _U32
                i -= 4
                j += 1
            top = self.__length - 1
            if left == 1:
                self.__data[top] = sign[0] & _U32
            elif left == 2:
                self.__data[top] = ((sign[0] << 8) | sign[1]) & _U32
            elif left == 3:
                self.__data[top] = ((sign[0] << 16) | (sign[1] << 8) | sign[2]) & _U32
            self.normalize()
        elif isinstance(sign, int):
            self.__length = 1
            self.__data = [sign & _U32]

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def bit_count(self) -> int:
        self.normalize()
        value = self.__data[self.__length - 1]
        mask = 0x80000000
        bits = 32
        while bits > 0 and (value & mask) == 0:
            bits -= 1
            mask >>= 1
        bits += (self.__length - 1) << 5
        return bits

    def normalize(self) -> None:
        while self.__length > 0 and self.__data[self.__length - 1] == 0:
            self.__length -= 1
        if self.__length == 0:
            self.__length += 1

    def test_bit(self, bitNum: int) -> bool:
        if bitNum < 0:
            raise ArgumentOutOfRangeException("bitNum out of range")
        bytePos = bitNum >> 5
        bitPos = bitNum & 0x1F
        mask = (1 << bitPos) & _U32
        return (self.__data[bytePos] | mask) == self.__data[bytePos]

    @overload
    @staticmethod
    def op_division(bi: BigInteger, i: int, /) -> BigInteger: ...
    @overload
    @staticmethod
    def op_division(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @staticmethod
    def op_division(bi: BigInteger, i: int | BigInteger, /) -> BigInteger:
        if isinstance(i, BigInteger):
            return BigInteger.Kernel.multi_byte_divide(bi, i)[0]
        if i > 0:
            return BigInteger.Kernel.dword_div(bi, i)
        raise ArithmeticException(BigInteger.__would_return_neg_val)

    @overload
    @staticmethod
    def op_equality(bi1: BigInteger, ui: int, /) -> bool: ...
    @overload
    @staticmethod
    def op_equality(bi1: BigInteger, bi2: BigInteger, /) -> bool: ...
    @staticmethod
    def op_equality(bi1: BigInteger, ui: int | BigInteger, /) -> bool:
        if isinstance(ui, BigInteger):
            bi2 = ui
            if bi1 is bi2:
                return True
            if bi1 is None or bi2 is None:
                return False
            return BigInteger.Kernel.compare(bi1, bi2) == BigInteger.Sign.Zero
        if bi1.__length != 1:
            bi1.normalize()
        return bi1.__length == 1 and bi1.__data[0] == ui

    @staticmethod
    def op_greater_than_or_equal(bi1: BigInteger, bi2: BigInteger) -> bool:
        return BigInteger.Kernel.compare(bi1, bi2) >= 0

    @staticmethod
    def op_implicit(value: int) -> BigInteger:
        if value < 0:
            raise ArgumentOutOfRangeException("value")
        if value <= _U32:
            return BigInteger(value)
        r = BigInteger(BigInteger.Sign.Positive, 2)
        r.__data[0] = value & _U32
        r.__data[1] = (value >> 32) & _U32
        r.__length = 2
        r.normalize()
        return r

    @overload
    @staticmethod
    def op_inequality(bi1: BigInteger, ui: int, /) -> bool: ...
    @overload
    @staticmethod
    def op_inequality(bi1: BigInteger, bi2: BigInteger, /) -> bool: ...
    @staticmethod
    def op_inequality(bi1: BigInteger, ui: int | BigInteger, /) -> bool:
        if isinstance(ui, BigInteger):
            bi2 = ui
            if bi1 is bi2:
                return False
            if bi1 is None or bi2 is None:
                return True
            return BigInteger.Kernel.compare(bi1, bi2) != BigInteger.Sign.Zero
        if bi1.__length != 1:
            bi1.normalize()
        return not (bi1.__length == 1 and bi1.__data[0] == ui)

    @staticmethod
    def op_left_shift(bi1: BigInteger, shiftVal: int) -> BigInteger:
        return BigInteger.Kernel.left_shift(bi1, shiftVal)

    @staticmethod
    def op_less_than_or_equal(bi1: BigInteger, bi2: BigInteger) -> bool:
        return BigInteger.Kernel.compare(bi1, bi2) <= 0

    @overload
    @staticmethod
    def op_modulus(bi: BigInteger, i: int, /) -> int: ...
    @overload
    @staticmethod
    def op_modulus(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @staticmethod
    def op_modulus(bi: BigInteger, i: int | BigInteger, /) -> int | BigInteger:
        if isinstance(i, BigInteger):
            return BigInteger.Kernel.multi_byte_divide(bi, i)[1]
        if i > 0:
            return BigInteger.Kernel.dword_mod(bi, i)
        return -BigInteger.Kernel.dword_mod(bi, -i)

    @overload
    @staticmethod
    def op_multiply(bi1: BigInteger, bi2: BigInteger, /) -> BigInteger: ...
    @overload
    @staticmethod
    def op_multiply(bi: BigInteger, i: int, /) -> BigInteger: ...
    @staticmethod
    def op_multiply(bi1: BigInteger, bi2: BigInteger | int, /) -> BigInteger:
        if not isinstance(bi2, BigInteger):
            i = bi2
            if i < 0:
                raise ArithmeticException(BigInteger.__would_return_neg_val)
            if i == 0:
                return BigInteger.op_implicit(0)
            if i == 1:
                return BigInteger(bi1)
            return BigInteger.Kernel.multiply_by_dword(bi1, i)
        if BigInteger.op_equality(bi1, 0) or BigInteger.op_equality(bi2, 0):
            return BigInteger.op_implicit(0)
        if bi1.__length > len(bi1.__data):
            raise ArgumentOutOfRangeException("bi1 out of range")
        if bi2.__length > len(bi2.__data):
            raise ArgumentOutOfRangeException("bi2 out of range")
        ret = BigInteger(BigInteger.Sign.Positive, bi1.__length + bi2.__length)
        BigInteger.Kernel.multiply(bi1.__data, 0, bi1.__length, bi2.__data, 0, bi2.__length, ret.__data, 0)
        ret.normalize()
        return ret

    @staticmethod
    def op_right_shift(bi1: BigInteger, shiftVal: int) -> BigInteger:
        return BigInteger.Kernel.right_shift(bi1, shiftVal)

    @staticmethod
    def op_subtraction(bi1: BigInteger, bi2: BigInteger) -> BigInteger:
        if BigInteger.op_equality(bi2, 0):
            return BigInteger(bi1)
        if BigInteger.op_equality(bi1, 0):
            raise ArithmeticException(BigInteger.__would_return_neg_val)
        cmp = BigInteger.Kernel.compare(bi1, bi2)
        if cmp == BigInteger.Sign.Zero:
            return BigInteger.op_implicit(0)
        if cmp == BigInteger.Sign.Positive:
            return BigInteger.Kernel.subtract(bi1, bi2)
        if cmp == BigInteger.Sign.Negative:
            raise ArithmeticException(BigInteger.__would_return_neg_val)
        raise InvalidOperationException()

    class Kernel:
        @staticmethod
        def add_same_sign(bi1, bi2) -> BigInteger:
            if bi1._BigInteger__length < bi2._BigInteger__length:
                x = bi2._BigInteger__data
                xMax = bi2._BigInteger__length
                y = bi1._BigInteger__data
                yMax = bi1._BigInteger__length
            else:
                x = bi1._BigInteger__data
                xMax = bi1._BigInteger__length
                y = bi2._BigInteger__data
                yMax = bi2._BigInteger__length
            i = 0
            result = BigInteger(BigInteger.Sign.Positive, xMax + 1)
            r = result._BigInteger__data
            total = 0
            while True:
                total = x[i] + y[i] + total
                r[i] = total & _U32
                total >>= 32
                i += 1
                if not i < yMax:
                    break
            carry = total != 0
            if carry:
                if i < xMax:
                    while True:
                        r[i] = (x[i] + 1) & _U32
                        carry = r[i] == 0
                        i += 1
                        if not (i < xMax and carry):
                            break
                if carry:
                    r[i] = 1
                    i += 1
                    result._BigInteger__length = i
                    return result
            if i < xMax:
                while True:
                    r[i] = x[i]
                    i += 1
                    if not i < xMax:
                        break
            result.normalize()
            return result

        @staticmethod
        def compare(bi1, bi2) -> BigInteger.Sign:
            l1 = bi1._BigInteger__length
            l2 = bi2._BigInteger__length
            d1 = bi1._BigInteger__data
            d2 = bi2._BigInteger__data
            while l1 > 0 and d1[l1 - 1] == 0:
                l1 -= 1
            while l2 > 0 and d2[l2 - 1] == 0:
                l2 -= 1
            if l1 == 0 and l2 == 0:
                return BigInteger.Sign.Zero
            if l1 < l2:
                return BigInteger.Sign.Negative
            if l1 > l2:
                return BigInteger.Sign.Positive
            pos = l1 - 1
            while pos != 0 and d1[pos] == d2[pos]:
                pos -= 1
            if d1[pos] < d2[pos]:
                return BigInteger.Sign.Negative
            if d1[pos] > d2[pos]:
                return BigInteger.Sign.Positive
            return BigInteger.Sign.Zero

        @staticmethod
        def dword_div(n, d) -> BigInteger:
            ret = BigInteger(BigInteger.Sign.Positive, n._BigInteger__length)
            rd = ret._BigInteger__data
            nd = n._BigInteger__data
            r = 0
            i = n._BigInteger__length
            while i > 0:
                i -= 1
                r = (r << 32) | nd[i]
                rd[i] = (r // d) & _U32
                r %= d
            ret.normalize()
            return ret

        @staticmethod
        def dword_div_mod(n, d) -> list[BigInteger]:
            ret = BigInteger(BigInteger.Sign.Positive, n._BigInteger__length)
            rd = ret._BigInteger__data
            nd = n._BigInteger__data
            r = 0
            i = n._BigInteger__length
            while i > 0:
                i -= 1
                r = (r << 32) | nd[i]
                rd[i] = (r // d) & _U32
                r %= d
            ret.normalize()
            rem = BigInteger(r & _U32)
            return [ret, rem]

        @staticmethod
        def dword_mod(n, d) -> int:
            nd = n._BigInteger__data
            r = 0
            i = n._BigInteger__length
            while i > 0:
                i -= 1
                r = (r << 32) | nd[i]
                r %= d
            return r & _U32

        @staticmethod
        def left_shift(bi, n) -> BigInteger:
            if n == 0:
                return BigInteger(bi, bi._BigInteger__length + 1)
            w = n >> 5
            n &= 31
            ret = BigInteger(BigInteger.Sign.Positive, bi._BigInteger__length + 1 + w)
            rd = ret._BigInteger__data
            bd = bi._BigInteger__data
            i = 0
            l = bi._BigInteger__length
            if n != 0:
                carry = 0
                while i < l:
                    x = bd[i]
                    rd[i + w] = ((x << n) & _U32) | carry
                    carry = x >> (32 - n)
                    i += 1
                rd[i + w] = carry
            else:
                while i < l:
                    rd[i + w] = bd[i]
                    i += 1
            ret.normalize()
            return ret

        @staticmethod
        def minus_eq(big, small) -> None:
            b = big._BigInteger__data
            s = small._BigInteger__data
            small_len = small._BigInteger__length
            big_len = big._BigInteger__length
            i = 0
            c = 0
            while True:
                x = (s[i] + c) & _U32
                t1 = x < c
                b[i] = (b[i] - x) & _U32
                t2 = b[i] > (_U32 ^ x)
                c = 1 if (t1 or t2) else 0
                i += 1
                if not i < small_len:
                    break
            if i != big_len and c == 1:
                while True:
                    b[i] = (b[i] - 1) & _U32
                    zero = b[i] == 0
                    i += 1
                    if not (zero and i < big_len):
                        break
            while big._BigInteger__length > 0 and big._BigInteger__data[big._BigInteger__length - 1] == 0:
                big._BigInteger__length -= 1
            if big._BigInteger__length == 0:
                big._BigInteger__length += 1

        @staticmethod
        def multiply(x, xOffset, xLen, y, yOffset, yLen, d, dOffset) -> None:
            xP = xOffset
            xE = xP + xLen
            yB = yOffset
            yE = yB + yLen
            dB = dOffset
            while xP < xE:
                if x[xP] != 0:
                    mcarry = 0
                    dP = dB
                    yP = yB
                    while yP < yE:
                        mcarry += (x[xP] * y[yP]) + d[dP]
                        d[dP] = mcarry & _U32
                        mcarry >>= 32
                        yP += 1
                        dP += 1
                    if mcarry != 0:
                        d[dP] = mcarry & _U32
                xP += 1
                dB += 1

        @staticmethod
        def multiply_by_dword(n, f) -> BigInteger:
            ret = BigInteger(BigInteger.Sign.Positive, n._BigInteger__length + 1)
            rd = ret._BigInteger__data
            nd = n._BigInteger__data
            i = 0
            c = 0
            while True:
                c += nd[i] * f
                rd[i] = c & _U32
                c >>= 32
                i += 1
                if not i < n._BigInteger__length:
                    break
            rd[i] = c & _U32
            ret.normalize()
            return ret

        @staticmethod
        def multiply_mod_2_p_32_pmod(x, xOffset, xLen, y, yOffest, yLen, d, dOffset, mod) -> None:
            xP = xOffset
            xE = xP + xLen
            yB = yOffest
            yE = yB + yLen
            dB = dOffset
            dE = dB + mod
            while xP < xE:
                if x[xP] != 0:
                    mcarry = 0
                    dP = dB
                    yP = yB
                    while yP < yE and dP < dE:
                        mcarry += (x[xP] * y[yP]) + d[dP]
                        d[dP] = mcarry & _U32
                        mcarry >>= 32
                        yP += 1
                        dP += 1
                    if mcarry != 0 and dP < dE:
                        d[dP] = mcarry & _U32
                xP += 1
                dB += 1

        @staticmethod
        def plus_eq(bi1, bi2) -> None:
            flag = False
            if bi1._BigInteger__length < bi2._BigInteger__length:
                flag = True
                x = bi2._BigInteger__data
                xMax = bi2._BigInteger__length
                y = bi1._BigInteger__data
                yMax = bi1._BigInteger__length
            else:
                x = bi1._BigInteger__data
                xMax = bi1._BigInteger__length
                y = bi2._BigInteger__data
                yMax = bi2._BigInteger__length
            r = bi1._BigInteger__data
            i = 0
            total = 0
            while True:
                total += x[i] + y[i]
                r[i] = total & _U32
                total >>= 32
                i += 1
                if not i < yMax:
                    break
            carry = total != 0
            if carry:
                if i < xMax:
                    while True:
                        r[i] = (x[i] + 1) & _U32
                        carry = r[i] == 0
                        i += 1
                        if not (i < xMax and carry):
                            break
                if carry:
                    r[i] = 1
                    i += 1
                    bi1._BigInteger__length = i
                    return
            if flag and i < xMax - 1:
                while True:
                    r[i] = x[i]
                    i += 1
                    if not i < xMax:
                        break
            bi1._BigInteger__length = xMax + 1
            bi1.normalize()

        @staticmethod
        def right_shift(bi, n) -> BigInteger:
            if n == 0:
                return BigInteger(bi)
            w = n >> 5
            s = n & 31
            ret = BigInteger(BigInteger.Sign.Positive, bi._BigInteger__length - w + 1)
            rd = ret._BigInteger__data
            bd = bi._BigInteger__data
            l = len(rd) - 1
            if s != 0:
                carry = 0
                while l > 0:
                    l -= 1
                    x = bd[l + w]
                    rd[l] = ((x >> s) | carry) & _U32
                    carry = (x << (32 - s)) & _U32
            else:
                while l > 0:
                    l -= 1
                    rd[l] = bd[l + w]
            ret.normalize()
            return ret

        @staticmethod
        def single_byte_divide_in_place(n, d) -> int:
            nd = n._BigInteger__data
            r = 0
            i = n._BigInteger__length
            while i > 0:
                i -= 1
                r = (r << 32) | nd[i]
                nd[i] = (r // d) & _U32
                r %= d
            n.normalize()
            return r & _U32

        @staticmethod
        def square_positive(bi, wkSpace) -> list[int]:
            t = wkSpace
            wk_new = bi._BigInteger__data
            d = bi._BigInteger__data
            dl = bi._BigInteger__length
            bi._BigInteger__data = t
            ttE = len(t)
            for tt in range(ttE):
                t[tt] = 0
            for i in range(dl):
                dP = i
                if d[dP] == 0:
                    continue
                mcarry = 0
                bi1val = d[dP]
                dP2 = dP + 1
                tP2 = 2 * i + 1
                j = i + 1
                while j < dl:
                    mcarry += (bi1val * d[dP2]) + t[tP2]
                    t[tP2] = mcarry & _U32
                    mcarry >>= 32
                    j += 1
                    tP2 += 1
                    dP2 += 1
                if mcarry != 0:
                    t[tP2] = mcarry & _U32
            tP = 0
            carry = 0
            while tP < ttE:
                x = t[tP]
                t[tP] = ((x << 1) & _U32) | carry
                carry = x >> 31
                tP += 1
            if carry != 0:
                t[tP] = carry
            dP = 0
            tP = 0
            while dP < dl:
                val = (d[dP] * d[dP]) + t[tP]
                t[tP] = val & _U32
                val >>= 32
                tP += 1
                v = val & _U32
                t[tP] = (t[tP] + v) & _U32
                if t[tP] < v:
                    tP3 = tP + 1
                    t[tP3] = (t[tP3] + 1) & _U32
                    while t[tP3] == 0:
                        tP3 += 1
                        t[tP3] = (t[tP3] + 1) & _U32
                dP += 1
                tP += 1
            bi._BigInteger__length <<= 1
            while t[bi._BigInteger__length - 1] == 0 and bi._BigInteger__length > 1:
                bi._BigInteger__length -= 1
            return wk_new

        @staticmethod
        def subtract(big, small) -> BigInteger:
            result = BigInteger(BigInteger.Sign.Positive, big._BigInteger__length)
            r = result._BigInteger__data
            b = big._BigInteger__data
            s = small._BigInteger__data
            small_len = small._BigInteger__length
            big_len = big._BigInteger__length
            i = 0
            c = 0
            while True:
                x = (s[i] + c) & _U32
                t1 = x < c
                r[i] = (b[i] - x) & _U32
                t2 = r[i] > (_U32 ^ x)
                c = 1 if (t1 or t2) else 0
                i += 1
                if not i < small_len:
                    break
            if i != big_len:
                if c == 1:
                    while True:
                        r[i] = (b[i] - 1) & _U32
                        zero = b[i] == 0
                        i += 1
                        if not (zero and i < big_len):
                            break
                if i != big_len:
                    while True:
                        r[i] = b[i]
                        i += 1
                        if not i < big_len:
                            break
            result.normalize()
            return result

        @staticmethod
        def gcd(a, b) -> BigInteger:
            x = a
            y = b
            g = y
            while x._BigInteger__length > 1:
                g = x
                x = BigInteger.op_modulus(y, x)
                y = g
            if BigInteger.op_equality(x, 0):
                return g
            yy = x._BigInteger__data[0]
            xx = BigInteger.op_modulus(y, yy)
            t = 0
            while ((xx | yy) & 1) == 0:
                xx >>= 1
                yy >>= 1
                t += 1
            while xx != 0:
                while (xx & 1) == 0:
                    xx >>= 1
                while (yy & 1) == 0:
                    yy >>= 1
                if xx >= yy:
                    xx = (xx - yy) >> 1
                else:
                    yy = (yy - xx) >> 1
            return BigInteger((yy << t) & _U32)

        @overload
        @staticmethod
        def mod_inverse(bi: BigInteger, modulus: int, /) -> int: ...
        @overload
        @staticmethod
        def mod_inverse(bi: BigInteger, modulus: BigInteger, /) -> BigInteger: ...
        @staticmethod
        def mod_inverse(bi: BigInteger, modulus: int | BigInteger, /) -> int | BigInteger:
            if not isinstance(modulus, BigInteger):
                a = modulus
                b = BigInteger.op_modulus(bi, modulus)
                p0 = 0
                p1 = 1
                while b != 0:
                    if b == 1:
                        return p1
                    p0 = (p0 + (a // b) * p1) & _U32
                    a %= b
                    if a == 0:
                        break
                    if a == 1:
                        return (modulus - p0) & _U32
                    p1 = (p1 + (b // a) * p0) & _U32
                    b %= a
                return 0
            if modulus._BigInteger__length == 1:
                return BigInteger(BigInteger.Kernel.mod_inverse(bi, modulus._BigInteger__data[0]))
            p = [BigInteger(0), BigInteger(1)]
            q = [None, None]
            r = [BigInteger(0), BigInteger(0)]
            step = 0
            a = modulus
            b = bi
            mr = BigInteger.ModulusRing(modulus)
            while not BigInteger.op_equality(b, 0):
                if step > 1:
                    pval = mr.difference(p[0], BigInteger.op_multiply(p[1], q[0]))
                    p[0] = p[1]
                    p[1] = pval
                divret = BigInteger.Kernel.multi_byte_divide(a, b)
                q[0] = q[1]
                q[1] = divret[0]
                r[0] = r[1]
                r[1] = divret[1]
                a = b
                b = divret[1]
                step += 1
            if not BigInteger.op_equality(r[0], 1):
                raise ArithmeticException("No inverse!")
            return mr.difference(p[0], BigInteger.op_multiply(p[1], q[0]))

        @staticmethod
        def multi_byte_divide(bi1, bi2) -> list[BigInteger]:
            if BigInteger.Kernel.compare(bi1, bi2) == BigInteger.Sign.Negative:
                return [BigInteger(0), BigInteger(bi1)]
            bi1.normalize()
            bi2.normalize()
            if bi2._BigInteger__length == 1:
                return BigInteger.Kernel.dword_div_mod(bi1, bi2._BigInteger__data[0])
            remainderLen = bi1._BigInteger__length + 1
            divisorLen = bi2._BigInteger__length + 1
            mask = 0x80000000
            val = bi2._BigInteger__data[bi2._BigInteger__length - 1]
            shift = 0
            resultPos = bi1._BigInteger__length - bi2._BigInteger__length
            while mask != 0 and (val & mask) == 0:
                shift += 1
                mask >>= 1
            quot = BigInteger(BigInteger.Sign.Positive, bi1._BigInteger__length - bi2._BigInteger__length + 1)
            rem = BigInteger.op_left_shift(bi1, shift)
            remainder = rem._BigInteger__data
            bi2 = BigInteger.op_left_shift(bi2, shift)
            bi2d = bi2._BigInteger__data
            j = remainderLen - bi2._BigInteger__length
            pos = remainderLen - 1
            firstDivisorByte = bi2d[bi2._BigInteger__length - 1]
            secondDivisorByte = bi2d[bi2._BigInteger__length - 2]
            while j > 0:
                dividend = (remainder[pos] << 32) + remainder[pos - 1]
                q_hat = dividend // firstDivisorByte
                r_hat = dividend % firstDivisorByte
                while True:
                    if q_hat == 0x100000000 or (q_hat * secondDivisorByte) > ((r_hat << 32) + remainder[pos - 2]):
                        q_hat -= 1
                        r_hat += firstDivisorByte
                        if r_hat < 0x100000000:
                            continue
                    break
                dPos = 0
                nPos = pos - divisorLen + 1
                mc = 0
                uint_q_hat = q_hat & _U32
                while True:
                    mc += bi2d[dPos] * uint_q_hat
                    t = remainder[nPos]
                    remainder[nPos] = (remainder[nPos] - (mc & _U32)) & _U32
                    mc >>= 32
                    if remainder[nPos] > t:
                        mc += 1
                    dPos += 1
                    nPos += 1
                    if not dPos < divisorLen:
                        break
                nPos = pos - divisorLen + 1
                dPos = 0
                if mc != 0:
                    uint_q_hat = (uint_q_hat - 1) & _U32
                    total = 0
                    while True:
                        total = remainder[nPos] + bi2d[dPos] + total
                        remainder[nPos] = total & _U32
                        total >>= 32
                        dPos += 1
                        nPos += 1
                        if not dPos < divisorLen:
                            break
                quot._BigInteger__data[resultPos] = uint_q_hat
                resultPos -= 1
                pos -= 1
                j -= 1
            quot.normalize()
            rem.normalize()
            ret = [quot, rem]
            if shift != 0:
                ret[1] = BigInteger.op_right_shift(ret[1], shift)
            return ret

    class ModulusRing:
        def __init__(self, modulus: BigInteger) -> None:
            self.__mod = modulus
            i = modulus._BigInteger__length << 1
            self.__constant = BigInteger(BigInteger.Sign.Positive, i + 1)
            self.__constant._BigInteger__data[i] = 1
            self.__constant = BigInteger.op_division(self.__constant, self.__mod)

        def barrett_reduction(self, x: BigInteger) -> None:
            n = self.__mod
            k = n._BigInteger__length
            kPlusOne = k + 1
            kMinusOne = k - 1
            if x._BigInteger__length < k:
                return
            if len(x._BigInteger__data) < x._BigInteger__length:
                raise ArgumentOutOfRangeException("x out of range")
            constant = self.__constant
            q3 = BigInteger(BigInteger.Sign.Positive, x._BigInteger__length - kMinusOne + constant._BigInteger__length)
            BigInteger.Kernel.multiply(
                x._BigInteger__data, kMinusOne, x._BigInteger__length - kMinusOne,
                constant._BigInteger__data, 0, constant._BigInteger__length,
                q3._BigInteger__data, 0)
            lengthToCopy = kPlusOne if x._BigInteger__length > kPlusOne else x._BigInteger__length
            x._BigInteger__length = lengthToCopy
            x.normalize()
            r2 = BigInteger(BigInteger.Sign.Positive, kPlusOne)
            BigInteger.Kernel.multiply_mod_2_p_32_pmod(
                q3._BigInteger__data, kPlusOne, q3._BigInteger__length - kPlusOne,
                n._BigInteger__data, 0, n._BigInteger__length,
                r2._BigInteger__data, 0, kPlusOne)
            r2.normalize()
            if BigInteger.op_less_than_or_equal(r2, x):
                BigInteger.Kernel.minus_eq(x, r2)
            else:
                val = BigInteger(BigInteger.Sign.Positive, kPlusOne + 1)
                val._BigInteger__data[kPlusOne] = 1
                BigInteger.Kernel.minus_eq(val, r2)
                BigInteger.Kernel.plus_eq(x, val)
            while BigInteger.op_greater_than_or_equal(x, n):
                BigInteger.Kernel.minus_eq(x, n)

        def difference(self, a: BigInteger, b: BigInteger) -> BigInteger:
            mod = self.__mod
            cmp = BigInteger.Kernel.compare(a, b)
            if cmp == BigInteger.Sign.Zero:
                return BigInteger(0)
            if cmp == BigInteger.Sign.Positive:
                diff = BigInteger.op_subtraction(a, b)
            elif cmp == BigInteger.Sign.Negative:
                diff = BigInteger.op_subtraction(b, a)
            else:
                raise InvalidOperationException()
            if BigInteger.op_greater_than_or_equal(diff, mod):
                if diff._BigInteger__length >= mod._BigInteger__length << 1:
                    diff = BigInteger.op_modulus(diff, mod)
                else:
                    self.barrett_reduction(diff)
            if cmp == BigInteger.Sign.Negative:
                diff = BigInteger.op_subtraction(mod, diff)
            return diff

        @overload
        def even_pow(self, b: BigInteger, exp: BigInteger, /) -> BigInteger: ...
        @overload
        def even_pow(self, b: int, exp: BigInteger, /) -> BigInteger: ...
        def even_pow(self, b: BigInteger | int, exp: BigInteger, /) -> BigInteger:
            mod = self.__mod
            if isinstance(b, BigInteger):
                resultNum = BigInteger(BigInteger(1), mod._BigInteger__length << 1)
                tempNum = BigInteger(BigInteger.op_modulus(b, mod), mod._BigInteger__length << 1)
                totalBits = exp.bit_count()
                wkspace = [0] * (mod._BigInteger__length << 1)
                for pos in range(totalBits):
                    if exp.test_bit(pos):
                        for k in range(len(wkspace)):
                            wkspace[k] = 0
                        BigInteger.Kernel.multiply(
                            resultNum._BigInteger__data, 0, resultNum._BigInteger__length,
                            tempNum._BigInteger__data, 0, tempNum._BigInteger__length,
                            wkspace, 0)
                        resultNum._BigInteger__length += tempNum._BigInteger__length
                        t = wkspace
                        wkspace = resultNum._BigInteger__data
                        resultNum._BigInteger__data = t
                        self.barrett_reduction(resultNum)
                    wkspace = BigInteger.Kernel.square_positive(tempNum, wkspace)
                    self.barrett_reduction(tempNum)
                    if BigInteger.op_equality(tempNum, 1):
                        return resultNum
                return resultNum
            exp.normalize()
            wkspace = [0] * (mod._BigInteger__length << 2)
            resultNum = BigInteger(BigInteger(b), mod._BigInteger__length << 2)
            pos = exp.bit_count() - 2
            while True:
                wkspace = BigInteger.Kernel.square_positive(resultNum, wkspace)
                if resultNum._BigInteger__length >= mod._BigInteger__length:
                    self.barrett_reduction(resultNum)
                if exp.test_bit(pos):
                    _scale_reduce(mod, resultNum, b, False)
                if not pos > 0:
                    break
                pos -= 1
            return resultNum

        def multiply(self, a: BigInteger, b: BigInteger) -> BigInteger:
            mod = self.__mod
            if BigInteger.op_equality(a, 0) or BigInteger.op_equality(b, 0):
                return BigInteger(0)
            if a._BigInteger__length >= mod._BigInteger__length << 1:
                a = BigInteger.op_modulus(a, mod)
            if b._BigInteger__length >= mod._BigInteger__length << 1:
                b = BigInteger.op_modulus(b, mod)
            if a._BigInteger__length >= mod._BigInteger__length:
                self.barrett_reduction(a)
            if b._BigInteger__length >= mod._BigInteger__length:
                self.barrett_reduction(b)
            ret = BigInteger(BigInteger.op_multiply(a, b))
            self.barrett_reduction(ret)
            return ret

        @overload
        def odd_pow(self, b: BigInteger, exp: BigInteger, /) -> BigInteger: ...
        @overload
        def odd_pow(self, b: int, exp: BigInteger, /) -> BigInteger: ...
        def odd_pow(self, b: BigInteger | int, exp: BigInteger, /) -> BigInteger:
            mod = self.__mod
            md = mod._BigInteger__data
            if isinstance(b, BigInteger):
                resultNum = BigInteger(
                    BigInteger.Montgomery.to_mont(BigInteger(1), mod), mod._BigInteger__length << 1)
                tempNum = BigInteger(
                    BigInteger.Montgomery.to_mont(b, mod), mod._BigInteger__length << 1)
                mPrime = BigInteger.Montgomery.inverse(md[0])
                totalBits = exp.bit_count()
                wkspace = [0] * (mod._BigInteger__length << 1)
                for pos in range(totalBits):
                    if exp.test_bit(pos):
                        for k in range(len(wkspace)):
                            wkspace[k] = 0
                        BigInteger.Kernel.multiply(
                            resultNum._BigInteger__data, 0, resultNum._BigInteger__length,
                            tempNum._BigInteger__data, 0, tempNum._BigInteger__length,
                            wkspace, 0)
                        resultNum._BigInteger__length += tempNum._BigInteger__length
                        t = wkspace
                        wkspace = resultNum._BigInteger__data
                        resultNum._BigInteger__data = t
                        BigInteger.Montgomery.reduce(resultNum, mod, mPrime)
                    wkspace = BigInteger.Kernel.square_positive(tempNum, wkspace)
                    BigInteger.Montgomery.reduce(tempNum, mod, mPrime)
                BigInteger.Montgomery.reduce(resultNum, mod, mPrime)
                return resultNum
            exp.normalize()
            wkspace = [0] * (mod._BigInteger__length << 2)
            resultNum = BigInteger.Montgomery.to_mont(BigInteger(b), mod)
            resultNum = BigInteger(resultNum, mod._BigInteger__length << 2)
            mPrime = BigInteger.Montgomery.inverse(md[0])
            pos = exp.bit_count() - 2
            while True:
                wkspace = BigInteger.Kernel.square_positive(resultNum, wkspace)
                resultNum = BigInteger.Montgomery.reduce(resultNum, mod, mPrime)
                if exp.test_bit(pos):
                    _scale_reduce(mod, resultNum, b, True)
                if not pos > 0:
                    break
                pos -= 1
            resultNum = BigInteger.Montgomery.reduce(resultNum, mod, mPrime)
            return resultNum

        def pow(self, b: BigInteger, exp: BigInteger) -> BigInteger:
            if (self.__mod._BigInteger__data[0] & 1) == 1:
                return self.odd_pow(b, exp)
            return self.even_pow(b, exp)

    class Montgomery:
        @staticmethod
        def inverse(n: int) -> int:
            y = n & _U32
            while True:
                z = (n * y) & _U32
                if z == 1:
                    break
                y = (y * ((2 - z) & _U32)) & _U32
            return (-y) & _U32

        @staticmethod
        def reduce(n, m, mPrime: int) -> BigInteger:
            A = n
            a = A._BigInteger__data
            mm = m._BigInteger__data
            i = 0
            while i < m._BigInteger__length:
                u_i = (a[0] * mPrime) & _U32
                mP = 0
                aSP = 0
                aDP = 0
                c = (u_i * mm[mP]) + a[aSP]
                mP += 1
                aSP += 1
                c >>= 32
                j = 1
                while j < m._BigInteger__length:
                    c += (u_i * mm[mP]) + a[aSP]
                    mP += 1
                    aSP += 1
                    a[aDP] = c & _U32
                    aDP += 1
                    c >>= 32
                    j += 1
                while j < A._BigInteger__length:
                    c += a[aSP]
                    aSP += 1
                    a[aDP] = c & _U32
                    aDP += 1
                    c >>= 32
                    j += 1
                    if c == 0:
                        break
                while j < A._BigInteger__length:
                    a[aDP] = a[aSP]
                    aDP += 1
                    aSP += 1
                    j += 1
                a[aDP] = c & _U32
                i += 1
            while A._BigInteger__length > 1 and a[A._BigInteger__length - 1] == 0:
                A._BigInteger__length -= 1
            if BigInteger.op_greater_than_or_equal(A, m):
                BigInteger.Kernel.minus_eq(A, m)
            return A

        @staticmethod
        def to_mont(n, m) -> BigInteger:
            n.normalize()
            m.normalize()
            n = BigInteger.op_left_shift(n, m._BigInteger__length * 32)
            n = BigInteger.op_modulus(n, m)
            return n
