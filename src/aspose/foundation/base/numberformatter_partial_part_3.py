from __future__ import annotations

import struct
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.globalization import CharUnicodeInfo
    from dotnet.globalization import IFormatProvider
    from dotnet.globalization import NumberFormatInfo
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from dotnet.globalization import UnicodeCategory
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbehaviour import IStringBehaviour
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
else:
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    CharUnicodeInfo = _lazy_import(globals(), 'CharUnicodeInfo', 'dotnet.globalization', 'CharUnicodeInfo')
    NumberFormatInfo = _lazy_import(globals(), 'NumberFormatInfo', 'dotnet.globalization', 'NumberFormatInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    UnicodeCategory = _lazy_import(globals(), 'UnicodeCategory', 'dotnet.globalization', 'UnicodeCategory')


def _add_one_dec_hex_value(val: int) -> int:
    if (val & 0xffff) == 0x9999:
        if (val & 0xffffff) == 0x999999:
            if (val & 0xfffffff) == 0x9999999:
                return (val + 0x06666667) & 0xFFFFFFFF
            return (val + 0x00666667) & 0xFFFFFFFF
        if (val & 0xfffff) == 0x99999:
            return (val + 0x00066667) & 0xFFFFFFFF
        return (val + 0x00006667) & 0xFFFFFFFF
    if (val & 0xff) == 0x99:
        if (val & 0xfff) == 0x999:
            return (val + 0x00000667) & 0xFFFFFFFF
        return (val + 0x00000067) & 0xFFFFFFFF
    if (val & 0xf) == 0x9:
        return (val + 0x00000007) & 0xFFFFFFFF
    return (val + 1) & 0xFFFFFFFF


def _count_trailing_zeros_value(val: int) -> int:
    if (val & 0xffff) == 0:
        if (val & 0xffffff) == 0:
            if (val & 0xfffffff) == 0:
                return 7
            return 6
        if (val & 0xfffff) == 0:
            return 5
        return 4
    if (val & 0xff) == 0:
        if (val & 0xfff) == 0:
            return 3
        return 2
    if (val & 0xf) == 0:
        return 1
    return 0


def _fast_dec_hex_len_value(val: int) -> int:
    if val < 0x100:
        if val < 0x10:
            return 1
        return 2
    if val < 0x1000:
        return 3
    return 4


def _dec_hex_len_value(val: int) -> int:
    from aspose.foundation.base.numberformatter import NumberFormatter

    if val < 0x10000:
        return NumberFormatter.fast_dec_hex_len(val)
    return 4 + NumberFormatter.fast_dec_hex_len(val >> 16)


def _dec_hex_len_instance(self) -> int:
    if self._NumberFormatter__val_4 != 0:
        return _dec_hex_len_value(self._NumberFormatter__val_4) + 24
    if self._NumberFormatter__val_3 != 0:
        return _dec_hex_len_value(self._NumberFormatter__val_3) + 16
    if self._NumberFormatter__val_2 != 0:
        return _dec_hex_len_value(self._NumberFormatter__val_2) + 8
    if self._NumberFormatter__val_1 != 0:
        return _dec_hex_len_value(self._NumberFormatter__val_1)
    return 0


def _init_format(self, format, string_behaviour) -> None:
    self._NumberFormatter__val_1 = 0
    self._NumberFormatter__val_2 = 0
    self._NumberFormatter__val_3 = 0
    self._NumberFormatter__val_4 = 0
    self._NumberFormatter__offset = 0
    self._NumberFormatter__na_n = False
    self._NumberFormatter__infinity = False
    self._NumberFormatter__is_custom_format = False
    self._NumberFormatter__specifier_is_upper = True
    self._NumberFormatter__precision = -1

    if string_behaviour.is_null_or_empty(format):
        self._NumberFormatter__specifier = 'G'
        return

    self._NumberFormatter__is_custom_format = True
    self._NumberFormatter__specifier = '0'


def _init_value(self, format, value, def_precision, string_behaviour) -> None:
    from aspose.foundation.base.numberformatter import NumberFormatter

    _init_format(self, format, string_behaviour)
    self._NumberFormatter__value = value
    self._NumberFormatter__def_precision = def_precision
    bits = struct.unpack('<q', struct.pack('<d', value))[0]
    self._NumberFormatter__positive = bits >= 0
    bits &= 0x7FFFFFFFFFFFFFFF
    if bits == 0:
        self._NumberFormatter__dec_point_pos = 1
        self._NumberFormatter__digits_len = 0
        self._NumberFormatter__positive = True
        return

    shift = NumberFormatter._NumberFormatter__double_bits_exponent_shift
    mantissa_mask = NumberFormatter._NumberFormatter__double_bits_mantissa_mask
    exponent_mask = NumberFormatter._NumberFormatter__double_bits_exponent_mask
    dp = NumberFormatter._NumberFormatter__double_def_precision

    e = bits >> shift
    m = bits & mantissa_mask
    if e == exponent_mask:
        self._NumberFormatter__na_n = m != 0
        self._NumberFormatter__infinity = m == 0
        return

    exp_adjust = 0
    if e == 0:
        # We need 'm' to be large enough so we won't lose precision.
        e = 1
        scale = NumberFormatter.scale_order(m)
        if scale < dp:
            exp_adjust = scale - dp
            m *= NumberFormatter.get_ten_power_of(-exp_adjust)
    else:
        m = (m + mantissa_mask + 1) * 10
        exp_adjust = -1

    # multiply the mantissa by 10 ^ N
    table = NumberFormatter._NumberFormatter__mantissa_bits_table
    tens_table = NumberFormatter._NumberFormatter__tens_exponent_table
    lo = m & 0xFFFFFFFF
    hi = m >> 32
    lo2 = table[e]
    hi2 = lo2 >> 32
    lo2 = lo2 & 0xFFFFFFFF
    mm = hi * lo2 + lo * hi2 + ((lo * lo2) >> 32)
    res = hi * hi2 + (mm >> 32)
    threshold = NumberFormatter._NumberFormatter__seventeen_digits_threshold
    while res < threshold:
        mm = (mm & 0xFFFFFFFF) * 10
        res = res * 10 + (mm >> 32)
        exp_adjust -= 1
    if (mm & 0x80000000) != 0:
        res += 1

    order = dp + 2
    self._NumberFormatter__dec_point_pos = tens_table[e] + exp_adjust + order

    # Rescale 'res' to the initial precision (15-17 for doubles).
    initial_precision = self.initial_floating_precision()
    if order > initial_precision:
        val = NumberFormatter.get_ten_power_of(order - initial_precision)
        res = (res + (val >> 1)) // val
        order = initial_precision
    if res >= NumberFormatter.get_ten_power_of(order):
        order += 1
        self._NumberFormatter__dec_point_pos += 1

    self.init_dec_hex_digits(res)
    self._NumberFormatter__offset = self.count_trailing_zeros()
    self._NumberFormatter__digits_len = order - self._NumberFormatter__offset


def _is_digit(ch: str) -> bool:
    return CharUnicodeInfo.get_unicode_category(ch) == UnicodeCategory.DecimalDigitNumber


def _number_to_string_instance(self, format, nfi, options, string_behaviour):
    if self._NumberFormatter__specifier == 'G':
        return self.format_general(self._NumberFormatter__precision, nfi, string_behaviour)
    if self._NumberFormatter__is_custom_format:
        return self.format_custom(format, nfi, options, string_behaviour)
    raise FormatException("The specified format '" + format.to_system_string() + "' is invalid")


def _number_to_string_static(format, value, fp, options, string_behaviour):
    from aspose.foundation.base.numberformatter import NumberFormatter

    drop_option = NumberFormatter.has_format_drop_option(format)
    format = NumberFormatter.replace_excluding_literals(format, 'x', '#', string_behaviour)

    inst = NumberFormatter.get_instance()
    inst.init(format, value, NumberFormatter._NumberFormatter__double_def_precision, string_behaviour)
    nfi = inst.get_number_format_instance(fp)
    if inst._NumberFormatter__na_n:
        res = string_behaviour.create_string(nfi.na_n_symbol)
    elif inst._NumberFormatter__infinity:
        if inst._NumberFormatter__positive:
            res = string_behaviour.create_string(nfi.positive_infinity_symbol)
        else:
            res = string_behaviour.create_string(nfi.negative_infinity_symbol)
    elif inst._NumberFormatter__specifier == 'R':
        res = inst.format_roundtrip(value, nfi, string_behaviour)
    else:
        res = _number_to_string_instance(inst, format, nfi, options, string_behaviour)
    inst.release()

    # WORDSNET-11445 Support drop option.
    if drop_option:
        if format[0].to_system_char() != '-' and format[0].to_system_char() != '+' and value < 0:
            res = res.remove(0, 1)

        digits_number = len(format.to_system_string().split('#')) - 1
        digit_count = 0
        current_count = format.length - 1
        tmp = [None] * format.length
        for i in range(res.length - 1, -1, -1):
            ch = res[i]
            if digit_count < digits_number or not _is_digit(ch.to_system_char()):
                if not 0 <= current_count < len(tmp):
                    raise IndexOutOfRangeException()
                tmp[current_count] = ch
                current_count -= 1
                if _is_digit(ch.to_system_char()):
                    digit_count += 1

        builder = string_behaviour.create_builder()
        for c in tmp:
            if c is not None:
                builder.append(c)

        res = builder.to_i_string()

    return res


class NumberFormatter_partial_part_3:
    @overload
    def add_one_to_dec_hex(self) -> None: ...
    @overload
    def add_one_to_dec_hex(val: int, /) -> int: ...
    def add_one_to_dec_hex(self, val: int = ..., /) -> None | int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        if isinstance(self, NumberFormatter):
            if val is ...:
                if self._NumberFormatter__val_1 == 0x99999999:
                    self._NumberFormatter__val_1 = 0
                    if self._NumberFormatter__val_2 == 0x99999999:
                        self._NumberFormatter__val_2 = 0
                        if self._NumberFormatter__val_3 == 0x99999999:
                            self._NumberFormatter__val_3 = 0
                            self._NumberFormatter__val_4 = _add_one_dec_hex_value(self._NumberFormatter__val_4)
                        else:
                            self._NumberFormatter__val_3 = _add_one_dec_hex_value(self._NumberFormatter__val_3)
                    else:
                        self._NumberFormatter__val_2 = _add_one_dec_hex_value(self._NumberFormatter__val_2)
                else:
                    self._NumberFormatter__val_1 = _add_one_dec_hex_value(self._NumberFormatter__val_1)
                return None
            return _add_one_dec_hex_value(val)
        return _add_one_dec_hex_value(self)

    @overload
    def count_trailing_zeros(self) -> int: ...
    @overload
    def count_trailing_zeros(val: int, /) -> int: ...
    def count_trailing_zeros(self, val: int = ..., /) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        if isinstance(self, NumberFormatter):
            if val is ...:
                if self._NumberFormatter__val_1 != 0:
                    return _count_trailing_zeros_value(self._NumberFormatter__val_1)
                if self._NumberFormatter__val_2 != 0:
                    return _count_trailing_zeros_value(self._NumberFormatter__val_2) + 8
                if self._NumberFormatter__val_3 != 0:
                    return _count_trailing_zeros_value(self._NumberFormatter__val_3) + 16
                if self._NumberFormatter__val_4 != 0:
                    return _count_trailing_zeros_value(self._NumberFormatter__val_4) + 24
                return self._NumberFormatter__digits_len
            return _count_trailing_zeros_value(val)
        return _count_trailing_zeros_value(self)

    @overload
    @staticmethod
    def dec_hex_len(val: int, /) -> int: ...
    @overload
    @staticmethod
    def dec_hex_len(self) -> int: ...
    @staticmethod
    def dec_hex_len(val: int = ..., /) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        if isinstance(val, NumberFormatter):
            return _dec_hex_len_instance(val)
        return _dec_hex_len_value(val)

    @staticmethod
    def fast_dec_hex_len(val: int) -> int:
        return _fast_dec_hex_len_value(val)

    def format_roundtrip(self, origval: float, nfi: NumberFormatInfo, stringBehaviour: IStringBehaviour) -> IString:
        from aspose.foundation.base.numberformatter import NumberFormatter

        nfc = self.get_clone()
        if (origval >= NumberFormatter._NumberFormatter__min_roundtrip_val
                and origval <= NumberFormatter._NumberFormatter__max_roundtrip_val):
            short_rep = self.format_general(self._NumberFormatter__def_precision, nfi, stringBehaviour)
            parsed = NumberParsing.parse_double(
                short_rep.to_system_string(),
                NumberStyles.Float | NumberStyles.AllowThousands,
                nfi,
            )
            if origval == parsed:
                return short_rep
        return nfc.format_general(self._NumberFormatter__def_precision + 2, nfi, stringBehaviour)

    def get_number_format_instance(self, fp: IFormatProvider) -> NumberFormatInfo:
        if self._NumberFormatter__nfi is not None and fp is None:
            return self._NumberFormatter__nfi
        return NumberFormatInfo.get_instance(fp)

    @staticmethod
    def get_ten_power_of(i: int) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        table = NumberFormatter._NumberFormatter__ten_powers_list
        if not 0 <= i < len(table):
            raise IndexOutOfRangeException()
        return table[i]

    @overload
    def init(self, format: IString, stringBehaviour: IStringBehaviour, /) -> None: ...
    @overload
    def init(self, format: IString, value: float, defPrecision: int, stringBehaviour: IStringBehaviour, /) -> None: ...
    def init(self, format: IString, stringBehaviour: IStringBehaviour | float, defPrecision: int = ..., stringBehaviour_4: IStringBehaviour = ..., /) -> None:
        if defPrecision is ...:
            _init_format(self, format, stringBehaviour)
        else:
            _init_value(self, format, stringBehaviour, defPrecision, stringBehaviour_4)

    def init_dec_hex_digits(self, value: int) -> None:
        from aspose.foundation.base.numberformatter import NumberFormatter

        hundred_million = NumberFormatter._NumberFormatter__hundred_million
        if value >= hundred_million:
            div1 = value // hundred_million
            value -= hundred_million * div1
            if div1 >= hundred_million:
                div2 = div1 // hundred_million
                div1 = div1 - div2 * hundred_million
                self._NumberFormatter__val_3 = self.to_dec_hex(int(div2))
            if div1 != 0:
                self._NumberFormatter__val_2 = self.to_dec_hex(int(div1))
        if value != 0:
            self._NumberFormatter__val_1 = self.to_dec_hex(int(value))

    def initial_floating_precision(self) -> int:
        spec = self._NumberFormatter__specifier
        def_precision = self._NumberFormatter__def_precision
        precision = self._NumberFormatter__precision
        if spec == 'R':
            return def_precision + 2
        if precision < def_precision:
            return def_precision
        if spec == 'G':
            return min(def_precision + 2, precision)
        if spec == 'E':
            return min(def_precision + 2, precision + 1)
        return def_precision

    @property
    def is_zero_integer(self) -> bool:
        return self._NumberFormatter__digits_len == 0 or self._NumberFormatter__dec_point_pos <= 0

    @overload
    @staticmethod
    def number_to_string(format: IString, value: float, fp: IFormatProvider, options: NumberFormattingOptions, stringBehaviour: IStringBehaviour, /) -> IString: ...
    @overload
    @staticmethod
    def number_to_string(self, format: IString, nfi: NumberFormatInfo, options: NumberFormattingOptions, stringBehaviour: IStringBehaviour, /) -> IString: ...
    @staticmethod
    def number_to_string(format: IString, value: float | NumberFormatInfo, fp: IFormatProvider | NumberFormattingOptions, options: NumberFormattingOptions | IStringBehaviour, stringBehaviour: IStringBehaviour = ..., /) -> IString:
        from aspose.foundation.base.numberformatter import NumberFormatter

        if isinstance(format, NumberFormatter):
            # instance form: self=format, format=value, nfi=fp, options=options, stringBehaviour=stringBehaviour
            return _number_to_string_instance(format, value, fp, options, stringBehaviour)
        return _number_to_string_static(format, value, fp, options, stringBehaviour)

    def remove_trailing_zeros(self) -> None:
        self._NumberFormatter__offset = self.count_trailing_zeros()
        self._NumberFormatter__digits_len -= self._NumberFormatter__offset
        if self._NumberFormatter__digits_len == 0:
            self._NumberFormatter__offset = 0
            self._NumberFormatter__dec_point_pos = 1
            self._NumberFormatter__positive = True

    def round_bits(self, shift: int) -> None:
        from aspose.foundation.base.numberformatter import NumberFormatter

        if shift <= 0:
            return

        if shift > self._NumberFormatter__digits_len:
            self._NumberFormatter__digits_len = 0
            self._NumberFormatter__dec_point_pos = 1
            self._NumberFormatter__val_1 = 0
            self._NumberFormatter__val_2 = 0
            self._NumberFormatter__val_3 = 0
            self._NumberFormatter__val_4 = 0
            self._NumberFormatter__positive = True
            return

        shift += self._NumberFormatter__offset
        self._NumberFormatter__digits_len += self._NumberFormatter__offset
        while shift > 8:
            self._NumberFormatter__val_1 = self._NumberFormatter__val_2
            self._NumberFormatter__val_2 = self._NumberFormatter__val_3
            self._NumberFormatter__val_3 = self._NumberFormatter__val_4
            self._NumberFormatter__val_4 = 0
            self._NumberFormatter__digits_len -= 8
            shift -= 8

        shift = (shift - 1) << 2
        v = self._NumberFormatter__val_1 >> shift
        rem16 = v & 0xf
        self._NumberFormatter__val_1 = ((v ^ rem16) << shift) & 0xFFFFFFFF

        if rem16 >= 0x5:
            self._NumberFormatter__val_1 |= 0x99999999 >> (28 - shift)
            self.add_one_to_dec_hex()
            newlen = NumberFormatter.dec_hex_len(self)
            self._NumberFormatter__dec_point_pos = (
                self._NumberFormatter__dec_point_pos + newlen - self._NumberFormatter__digits_len
            )
            self._NumberFormatter__digits_len = newlen

        self.remove_trailing_zeros()

    @staticmethod
    def scale_order(hi: int) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        for i in range(NumberFormatter._NumberFormatter__ten_powers_list_length - 1, -1, -1):
            if hi >= NumberFormatter.get_ten_power_of(i):
                return i + 1
        return 1

    @staticmethod
    def to_dec_hex(val: int) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        res = 0
        if val >= 10000:
            v = val // 10000 if val >= 0 else -((-val) // 10000)
            val -= v * 10000
            res = NumberFormatter.fast_to_dec_hex(v) << 16
        return (res | NumberFormatter.fast_to_dec_hex(val)) & 0xFFFFFFFF