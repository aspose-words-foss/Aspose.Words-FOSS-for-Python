"""Static helpers of the C# class StringUtilPal, as module-level functions."""

from dotnet.globalization import CharUnicodeInfo, CompareOptions, CultureInfo, UnicodeCategory


def compare_string_sort(a: str, b: str) -> int:
    # The current culture's CompareInfo, as CultureInfo.CurrentCulture.CompareInfo gives it.
    compare_info = CultureInfo.current_culture.compare_info
    return compare_info.compare(a, b, CompareOptions.StringSort)


def is_private_use_category(c: str) -> bool:
    return CharUnicodeInfo.get_unicode_category(c) == UnicodeCategory.PrivateUse


def pad_right(s: str, totalWidth: int, paddingChar: str) -> str:
    # .NET raises ArgumentOutOfRangeException for a negative width. This module
    # imports no exception class, so ValueError carries the same .NET 10 text.
    if totalWidth < 0:
        raise ValueError(
            f"totalWidth ('{totalWidth}') must be a non-negative value. "
            "(Parameter 'totalWidth')\n"
            f"Actual value was {totalWidth}."
        )
    # The width counts UTF-16 code units, in which a character outside the BMP is two.
    units = len(s.encode("utf-16-le", "surrogatepass")) // 2
    count = totalWidth - units
    if count <= 0:
        return s
    return s + paddingChar * count