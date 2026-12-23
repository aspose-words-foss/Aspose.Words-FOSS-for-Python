from __future__ import annotations

from typing import TypeVar, overload

from dotnet.collections import SortedList
from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric

TKey = TypeVar("TKey")
TValue = TypeVar("TValue")


@overload
def get_value_or_default(dictionary: dict[TKey, TValue], key: TKey, defaultValue: TValue, /) -> TValue: ...
@overload
def get_value_or_default(dictionary: SortedList[TKey, TValue], key: TKey, defaultValue: TValue, /) -> TValue: ...
@overload
def get_value_or_default(dictionary: SortedStringListGeneric[TValue], key: str, defaultValue: TValue, /) -> TValue: ...
def get_value_or_default(dictionary: dict[TKey, TValue] | SortedList[TKey, TValue] | SortedStringListGeneric[TValue], key: TKey | str, defaultValue: TValue, /) -> TValue:
    if key in dictionary:
        return dictionary[key]
    return defaultValue


@overload
def get_value_or_null(dictionary: dict[TKey, TValue], key: TKey, /) -> TValue: ...
@overload
def get_value_or_null(dictionary: SortedList[TKey, TValue], key: TKey, /) -> TValue: ...
@overload
def get_value_or_null(dictionary: SortedStringListGeneric[TValue], key: str, /) -> TValue: ...
def get_value_or_null(dictionary: dict[TKey, TValue] | SortedList[TKey, TValue] | SortedStringListGeneric[TValue], key: TKey | str, /) -> TValue:
    if key in dictionary:
        return dictionary[key]
    return None