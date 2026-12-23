from __future__ import annotations

import unicodedata

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatInfo
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbehaviour import IStringBehaviour
    from aspose.foundation.common.strings.istringbuilder import IStringBuilder
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
else:
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')


class NumberFormatter_partial_part_2:

    def append_decimal_string(self, precision: int, sources: list[IChar], sb: IStringBuilder) -> None:
        self.append_digits(
            self._NumberFormatter__digits_len - precision - self._NumberFormatter__dec_point_pos,
            self._NumberFormatter__digits_len - self._NumberFormatter__dec_point_pos,
            sources,
            sb,
        )

    def append_exponent(self, nfi: NumberFormatInfo, exponent: int, minDigits: int) -> None:
        if self._NumberFormatter__specifier_is_upper or self._NumberFormatter__specifier == 'R':
            self.append('E')
        else:
            self.append('e')

        if exponent >= 0:
            self.append(nfi.positive_sign)
        else:
            self.append(nfi.negative_sign)
            exponent = -exponent

        if exponent == 0:
            self.append('0', minDigits)
        elif exponent < 10:
            self.append('0', minDigits - 1)
            self.append(chr((ord('0') | exponent) & 0xFFFF))
        else:
            hex_digit = self.fast_to_dec_hex(exponent)
            if exponent >= 100 or minDigits == 3:
                self.append(chr((ord('0') | (hex_digit >> 8)) & 0xFFFF))
            self.append(chr((ord('0') | ((hex_digit >> 4) & 0xF)) & 0xFFFF))
            self.append(chr((ord('0') | (hex_digit & 0xF)) & 0xFFFF))

    def append_integer_string(self, minLength: int, sources: list[IChar], sb: IStringBuilder) -> None:
        if self._NumberFormatter__dec_point_pos <= 0:
            source = sources[len(sources) - 1] if (sources is not None and len(sources) > 0) else None
            sb.append('0', minLength, source)
            return

        if self._NumberFormatter__dec_point_pos < minLength:
            sb.append('0', minLength - self._NumberFormatter__dec_point_pos, None)

        self.append_digits(
            self._NumberFormatter__digits_len - self._NumberFormatter__dec_point_pos,
            self._NumberFormatter__digits_len,
            sources,
            sb,
        )

    @property
    def decimal_digits(self) -> int:
        if self._NumberFormatter__digits_len > self._NumberFormatter__dec_point_pos:
            return self._NumberFormatter__digits_len - self._NumberFormatter__dec_point_pos
        return 0

    def divide_10(self, count: int) -> None:
        if count <= 0 or self._NumberFormatter__digits_len == 0:
            return
        self._NumberFormatter__dec_point_pos -= count

    @staticmethod
    def fast_to_dec_hex(val: int) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        table = NumberFormatter._NumberFormatter__dec_hex_digits
        if val < 100:
            return table[val]

        # Uses 2^19 (524288) to compute val / 100 for val < 10000.
        v = (val * 5243) >> 19
        return (table[v] << 8) | table[val - v * 100]

    def format_custom(
        self,
        format: IString,
        nfi: NumberFormatInfo,
        options: NumberFormattingOptions,
        stringBehaviour: IStringBehaviour,
    ) -> IString:
        from aspose.foundation.base.numberformatter import NumberFormatter

        p = self._NumberFormatter__positive
        offset = 0
        length = 0
        p, offset, length = NumberFormatter.CustomInfo.get_active_section(
            format.to_system_string(), p, self.is_zero, offset, length
        )
        if length == 0:
            if self._NumberFormatter__positive:
                return stringBehaviour.empty_string
            return stringBehaviour.create_string(nfi.negative_sign)
        self._NumberFormatter__positive = p

        info = NumberFormatter.CustomInfo.parse(format, offset, length, options, stringBehaviour)
        sbInt = stringBehaviour.create_builder(info.IntegerDigits * 2)
        sbDec = stringBehaviour.create_builder(info.DecimalDigits * 2)

        if info.Percents > 0:
            self.multiply_10(2 * info.Percents)
        if info.Permilles > 0:
            self.multiply_10(3 * info.Permilles)

        if info.DividePlaces > 0:
            self.divide_10(info.DividePlaces)

        self.round_decimal(info.DecimalDigits)

        if info.IntegerDigits != 0:
            self.append_integer_string(self.integer_digits, info.IntegerDigitSources, sbInt)

        self.append_decimal_string(self.decimal_digits, info.DecimalDigitSources, sbDec)

        if sbInt.length < info.IntegerDigits - info.IntegerHeadSharpDigits:
            sbInt.insert(
                0,
                "0",
                info.IntegerDigits - info.IntegerHeadSharpDigits - sbInt.length,
                info.IntegerDigitSources,
            )
        if info.IntegerDigits == info.IntegerHeadSharpDigits and self.is_zero_only(sbInt):
            sbInt.remove(0, sbInt.length)

        self.zero_trim_end(sbDec, True)
        while sbDec.length < info.DecimalDigits - info.DecimalTailSharpDigits:
            if sbDec.length < len(info.DecimalDigitSources):
                source = info.DecimalDigitSources[sbDec.length]
            else:
                source = None
            sbDec.append('0', source)
        if sbDec.length > info.DecimalDigits:
            sbDec.remove(info.DecimalDigits, sbDec.length - info.DecimalDigits)

        return info.format(
            format,
            offset,
            length,
            nfi,
            self._NumberFormatter__positive,
            self.is_zero,
            sbInt,
            sbDec,
            self._NumberFormatter__value,
        )

    def format_exponential(self, precision: int, nfi: NumberFormatInfo, expDigits: int) -> str:
        digits = self._NumberFormatter__digits_len
        exponent = self._NumberFormatter__dec_point_pos - 1
        self._NumberFormatter__dec_point_pos = 1

        self.reset_char_buf(precision + 8)

        if not self._NumberFormatter__positive:
            self.append(nfi.negative_sign)

        self.append_one_digit(digits - 1)

        if precision > 0:
            self.append(nfi.number_decimal_separator)
            self.append_digits(digits - precision - 1, digits - self._NumberFormatter__dec_point_pos)

        self.append_exponent(nfi, exponent, expDigits)

        return "".join(self._NumberFormatter__cbuf[:self._NumberFormatter__ind])

    def format_general(
        self,
        precision: int,
        nfi: NumberFormatInfo,
        stringBehaviour: IStringBehaviour,
    ) -> IString:
        if precision == -1:
            enable_exp = self.is_floating_source
            precision = self._NumberFormatter__def_precision
        else:
            enable_exp = True
            if precision == 0:
                precision = self._NumberFormatter__def_precision
            self.round_pos(precision)

        int_digits = self._NumberFormatter__dec_point_pos
        digits = self._NumberFormatter__digits_len
        dec_digits = digits - int_digits

        if (int_digits > precision or int_digits <= -4) and enable_exp:
            return stringBehaviour.create_string(self.format_exponential(digits - 1, nfi, 2))

        if dec_digits < 0:
            dec_digits = 0
        if int_digits < 0:
            int_digits = 0
        self.reset_char_buf(dec_digits + int_digits + 3)

        if not self._NumberFormatter__positive:
            self.append(nfi.negative_sign)

        if int_digits == 0:
            self.append('0')
        else:
            self.append_digits(digits - int_digits, digits)

        if dec_digits > 0:
            self.append(nfi.number_decimal_separator)
            self.append_digits(0, dec_digits)

        return stringBehaviour.create_string("".join(self._NumberFormatter__cbuf[:self._NumberFormatter__ind]))

    def get_clone(self):
        clone = object.__new__(type(self))
        clone.__dict__.update(self.__dict__)
        return clone

    @staticmethod
    def get_instance():
        from aspose.foundation.base.numberformatter import NumberFormatter

        holder = NumberFormatter._NumberFormatter__thread_number_formatter
        res = getattr(holder, "value", None)
        holder.value = None
        if res is None:
            return NumberFormatter(CultureInfo.current_culture)
        return res

    @property
    def integer_digits(self) -> int:
        if self._NumberFormatter__dec_point_pos > 0:
            return self._NumberFormatter__dec_point_pos
        return 1

    @property
    def is_floating_source(self) -> bool:
        from aspose.foundation.base.numberformatter import NumberFormatter

        return (
            self._NumberFormatter__def_precision == NumberFormatter._NumberFormatter__double_def_precision
            or self._NumberFormatter__def_precision == NumberFormatter._NumberFormatter__single_def_precision
        )

    @property
    def is_zero(self) -> bool:
        return self._NumberFormatter__digits_len == 0

    @staticmethod
    def is_zero_only(sb: IStringBuilder) -> bool:
        for i in range(sb.length):
            c = sb[i].to_system_char()
            if unicodedata.category(c) == "Nd" and c != '0':
                return False
        return True

    def multiply_10(self, count: int) -> None:
        if count <= 0 or self._NumberFormatter__digits_len == 0:
            return
        self._NumberFormatter__dec_point_pos += count

    def release(self) -> None:
        from aspose.foundation.base.numberformatter import NumberFormatter

        NumberFormatter._NumberFormatter__thread_number_formatter.value = self

    @staticmethod
    def replace_excluding_literals(
        s: IString,
        oldChar: str,
        newChar: str,
        stringBehaviour: IStringBehaviour,
    ) -> IString:
        from aspose.foundation.base.numberformatter import NumberFormatter

        builder = stringBehaviour.create_builder()

        enumerator = NumberFormatter.LiteralsAwareCharEnumerator(s, False)
        while enumerator.move_next():
            if (not enumerator.is_in_literal) and enumerator.current.to_system_char() == oldChar:
                builder.append(newChar, enumerator.current)
            else:
                builder.append(enumerator.current)

        return builder.to_i_string()

    def round_decimal(self, decimals: int) -> None:
        self.round_bits(self._NumberFormatter__digits_len - self._NumberFormatter__dec_point_pos - decimals)

    def round_pos(self, pos: int) -> None:
        self.round_bits(self._NumberFormatter__digits_len - pos)

    @staticmethod
    def zero_trim_end(sb: IStringBuilder, canEmpty: bool) -> None:
        trailing = 0
        i = sb.length - 1
        while ((i >= 0) if canEmpty else (i > 0)):
            if sb[i].to_system_char() != '0':
                break
            trailing += 1
            i -= 1

        if trailing > 0:
            sb.remove(sb.length - trailing, trailing)