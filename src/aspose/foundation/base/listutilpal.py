from functools import cmp_to_key
from typing import TypeVar

from dotnet.globalization import CultureInfo

T = TypeVar("T")


def ensure_capacity(list: list[T], capacity: int) -> None:
    # C# raises the list's capacity when it is below `capacity`. A Python list
    # has no capacity to raise, so nothing changes here. C# still reads
    # list.Capacity first, which throws for null; len() throws the same way.
    len(list)


def sort(strings: list[str]) -> None:
    # Sort() with no comparer uses Comparer<string>.Default, which is
    # String.CompareTo: null sorts first and the other strings compare under
    # the current culture, not by code point.
    compare_info = CultureInfo.current_culture.compare_info

    def compare(a, b) -> int:
        if a is None:
            return 0 if b is None else -1
        if b is None:
            return 1
        return compare_info.compare(a, b)

    strings.sort(key=cmp_to_key(compare))