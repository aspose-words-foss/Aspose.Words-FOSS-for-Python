from typing import overload

from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions


def has(value: NumberFormattingOptions, flag: NumberFormattingOptions) -> bool:
    return (value & flag) == flag


def has_default(value: NumberFormattingOptions) -> bool:
    return has(value, NumberFormattingOptions.Default)


def has_format_is_in_invariant_culture(value: NumberFormattingOptions) -> bool:
    return has(value, NumberFormattingOptions.FormatIsInInvariantCulture)


def has_ignore_unmatched_digit_placeholder(value: NumberFormattingOptions) -> bool:
    return has(value, NumberFormattingOptions.IgnoreUnmatchedDigitPlaceholder)


def has_is_multiply_percent(value: NumberFormattingOptions) -> bool:
    return has(value, NumberFormattingOptions.IsMultiplyPercent)


def has_legacy_number_format(value: NumberFormattingOptions) -> bool:
    return has(value, NumberFormattingOptions.LegacyNumberFormat)


@overload
def with_default(value: NumberFormattingOptions, /) -> NumberFormattingOptions: ...
@overload
def with_default(value: NumberFormattingOptions, condition: bool, /) -> NumberFormattingOptions: ...
def with_default(value: NumberFormattingOptions, condition: bool = ..., /) -> NumberFormattingOptions:
    if condition is ...:
        condition = True
    return with_flag(value, NumberFormattingOptions.Default, condition)


def with_flag(value: NumberFormattingOptions, flag: NumberFormattingOptions, condition: bool) -> NumberFormattingOptions:
    return (value | flag) if condition else value


@overload
def with_format_is_in_invariant_culture(value: NumberFormattingOptions, /) -> NumberFormattingOptions: ...
@overload
def with_format_is_in_invariant_culture(value: NumberFormattingOptions, condition: bool, /) -> NumberFormattingOptions: ...
def with_format_is_in_invariant_culture(value: NumberFormattingOptions, condition: bool = ..., /) -> NumberFormattingOptions:
    if condition is ...:
        condition = True
    return with_flag(value, NumberFormattingOptions.FormatIsInInvariantCulture, condition)


@overload
def with_ignore_unmatched_digit_placeholder(value: NumberFormattingOptions, /) -> NumberFormattingOptions: ...
@overload
def with_ignore_unmatched_digit_placeholder(value: NumberFormattingOptions, condition: bool, /) -> NumberFormattingOptions: ...
def with_ignore_unmatched_digit_placeholder(value: NumberFormattingOptions, condition: bool = ..., /) -> NumberFormattingOptions:
    if condition is ...:
        condition = True
    return with_flag(value, NumberFormattingOptions.IgnoreUnmatchedDigitPlaceholder, condition)


@overload
def with_is_multiply_percent(value: NumberFormattingOptions, /) -> NumberFormattingOptions: ...
@overload
def with_is_multiply_percent(value: NumberFormattingOptions, condition: bool, /) -> NumberFormattingOptions: ...
def with_is_multiply_percent(value: NumberFormattingOptions, condition: bool = ..., /) -> NumberFormattingOptions:
    if condition is ...:
        condition = True
    return with_flag(value, NumberFormattingOptions.IsMultiplyPercent, condition)


@overload
def with_legacy_number_format(value: NumberFormattingOptions, /) -> NumberFormattingOptions: ...
@overload
def with_legacy_number_format(value: NumberFormattingOptions, condition: bool, /) -> NumberFormattingOptions: ...
def with_legacy_number_format(value: NumberFormattingOptions, condition: bool = ..., /) -> NumberFormattingOptions:
    if condition is ...:
        condition = True
    return with_flag(value, NumberFormattingOptions.LegacyNumberFormat, condition)