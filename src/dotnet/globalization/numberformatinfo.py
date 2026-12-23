from __future__ import annotations
import copy


from dotnet.globalization._static import StaticMeta, StaticProperty
from dotnet.globalization.iformatprovider import IFormatProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.globalization import _errors
    from dotnet.globalization import cultureinfo
    from dotnet.globalization.charunicodeinfo import CharUnicodeInfo
    from dotnet.globalization.digitshapes import DigitShapes
    from dotnet.globalization.unicodecategory import UnicodeCategory
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')
    cultureinfo = _lazy_import(globals(), 'cultureinfo', 'dotnet.globalization', 'cultureinfo')
    CharUnicodeInfo = _lazy_import(globals(), 'CharUnicodeInfo', 'dotnet.globalization.charunicodeinfo', 'CharUnicodeInfo')
    DigitShapes = _lazy_import(globals(), 'DigitShapes', 'dotnet.globalization.digitshapes', 'DigitShapes')
    UnicodeCategory = _lazy_import(globals(), 'UnicodeCategory', 'dotnet.globalization.unicodecategory', 'UnicodeCategory')

ASCII_DIGITS = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
GROUP_SIZE = "Every element in the value array should be between one and nine, except for the last element, which can be zero."
NATIVE_DIGIT_COUNT = "The NativeDigits array must contain exactly ten members."
NATIVE_DIGIT_VALUE = ("Each member of the NativeDigits array must be a single text element (one or more UTF-16 code "
                      "points) with a Unicode Nd (Number, Decimal Digit) property indicating it is a digit.")
DIGIT_SUBSTITUTION = ("The DigitSubstitution property must be of a valid member of the DigitShapes enumeration. Valid "
                      "entries include Context, NativeNational or None.")
NULL_IN_ARRAY = "Found a null value within an array."
FIELDS = {
    "currencyDecimalDigits": "_currency_decimal_digits", "currencyDecimalSeparator": "_currency_decimal_separator",
    "currencyGroupSeparator": "_currency_group_separator", "currencyGroupSizes": "_currency_group_sizes",
    "currencyNegativePattern": "_currency_negative_pattern", "currencyPositivePattern": "_currency_positive_pattern",
    "currencySymbol": "_currency_symbol", "digitSubstitution": "_digit_substitution", "naNSymbol": "_nan_symbol",
    "nativeDigits": "_native_digits", "negativeInfinitySymbol": "_negative_infinity_symbol",
    "negativeSign": "_negative_sign", "numberDecimalDigits": "_number_decimal_digits",
    "numberDecimalSeparator": "_number_decimal_separator", "numberGroupSeparator": "_number_group_separator",
    "numberGroupSizes": "_number_group_sizes", "numberNegativePattern": "_number_negative_pattern",
    "percentDecimalDigits": "_percent_decimal_digits", "percentDecimalSeparator": "_percent_decimal_separator",
    "percentGroupSeparator": "_percent_group_separator", "percentGroupSizes": "_percent_group_sizes",
    "percentNegativePattern": "_percent_negative_pattern", "percentPositivePattern": "_percent_positive_pattern",
    "percentSymbol": "_percent_symbol", "perMilleSymbol": "_per_mille_symbol",
    "positiveInfinitySymbol": "_positive_infinity_symbol", "positiveSign": "_positive_sign",
}
ARRAYS = ("_currency_group_sizes", "_number_group_sizes", "_percent_group_sizes", "_native_digits")


def _current_info():
    culture = cultureinfo.CultureInfo.current_culture
    if type(culture) is cultureinfo.CultureInfo:
        return culture.number_format
    return culture.get_format(NumberFormatInfo)


def _invariant_info():
    return cultureinfo.CultureInfo.invariant_culture.number_format


def _check_group_size(sizes):
    for i, size in enumerate(sizes):
        if size < 1:
            if i == len(sizes) - 1 and size == 0:
                return
            raise ArgumentException(GROUP_SIZE, "value")
        if size > 9:
            raise ArgumentException(GROUP_SIZE, "value")


def _check_native_digits(digits):
    if digits is None:
        raise ArgumentNullException("value")
    if len(digits) != 10:
        raise ArgumentException(NATIVE_DIGIT_COUNT, "value")
    for i, digit in enumerate(digits):
        if digit is None:
            raise ArgumentNullException("value", NULL_IN_ARRAY)
        if len(digit) != 1:
            if len(digit) != 2 or not ("\ud800" <= digit[0] <= "\udbff" and "\udc00" <= digit[1] <= "\udfff"):
                raise ArgumentException(NATIVE_DIGIT_VALUE, "value")
        if (CharUnicodeInfo.get_decimal_digit_value(digit, 0) != i
                and CharUnicodeInfo.get_unicode_category(digit, 0) != UnicodeCategory.PrivateUse):
            raise ArgumentException(NATIVE_DIGIT_VALUE, "value")


class NumberFormatInfo(IFormatProvider, metaclass=StaticMeta):

    current_info = StaticProperty(_current_info)
    invariant_info = StaticProperty(_invariant_info)

    def __init__(self):
        self._number_group_sizes = (3,)
        self._currency_group_sizes = (3,)
        self._percent_group_sizes = (3,)
        self._positive_sign = "+"
        self._negative_sign = "-"
        self._number_decimal_separator = "."
        self._number_group_separator = ","
        self._currency_group_separator = ","
        self._currency_decimal_separator = "."
        self._currency_symbol = "¤"
        self._nan_symbol = "NaN"
        self._positive_infinity_symbol = "Infinity"
        self._negative_infinity_symbol = "-Infinity"
        self._percent_decimal_separator = "."
        self._percent_group_separator = ","
        self._percent_symbol = "%"
        self._per_mille_symbol = "‰"
        self._native_digits = ASCII_DIGITS
        self._number_decimal_digits = 2
        self._currency_decimal_digits = 2
        self._currency_positive_pattern = 0
        self._currency_negative_pattern = 0
        self._number_negative_pattern = 1
        self._percent_positive_pattern = 0
        self._percent_negative_pattern = 0
        self._percent_decimal_digits = 2
        self._digit_substitution = DigitShapes.None_
        self._is_read_only = False

    @classmethod
    def _from_data(cls, row, read_only=False):
        info = cls()
        for key, field in FIELDS.items():
            value = row[key]
            setattr(info, field, tuple(value) if field in ARRAYS else value)
        info._digit_substitution = DigitShapes(info._digit_substitution)
        info._is_read_only = read_only
        return info

    def _verify_writable(self):
        if self._is_read_only:
            raise _errors.read_only()

    @staticmethod
    def get_instance(formatProvider):
        if formatProvider is None:
            return _current_info()
        if isinstance(formatProvider, NumberFormatInfo):
            return formatProvider
        found = formatProvider.get_format(NumberFormatInfo)
        return found if isinstance(found, NumberFormatInfo) else _current_info()

    def clone(self):
        n = copy.copy(self)
        n._is_read_only = False
        return n

    @staticmethod
    def read_only(nfi):
        if nfi is None:
            raise ArgumentNullException("nfi")
        if nfi.is_read_only:
            return nfi
        info = copy.copy(nfi)
        info._is_read_only = True
        return info

    def get_format(self, formatType):
        return self if formatType is NumberFormatInfo else None

    @property
    def is_read_only(self):
        return self._is_read_only

    def _digits(self, value, field):
        if value < 0 or value > 99:
            raise _errors.out_of_range("value", value, 0, 99)
        self._verify_writable()
        setattr(self, field, value)

    def _pattern(self, value, field, high):
        if value < 0 or value > high:
            raise _errors.out_of_range("value", value, 0, high)
        self._verify_writable()
        setattr(self, field, value)

    def _separator(self, value, field):
        self._verify_writable()
        _errors.not_null_or_empty(value)
        setattr(self, field, value)

    def _writable_first(self, value, field):
        self._verify_writable()
        if value is None:
            raise ArgumentNullException("value")
        setattr(self, field, value)

    def _null_first(self, value, field):
        if value is None:
            raise ArgumentNullException("value")
        self._verify_writable()
        setattr(self, field, value)

    def _sizes(self, value, field):
        if value is None:
            raise ArgumentNullException("value")
        self._verify_writable()
        sizes = tuple(value)
        _check_group_size(sizes)
        setattr(self, field, sizes)

    @property
    def currency_decimal_digits(self):
        return self._currency_decimal_digits

    @currency_decimal_digits.setter
    def currency_decimal_digits(self, value):
        self._digits(value, "_currency_decimal_digits")

    @property
    def currency_decimal_separator(self):
        return self._currency_decimal_separator

    @currency_decimal_separator.setter
    def currency_decimal_separator(self, value):
        self._separator(value, "_currency_decimal_separator")

    @property
    def currency_group_sizes(self):
        return list(self._currency_group_sizes)

    @currency_group_sizes.setter
    def currency_group_sizes(self, value):
        self._sizes(value, "_currency_group_sizes")

    @property
    def number_group_sizes(self):
        return list(self._number_group_sizes)

    @number_group_sizes.setter
    def number_group_sizes(self, value):
        self._sizes(value, "_number_group_sizes")

    @property
    def percent_group_sizes(self):
        return list(self._percent_group_sizes)

    @percent_group_sizes.setter
    def percent_group_sizes(self, value):
        self._sizes(value, "_percent_group_sizes")

    @property
    def currency_group_separator(self):
        return self._currency_group_separator

    @currency_group_separator.setter
    def currency_group_separator(self, value):
        self._writable_first(value, "_currency_group_separator")

    @property
    def currency_symbol(self):
        return self._currency_symbol

    @currency_symbol.setter
    def currency_symbol(self, value):
        self._null_first(value, "_currency_symbol")

    @property
    def na_n_symbol(self):
        return self._nan_symbol

    @na_n_symbol.setter
    def na_n_symbol(self, value):
        self._null_first(value, "_nan_symbol")

    @property
    def currency_negative_pattern(self):
        return self._currency_negative_pattern

    @currency_negative_pattern.setter
    def currency_negative_pattern(self, value):
        self._pattern(value, "_currency_negative_pattern", 16)

    @property
    def number_negative_pattern(self):
        return self._number_negative_pattern

    @number_negative_pattern.setter
    def number_negative_pattern(self, value):
        self._pattern(value, "_number_negative_pattern", 4)

    @property
    def percent_positive_pattern(self):
        return self._percent_positive_pattern

    @percent_positive_pattern.setter
    def percent_positive_pattern(self, value):
        self._pattern(value, "_percent_positive_pattern", 3)

    @property
    def percent_negative_pattern(self):
        return self._percent_negative_pattern

    @percent_negative_pattern.setter
    def percent_negative_pattern(self, value):
        self._pattern(value, "_percent_negative_pattern", 11)

    @property
    def negative_infinity_symbol(self):
        return self._negative_infinity_symbol

    @negative_infinity_symbol.setter
    def negative_infinity_symbol(self, value):
        self._null_first(value, "_negative_infinity_symbol")

    @property
    def negative_sign(self):
        return self._negative_sign

    @negative_sign.setter
    def negative_sign(self, value):
        self._null_first(value, "_negative_sign")

    @property
    def number_decimal_digits(self):
        return self._number_decimal_digits

    @number_decimal_digits.setter
    def number_decimal_digits(self, value):
        self._digits(value, "_number_decimal_digits")

    @property
    def number_decimal_separator(self):
        return self._number_decimal_separator

    @number_decimal_separator.setter
    def number_decimal_separator(self, value):
        self._separator(value, "_number_decimal_separator")

    @property
    def number_group_separator(self):
        return self._number_group_separator

    @number_group_separator.setter
    def number_group_separator(self, value):
        self._writable_first(value, "_number_group_separator")

    @property
    def currency_positive_pattern(self):
        return self._currency_positive_pattern

    @currency_positive_pattern.setter
    def currency_positive_pattern(self, value):
        self._pattern(value, "_currency_positive_pattern", 3)

    @property
    def positive_infinity_symbol(self):
        return self._positive_infinity_symbol

    @positive_infinity_symbol.setter
    def positive_infinity_symbol(self, value):
        self._null_first(value, "_positive_infinity_symbol")

    @property
    def positive_sign(self):
        return self._positive_sign

    @positive_sign.setter
    def positive_sign(self, value):
        self._null_first(value, "_positive_sign")

    @property
    def percent_decimal_digits(self):
        return self._percent_decimal_digits

    @percent_decimal_digits.setter
    def percent_decimal_digits(self, value):
        self._digits(value, "_percent_decimal_digits")

    @property
    def percent_decimal_separator(self):
        return self._percent_decimal_separator

    @percent_decimal_separator.setter
    def percent_decimal_separator(self, value):
        self._separator(value, "_percent_decimal_separator")

    @property
    def percent_group_separator(self):
        return self._percent_group_separator

    @percent_group_separator.setter
    def percent_group_separator(self, value):
        self._writable_first(value, "_percent_group_separator")

    @property
    def percent_symbol(self):
        return self._percent_symbol

    @percent_symbol.setter
    def percent_symbol(self, value):
        self._null_first(value, "_percent_symbol")

    @property
    def per_mille_symbol(self):
        return self._per_mille_symbol

    @per_mille_symbol.setter
    def per_mille_symbol(self, value):
        self._null_first(value, "_per_mille_symbol")

    @property
    def native_digits(self):
        return list(self._native_digits)

    @native_digits.setter
    def native_digits(self, value):
        self._verify_writable()
        _check_native_digits(value)
        self._native_digits = tuple(value)

    @property
    def digit_substitution(self):
        return self._digit_substitution

    @digit_substitution.setter
    def digit_substitution(self, value):
        self._verify_writable()
        if value not in (DigitShapes.Context, DigitShapes.None_, DigitShapes.NativeNational):
            raise ArgumentException(DIGIT_SUBSTITUTION, "value")
        self._digit_substitution = DigitShapes(value)
