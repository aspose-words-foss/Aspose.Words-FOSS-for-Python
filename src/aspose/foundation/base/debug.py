from __future__ import annotations

from typing import overload

import traceback

from dotnet.exceptions import InvalidOperationException


__is_break_on_assert: bool = False
__is_throw_on_assert: bool = False
# Debug.Listeners: a plain list of listeners, [] at first.
__listeners: list = []


@overload
def assert_(condition: bool, /) -> None: ...
@overload
def assert_(condition: bool, message: str, /) -> None: ...
@overload
def assert_(condition: bool, message: str, detailMessage: str, /) -> None: ...
def assert_(condition: bool, message: str = ..., detailMessage: str = ..., /) -> None:
    if not condition and __is_throw_on_assert and not __is_break_on_assert:
        raise InvalidOperationException("".join(traceback.format_stack()))


@overload
def assert_calling_class(type: type, /) -> None: ...
@overload
def assert_calling_class(typeName: str, /) -> None: ...
def assert_calling_class(type: type | str, /) -> None:
    pass


def break_on_assert(value: bool) -> None:
    global __is_break_on_assert
    __is_break_on_assert = value


@overload
def fail(message: str, /) -> None: ...
@overload
def fail(message: str, detailMessage: str, /) -> None: ...
def fail(message: str, detailMessage: str = ..., /) -> None:
    assert_(False, message, detailMessage)


def indent() -> None:
    pass


def listeners() -> list:
    return __listeners


def set_test_defaults() -> None:
    throw_on_assert(True)


def show_dialog_on_assert(value: bool) -> None:
    pass


def throw_on_assert(value: bool) -> None:
    global __is_throw_on_assert
    __is_throw_on_assert = value


def unindent() -> None:
    pass


@overload
def write(message: str, /) -> None: ...
@overload
def write(value: object, /) -> None: ...
@overload
def write(message: str, category: str, /) -> None: ...
@overload
def write(value: object, category: str, /) -> None: ...
def write(message: str | object, category: str = ..., /) -> None:
    pass


@overload
def write_if(condition: bool, message: str, /) -> None: ...
@overload
def write_if(condition: bool, value: object, /) -> None: ...
@overload
def write_if(condition: bool, message: str, category: str, /) -> None: ...
@overload
def write_if(condition: bool, value: object, category: str, /) -> None: ...
def write_if(condition: bool, message: str | object, category: str = ..., /) -> None:
    pass


@overload
def write_line(message: str, /) -> None: ...
@overload
def write_line(value: object, /) -> None: ...
@overload
def write_line(message: str, category: str, /) -> None: ...
def write_line(message: str | object, category: str = ..., /) -> None:
    pass


def write_line_if(condition: bool, message: str) -> None:
    pass