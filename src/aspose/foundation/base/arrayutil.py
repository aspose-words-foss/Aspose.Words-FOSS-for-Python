from __future__ import annotations

import uuid
from typing import TypeVar, overload

from aspose.foundation.base import stringutil
from dotnet.encoding import StringBuilder
from dotnet.exceptions import InvalidOperationException

T = TypeVar("T")

EmptyByteArray: list[int] = []
EmptyStringArray: list[str] = []
EmptyObjectArray: list[object] = []
__exception_array_lengths: str = "Array lengths are different: {0} and {1}."
__exception_array_values: str = "Array values are different at position 0x{0:X2}, 0x{1:X2}, 0x{2:X2}."


def array_to_string(data: list[int], start: int, count: int) -> str:
    builder = StringBuilder()
    while count > 0:
        value = data[start]
        c = chr(value)
        code_point = value
        if code_point <= 0x9F and (code_point >> 5) == 0:
            c = '.'
        elif value > 127:
            c = chr((value + 1040 - 128) & 0xFFFF)
        builder.append(c)
        start += 1
        count -= 1
    return builder.to_string()


def array_to_string_combined(data: list[int], start: int, count: int) -> str:
    builder = StringBuilder()
    count -= start
    length = 16
    i = start
    while i < count:
        if i + length > count:
            length = count - i
        builder.append(dump_array(data, i, length)).append(" | ").append(array_to_string(data, i, length)).append('\n')
        i += 16
    return builder.to_string()


@overload
def binary_search(array: list[int], index: int, length: int, value: int, /) -> int: ...
@overload
def binary_search(array: list[float], index: int, length: int, value: float, /) -> int: ...
@overload
def binary_search(array: list[str], index: int, length: int, value: str, /) -> int: ...
@overload
def binary_search(array: list[str], value: str, /) -> int: ...
def binary_search(array: list[int] | list[float] | list[str], index: int | str, length: int = ..., value: int | float | str = ..., /) -> int:
    if length is ... and value is ...:
        search_value = index
        start, count = 0, len(array)
    else:
        search_value = value
        start, count = index, length
    lo = start
    hi = start + count - 1
    use_string = isinstance(search_value, str)
    while lo <= hi:
        median = (lo + hi) >> 1
        v = array[median]
        if use_string:
            compare = stringutil.compare_string_sort(v, search_value)
            if compare == 0:
                return median
            if compare < 0:
                lo = median + 1
            else:
                hi = median - 1
        else:
            if v == search_value:
                return median
            if v < search_value:
                lo = median + 1
            else:
                hi = median - 1
    return ~lo


def binary_search_leftmost(array: list[int], index: int, length: int, value: int) -> int:
    lo = index
    hi = index + length
    while lo < hi:
        median = (lo + hi) >> 1
        v = array[median]
        if v < value:
            lo = median + 1
        else:
            hi = median
    return lo if (lo < len(array) and array[lo] == value) else ~lo


@overload
def check_arrays_equal(array1: list[str], array2: list[str], /) -> None: ...
@overload
def check_arrays_equal(array1: list[int], array2: list[int], /) -> None: ...
@overload
def check_arrays_equal(array1: list[float], array2: list[float], delta: float, /) -> None: ...
def check_arrays_equal(array1: list[str] | list[int] | list[float], array2: list[str] | list[int] | list[float], delta: float = ..., /) -> None:
    hex2 = lambda v: format(v & 0xFFFFFFFFFFFFFFFF, '02X') if isinstance(v, int) else str(v)
    min_length = min(len(array1), len(array2))
    if delta is ...:
        for i in range(min_length):
            if array1[i] != array2[i]:
                raise InvalidOperationException(
                    f"Array values are different at position 0x{i:02X}, 0x{hex2(array1[i])}, 0x{hex2(array2[i])}.")
    else:
        for i in range(min_length):
            if (array1[i] - array2[i]) > delta:
                raise InvalidOperationException(
                    f"Array values are different at position {i}: {array1[i]} vs. {array2[i]} with delta {delta}.")
    if len(array1) != len(array2):
        raise InvalidOperationException(__exception_array_lengths.format(len(array1), len(array2)))


def compare_bytes(array1: list[int], array2: list[int], length: int) -> bool:
    if len(array1) < length or len(array2) < length:
        return False
    for i in range(length):
        if array1[i] != array2[i]:
            return False
    return True


@overload
def concat(first: list[T], second: list[T], result: list[T], /) -> list[T]: ...
@overload
def concat(first: list[int], second: list[int], /) -> list[int]: ...
def concat(first: list[T] | list[int], second: list[T] | list[int], result: list[T] = ..., /) -> list[T] | list[int]:
    if first is None:
        return second
    if second is None:
        return first
    if result is ...:
        return list(first) + list(second)
    if len(result) == len(first) + len(second):
        for i in range(len(first)):
            result[i] = first[i]
        for i in range(len(second)):
            result[len(first) + i] = second[i]
        return result
    return None


def concat_length(first: list[T], second: list[T]) -> int:
    if second is None and first is None:
        return 0
    if first is None:
        return len(second)
    if second is None:
        return len(first)
    return len(first) + len(second)


@overload
def contains(array: list[str], value: str, /) -> bool: ...
@overload
def contains(array: list[int], value: int, /) -> bool: ...
@overload
def contains(source: list[int], target: list[int], /) -> bool: ...
def contains(array: list[str] | list[int], value: str | int | list[int], /) -> bool:
    if isinstance(value, list):
        source = array
        target = value
        if source is None or target is None:
            return False
        first = target[0]
        src_length = len(source)
        target_length = len(target)
        if target_length > src_length:
            return False
        for i in range(src_length):
            if source[i] != first:
                continue
            j = i + 1
            end = j + target_length - 1
            if end > src_length:
                return False
            k = 1
            while j < end:
                if source[j] != target[k]:
                    return False
                j += 1
                k += 1
            return True
        return False
    if value is None:
        for item in array:
            if item is None:
                return True
        return False
    for item in array:
        if value == item:
            return True
    return False


def copy(srcArray: list[int], srcIndex: int, length: int, dstArray: list[int], dstIndex: int) -> int:
    if length < 1:
        return 0
    if (srcIndex < 0) or (srcIndex >= len(srcArray)):
        return 0
    if (dstIndex < 0) or (dstIndex >= len(dstArray)):
        return 0
    max_length = min(length, len(srcArray) - srcIndex)
    max_length = min(max_length, len(dstArray) - dstIndex)
    for i in range(max_length):
        dstArray[dstIndex + i] = srcArray[srcIndex + i]
    return max_length


@overload
def dump_array(data: list[int], /) -> str: ...
@overload
def dump_array(data: list[int], start: int, count: int, /) -> str: ...
@overload
def dump_array(data: list[float], /) -> str: ...
def dump_array(data: list[int] | list[float], start: int = ..., count: int = ..., /) -> str:
    if start is ...:
        if data is None:
            return "Null"
        if any(isinstance(v, float) for v in data):
            builder = StringBuilder(len(data) * 10)
            builder.append('[')
            first = True
            for f in data:
                if not first:
                    builder.append(", ")
                else:
                    first = False
                builder.append(f)
            builder.append(']')
            return builder.to_string()
        return dump_array(data, 0, len(data))
    if data is None:
        return "Null"
    builder = StringBuilder()
    while count > 0:
        builder.append(format(data[start], '02X') + " ")
        start += 1
        count -= 1
    return builder.to_string()


def find_char_in_array(chars: list[str], sample: str) -> bool:
    for c in chars:
        if sample == c:
            return True
    return False


def guid_to_byte_array(guid: str) -> list[int]:
    return list(uuid.UUID(guid).bytes)


@overload
def has_data(byteArray: list[int], /) -> bool: ...
@overload
def has_data(stringArray: list[str], /) -> bool: ...
def has_data(byteArray: list[int] | list[str], /) -> bool:
    return (byteArray is not None) and (len(byteArray) > 0)


@overload
def index_of(source: list[int], subarray: list[int], /) -> int: ...
@overload
def index_of(source: list[int], subarray: list[int], sourceStartIndex: int, /) -> int: ...
@overload
def index_of(source: list[int], subarray: list[int], sourceStartIndex: int, sourceEndIndex: int, /) -> int: ...
def index_of(source: list[int], subarray: list[int], sourceStartIndex: int = ..., sourceEndIndex: int = ..., /) -> int:
    start = 0 if sourceStartIndex is ... else sourceStartIndex
    end = len(source) if sourceEndIndex is ... else sourceEndIndex
    end_index = min(len(source) - len(subarray) + 1, end)
    for i in range(start, end_index):
        if source[i] == subarray[0]:
            found = True
            for j in range(1, len(subarray)):
                if source[i + j] != subarray[j]:
                    found = False
                    break
            if found:
                return i
    return -1


def index_of_ignore_case(array: list[str], value: str) -> int:
    for i in range(len(array)):
        if stringutil.equals_ignore_case(array[i], value):
            return i
    return -1


@overload
def is_array_equal(array1: list[str], array2: list[str], /) -> bool: ...
@overload
def is_array_equal(array1: list[int], array2: list[int], /) -> bool: ...
@overload
def is_array_equal(array1: list[float], array2: list[float], /) -> bool: ...
@overload
def is_array_equal(array1: list[object], array2: list[object], /) -> bool: ...
@overload
def is_array_equal(array1: list[T], array2: list[T], /) -> bool: ...
def is_array_equal(array1: list[str] | list[int] | list[float] | list[object] | list[T], array2: list[str] | list[int] | list[float] | list[object] | list[T], /) -> bool:
    if array1 is array2:
        return True
    if array1 is None or array2 is None:
        return False
    if len(array1) != len(array2):
        return False
    for i in range(len(array1)):
        if array1[i] != array2[i]:
            return False
    return True


def print_array_diff(array1: list[int], array2: list[int]) -> None:
    if len(array1) != len(array2):
        raise InvalidOperationException(__exception_array_lengths.format(len(array1), len(array2)))
    for i in range(len(array1)):
        if array1[i] != array2[i]:
            pass


def resize_array(srcArray: list[int], length: int) -> list[int]:
    dst_array = [0] * length
    if length > len(srcArray):
        length = len(srcArray)
    for i in range(length):
        dst_array[i] = srcArray[i]
    return dst_array


def set_bytes(array: list[int], value: int, offset: int, length: int) -> None:
    for i in range(length):
        array[i + offset] = value


def string_array_to_string(stringArray: list[str]) -> str:
    if has_data(stringArray):
        return "".join('' if s is None else s for s in stringArray)
    return ""


def write_u_int_32_to_byte_array(value: int, bytes: list[int], offset: int) -> None:
    for i in range(4):
        bytes[offset + i] = value & 0xFF
        value >>= 8