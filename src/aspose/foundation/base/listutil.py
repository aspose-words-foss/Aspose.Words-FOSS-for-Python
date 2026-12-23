from __future__ import annotations

import math
from typing import TypeVar, overload

from aspose.foundation.base import listutilpal

T = TypeVar("T")
TD = TypeVar("TD")
TS = TypeVar("TS")


@overload
def add_range(destination: list[T], source: list[T], /) -> None: ...
@overload
def add_range(destination: list[TD], source: list[TS], /) -> None: ...
def add_range(destination: list[T] | list[TD], source: list[T] | list[TS], /) -> None:
    destination.extend(source)


def check_are_equals(arg1: list[T], arg2: list[T]) -> bool:
    if len(arg1) != len(arg2):
        return False
    for a, b in zip(arg1, arg2):
        if a is b:
            continue
        if a is None or b is None:
            return False
        if bool(a == b):
            continue
        # double.Equals: a NaN equals a NaN
        if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b):
            continue
        return False
    return True


def ensure_capacity(list: list[T], capacity: int) -> None:
    listutilpal.ensure_capacity(list, capacity)


def repeat(value: T, count: int) -> list[T]:
    return [value] * count


def reverse(collection: list[T]) -> list[T]:
    result = list(collection)
    result.reverse()
    return result


def sort(strings: list[str]) -> None:
    listutilpal.sort(strings)