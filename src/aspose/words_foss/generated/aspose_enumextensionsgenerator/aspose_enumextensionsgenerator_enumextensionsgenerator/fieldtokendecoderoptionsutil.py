from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
else:
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')


def has(value: FieldTokenDecoderOptions, flag: FieldTokenDecoderOptions) -> bool:
    return (value & flag) == flag


def has_all(value: FieldTokenDecoderOptions) -> bool:
    return has(value, FieldTokenDecoderOptions.All)


def has_escape_chars(value: FieldTokenDecoderOptions) -> bool:
    return has(value, FieldTokenDecoderOptions.EscapeChars)


def has_none(value: FieldTokenDecoderOptions) -> bool:
    return has(value, FieldTokenDecoderOptions.None_)


def has_preserve_symbolic_quotes(value: FieldTokenDecoderOptions) -> bool:
    return has(value, FieldTokenDecoderOptions.PreserveSymbolicQuotes)


def has_trim_double_quotes(value: FieldTokenDecoderOptions) -> bool:
    return has(value, FieldTokenDecoderOptions.TrimDoubleQuotes)


@overload
def with_all(value: FieldTokenDecoderOptions, /) -> FieldTokenDecoderOptions: ...
@overload
def with_all(value: FieldTokenDecoderOptions, condition: bool, /) -> FieldTokenDecoderOptions: ...
def with_all(value: FieldTokenDecoderOptions, condition: bool = ..., /) -> FieldTokenDecoderOptions:
    if condition is ...:
        condition = True
    return with_flag(value, FieldTokenDecoderOptions.All, condition)


@overload
def with_escape_chars(value: FieldTokenDecoderOptions, /) -> FieldTokenDecoderOptions: ...
@overload
def with_escape_chars(value: FieldTokenDecoderOptions, condition: bool, /) -> FieldTokenDecoderOptions: ...
def with_escape_chars(value: FieldTokenDecoderOptions, condition: bool = ..., /) -> FieldTokenDecoderOptions:
    if condition is ...:
        condition = True
    return with_flag(value, FieldTokenDecoderOptions.EscapeChars, condition)


def with_flag(value: FieldTokenDecoderOptions, flag: FieldTokenDecoderOptions, condition: bool) -> FieldTokenDecoderOptions:
    return value | flag if condition else value


@overload
def with_none(value: FieldTokenDecoderOptions, /) -> FieldTokenDecoderOptions: ...
@overload
def with_none(value: FieldTokenDecoderOptions, condition: bool, /) -> FieldTokenDecoderOptions: ...
def with_none(value: FieldTokenDecoderOptions, condition: bool = ..., /) -> FieldTokenDecoderOptions:
    if condition is ...:
        condition = True
    return with_flag(value, FieldTokenDecoderOptions.None_, condition)


@overload
def with_preserve_symbolic_quotes(value: FieldTokenDecoderOptions, /) -> FieldTokenDecoderOptions: ...
@overload
def with_preserve_symbolic_quotes(value: FieldTokenDecoderOptions, condition: bool, /) -> FieldTokenDecoderOptions: ...
def with_preserve_symbolic_quotes(value: FieldTokenDecoderOptions, condition: bool = ..., /) -> FieldTokenDecoderOptions:
    if condition is ...:
        condition = True
    return with_flag(value, FieldTokenDecoderOptions.PreserveSymbolicQuotes, condition)


@overload
def with_trim_double_quotes(value: FieldTokenDecoderOptions, /) -> FieldTokenDecoderOptions: ...
@overload
def with_trim_double_quotes(value: FieldTokenDecoderOptions, condition: bool, /) -> FieldTokenDecoderOptions: ...
def with_trim_double_quotes(value: FieldTokenDecoderOptions, condition: bool = ..., /) -> FieldTokenDecoderOptions:
    if condition is ...:
        condition = True
    return with_flag(value, FieldTokenDecoderOptions.TrimDoubleQuotes, condition)