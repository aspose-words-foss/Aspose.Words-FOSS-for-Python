from __future__ import annotations
import os


from dotnet.encoding import _values
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import OutOfMemoryException
    from dotnet.encoding import _checks
    from dotnet.encoding._text import text_of
    from dotnet.encoding._text import unit_text
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    OutOfMemoryException = _lazy_import(globals(), 'OutOfMemoryException', 'dotnet.exceptions', 'OutOfMemoryException')
    _checks = _lazy_import(globals(), '_checks', 'dotnet.encoding', '_checks')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    unit_text = _lazy_import(globals(), 'unit_text', 'dotnet.encoding._text', 'unit_text')

DEFAULT_CAPACITY = 16
MAX_CHUNK_SIZE = 8000
INDEX_LIMIT = 1_000_000
WIDTH_LIMIT = 1_000_000
NEW_LINE = os.linesep
GAP = "\0"

INDEX_LENGTH = "Index and length must refer to a location within the string."
CAPACITY = "Capacity exceeds maximum capacity."
SMALL_CAPACITY = "capacity was less than the current size."
START_LARGER = "startIndex cannot be larger than length of string."
LESS_OR_EQUAL = "Index was out of range. Must be non-negative and less than or equal to the size of the collection."
LESS = "Index was out of range. Must be non-negative and less than the size of the collection."
LENGTH_OVER_CAPACITY = "The length cannot be greater than the capacity."
OFFSET_OUT = ("Either offset did not refer to a position in the string, or there is an insufficient length of "
              "destination character array.")
LONGER_THAN_SOURCE = "Source string was not long enough. Check sourceIndex and count."
EMPTY_STRING = "The value cannot be an empty string."
FORMAT_AT = "Input string was not in a correct format. Failure to parse near offset {0}. {1}"
CLOSING_BRACE = "Unexpected closing brace without a corresponding opening brace."
ASCII_DIGIT = "Expected an ASCII digit."
UNCLOSED = "Format item ends prematurely."
FORMAT_INDEX = "Index (zero based) must be greater than or equal to zero and less than the size of the argument list."
NOT_A_CHAR = "A char is one UTF-16 code unit."


def _units(value):
    if isinstance(value, str):
        return unit_text(value)
    return unit_text("".join(value))


def _negative(param, value):
    return _checks.negative(param, value, False)


def _bad_format(pos, reason):
    return FormatException(FORMAT_AT.format(pos, reason))


def _char(value):
    units = unit_text(value)
    if len(units) != 1:
        raise TypeError(NOT_A_CHAR)
    return units


def _provider(value):
    return value is not None and not isinstance(value, str) and callable(getattr(value, "get_format", None))


class _Chunk:

    __slots__ = ("_chars", "_size", "_offset", "_previous")

    def __init__(self, chars, size, offset, previous):
        self._chars = chars
        self._size = size
        self._offset = offset
        self._previous = previous


class StringBuilder:

    dotnet_name = "System.Text.StringBuilder"

    def __init__(self, *args):
        self._previous = None
        self._offset = 0
        self._max_capacity = _checks.INT_MAX
        if not args:
            self._chars = []
            self._size = DEFAULT_CAPACITY
        elif len(args) == 1 and isinstance(args[0], int) and not isinstance(args[0], bool):
            self._with_capacity(args[0], _checks.INT_MAX)
        elif len(args) == 1:
            self._with_value(args[0], 0, None, DEFAULT_CAPACITY)
        elif len(args) == 2 and isinstance(args[0], int) and not isinstance(args[0], bool):
            self._with_capacity(*args)
        elif len(args) == 2:
            self._with_value(args[0], 0, None, args[1])
        elif len(args) == 4:
            self._with_value(*args)
        else:
            raise TypeError(f"StringBuilder takes 0, 1, 2 or 4 arguments, not {len(args)}")

    def _with_value(self, value, start_index, length, capacity):
        units = unit_text(value or "")
        if length is None:
            length = len(units)
        if capacity < 0:
            raise _negative("capacity", capacity)
        if length < 0:
            raise _negative("length", length)
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if start_index > len(units) - length:
            raise ArgumentOutOfRangeException("length", INDEX_LENGTH)
        if capacity == 0:
            capacity = DEFAULT_CAPACITY
        self._size = max(capacity, length)
        self._chars = list(units[start_index:start_index + length])

    def _with_capacity(self, capacity, max_capacity):
        if capacity > max_capacity:
            raise ArgumentOutOfRangeException("capacity", CAPACITY)
        if max_capacity <= 0:
            raise ArgumentOutOfRangeException(
                "maxCapacity", max_capacity, f"maxCapacity ('{max_capacity}') must be a non-negative and non-zero value.")
        if capacity < 0:
            raise _negative("capacity", capacity)
        if capacity == 0:
            capacity = min(DEFAULT_CAPACITY, max_capacity)
        self._max_capacity = max_capacity
        self._chars = []
        self._size = capacity

    @property
    def length(self):
        return self._offset + len(self._chars)

    @length.setter
    def length(self, value):
        if value < 0:
            raise _negative("value", value)
        if value > self._max_capacity:
            raise ArgumentOutOfRangeException("value", SMALL_CAPACITY)
        if value == 0 and self._previous is None:
            self._chars.clear()
            self._offset = 0
            return
        delta = value - self.length
        if delta > 0:
            self._append_repeat(GAP, delta)
            return
        chunk = self._find_chunk_for_index(value)
        if chunk is not self:
            preserved = min(self.capacity, max(self.length * 6 // 5, self._size))
            new_size = preserved - chunk._offset
            if new_size > chunk._size:
                self._chars = chunk._chars[:]
                self._size = new_size
            else:
                self._chars = chunk._chars
                self._size = chunk._size
            self._previous = chunk._previous
            self._offset = chunk._offset
        del self._chars[value - chunk._offset:]

    @property
    def capacity(self):
        return self._size + self._offset

    @capacity.setter
    def capacity(self, value):
        if value < 0:
            raise _negative("value", value)
        if value > self._max_capacity:
            raise ArgumentOutOfRangeException("value", CAPACITY)
        if value < self.length:
            raise ArgumentOutOfRangeException("value", SMALL_CAPACITY)
        if self.capacity != value:
            self._size = value - self._offset

    @property
    def max_capacity(self):
        return self._max_capacity

    def ensure_capacity(self, capacity):
        if capacity < 0:
            raise _negative("capacity", capacity)
        if self.capacity < capacity:
            self.capacity = capacity
        return self.capacity

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        chunk = self
        while True:
            in_block = index - chunk._offset
            if in_block >= 0:
                if in_block >= len(chunk._chars):
                    raise IndexOutOfRangeException()
                return chunk._chars[in_block]
            chunk = chunk._previous
            if chunk is None:
                raise IndexOutOfRangeException()

    def __setitem__(self, index, value):
        unit = _char(value)
        chunk = self
        while True:
            in_block = index - chunk._offset
            if in_block >= 0:
                if in_block >= len(chunk._chars):
                    raise ArgumentOutOfRangeException("index", LESS)
                chunk._chars[in_block] = unit
                return
            chunk = chunk._previous
            if chunk is None:
                raise ArgumentOutOfRangeException("index", LESS)

    def to_string(self, start_index=None, length=None):
        if start_index is None and length is None:
            return text_of(self._all_units())
        current = self.length
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if start_index > current:
            raise ArgumentOutOfRangeException("startIndex", START_LARGER)
        if length < 0:
            raise _negative("length", length)
        if start_index > current - length:
            raise ArgumentOutOfRangeException("length", INDEX_LENGTH)
        return text_of("".join(self._copy_units(start_index, length)))

    def __str__(self):
        return self.to_string()

    def equals(self, other):
        if not isinstance(other, StringBuilder):
            return False
        if self.length != other.length:
            return False
        return other is self or self._all_units() == other._all_units()

    def __eq__(self, other):
        if not isinstance(other, StringBuilder):
            return NotImplemented
        return self.equals(other)

    __hash__ = object.__hash__

    def clear(self):
        self.length = 0
        return self

    def append(self, value, *args):
        if not args:
            return self._append_value(value)
        if len(args) == 1:
            return self._append_repeat(_char(value), args[0])
        if len(args) != 2:
            raise TypeError(f"append takes 1, 2 or 3 arguments, not {len(args) + 1}")
        start_index, count = args
        if isinstance(value, StringBuilder):
            return self._append_builder_range(value, start_index, count)
        if value is None or isinstance(value, str):
            return self._append_string_range(value, start_index, count)
        return self._append_chars_range(value, start_index, count)

    def append_line(self, value=None):
        if isinstance(value, str):
            self._append_units(unit_text(value))
        elif value is not None:
            self._append_value(value)
        self._append_units(NEW_LINE)
        return self

    def append_format(self, *args):
        if args and (_provider(args[0]) or args[0] is None and len(args) > 1 and isinstance(args[1], str)):
            provider, args = args[0], args[1:]
        else:
            provider = None
        if not args:
            raise ArgumentNullException("format")
        format, values = args[0], args[1:]
        if len(values) == 1 and isinstance(values[0], (list, tuple)):
            values = tuple(values[0])
        return self._append_format(provider, format, values)

    def insert(self, index, value, *args):
        if not args:
            return self._insert_value(index, value)
        if len(args) == 1:
            return self._insert_span(index, "" if value is None else _units(value), args[0])
        if len(args) != 2:
            raise TypeError(f"insert takes 2, 3 or 4 arguments, not {len(args) + 2}")
        return self._insert_chars_range(index, value, *args)

    def remove(self, start_index, length):
        if length < 0:
            raise _negative("length", length)
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if length > self.length - start_index:
            raise ArgumentOutOfRangeException("length", LESS_OR_EQUAL)
        if self.length == length and start_index == 0:
            self.length = 0
            return self
        if length > 0:
            self._remove(start_index, length)
        return self

    def replace(self, old_value, new_value, start_index=None, count=None):
        ranged = start_index is not None or count is not None
        if not ranged:
            start_index, count = 0, self.length
        old = None if old_value is None else unit_text(old_value)
        new = "" if new_value is None else unit_text(new_value)
        if old is not None and len(old) == 1 and len(new) == 1:
            return self._replace_char(old, new, start_index, count)
        if old is None:
            raise ArgumentNullException("oldValue")
        if not old:
            raise ArgumentException(EMPTY_STRING, "oldValue")
        return self._replace_string(old, new, start_index, count)

    def copy_to(self, source_index, destination, destination_index, count):
        if destination is None:
            raise ArgumentNullException("destination")
        if destination_index < 0:
            raise _negative("destinationIndex", destination_index)
        if destination_index > len(destination) - count:
            raise ArgumentException(OFFSET_OUT)
        if destination_index > len(destination):
            raise ArgumentOutOfRangeException()
        if count < 0:
            raise _negative("count", count)
        if not 0 <= source_index <= self.length:
            raise ArgumentOutOfRangeException("sourceIndex", LESS_OR_EQUAL)
        if source_index > self.length - count:
            raise ArgumentException(LONGER_THAN_SOURCE)
        destination[destination_index:destination_index + count] = self._copy_units(source_index, count)

    def _all_units(self):
        pieces = []
        chunk = self
        while chunk is not None:
            pieces.append("".join(chunk._chars))
            chunk = chunk._previous
        pieces.reverse()
        return "".join(pieces)

    def _copy_units(self, source_index, count):
        result = [GAP] * count
        source_end = source_index + count
        position = count
        chunk = self
        while count > 0:
            chunk_end = source_end - chunk._offset
            if chunk_end >= 0:
                chunk_end = min(chunk_end, len(chunk._chars))
                chunk_count = count
                chunk_start = chunk_end - count
                if chunk_start < 0:
                    chunk_count += chunk_start
                    chunk_start = 0
                position -= chunk_count
                count -= chunk_count
                result[position:position + chunk_count] = chunk._chars[chunk_start:chunk_start + chunk_count]
            chunk = chunk._previous
        return result

    def _append_value(self, value):
        if value is None:
            return self
        if isinstance(value, str):
            units = unit_text(value)
            if len(units) == 1:
                return self._append_char(units)
            self._append_units(units)
            return self
        if isinstance(value, StringBuilder):
            if value.length != 0:
                self._append_core(value, 0, value.length)
            return self
        if isinstance(value, (list, tuple)):
            self._append_units(_units(value))
            return self
        self._append_units(unit_text(_values.text(value)))
        return self

    def _append_char(self, unit):
        if self._size > len(self._chars):
            self._chars.append(unit)
        else:
            self._expand_by_a_block(1)
            self._chars.append(unit)
        return self

    def _append_repeat(self, unit, repeat_count):
        if repeat_count < 0:
            raise _negative("repeatCount", repeat_count)
        if repeat_count == 0:
            return self
        if len(self._chars) + repeat_count <= self._size:
            self._chars.extend(unit * repeat_count)
            return self
        if repeat_count + self.length > self._max_capacity:
            raise ArgumentOutOfRangeException("repeatCount", LENGTH_OVER_CAPACITY)
        first = self._size - len(self._chars)
        if first > 0:
            self._chars.extend(unit * first)
        rest = repeat_count - first
        self._expand_by_a_block(rest)
        self._chars.extend(unit * rest)
        return self

    def _append_units(self, units):
        count = len(units)
        if count == 0:
            return
        if len(self._chars) + count <= self._size:
            self._chars.extend(units)
            return
        if self.length + count > self._max_capacity:
            raise ArgumentOutOfRangeException("valueCount", LENGTH_OVER_CAPACITY)
        first = self._size - len(self._chars)
        if first > 0:
            self._chars.extend(units[:first])
        self._expand_by_a_block(count - first)
        self._chars.extend(units[first:])

    def _append_string_range(self, value, start_index, count):
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if count < 0:
            raise _negative("count", count)
        if value is None:
            if start_index == 0 and count == 0:
                return self
            raise ArgumentNullException("value")
        if count != 0:
            units = unit_text(value)
            if start_index > len(units) - count:
                raise ArgumentOutOfRangeException("startIndex", LESS_OR_EQUAL)
            self._append_units(units[start_index:start_index + count])
        return self

    def _append_chars_range(self, value, start_index, char_count):
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if char_count < 0:
            raise _negative("charCount", char_count)
        units = _units(value)
        if char_count > len(units) - start_index:
            raise ArgumentOutOfRangeException("charCount", LESS_OR_EQUAL)
        if char_count != 0:
            self._append_units(units[start_index:start_index + char_count])
        return self

    def _append_builder_range(self, value, start_index, count):
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if count < 0:
            raise _negative("count", count)
        if count == 0:
            return self
        if count > value.length - start_index:
            raise ArgumentOutOfRangeException("startIndex", LESS_OR_EQUAL)
        return self._append_core(value, start_index, count)

    def _append_core(self, value, start_index, count):
        if value is self:
            self._append_units(self._copy_units(start_index, count))
            return self
        if self.length + count > self._max_capacity:
            raise ArgumentOutOfRangeException("Capacity", CAPACITY)
        while count > 0:
            length = min(self._size - len(self._chars), count)
            if length == 0:
                self._expand_by_a_block(count)
                length = count
            self._chars.extend(value._copy_units(start_index, length))
            start_index += length
            count -= length
        return self

    def _append_format(self, provider, format, args):
        if format is None:
            raise ArgumentNullException("format")
        text = unit_text(format)
        end = len(text)
        pos = 0

        def move_next(position):
            position += 1
            if position >= end:
                raise _bad_format(position, UNCLOSED)
            return position, text[position]

        while True:
            while True:
                if pos >= end:
                    return self
                braces = [i for i in (text.find("{", pos), text.find("}", pos)) if i >= 0]
                if not braces:
                    self._append_units(text[pos:])
                    return self
                brace_at = min(braces)
                self._append_units(text[pos:brace_at])
                pos = brace_at
                brace = text[pos]
                pos, ch = move_next(pos)
                if brace == ch:
                    self._append_char(ch)
                    pos += 1
                    continue
                if brace != "{":
                    raise _bad_format(pos, CLOSING_BRACE)
                break
            width = 0
            left = False
            item_format = None
            index = ord(ch) - 48
            if not 0 <= index < 10:
                raise _bad_format(pos, ASCII_DIGIT)
            pos, ch = move_next(pos)
            if ch != "}":
                while "0" <= ch <= "9" and index < INDEX_LIMIT:
                    index = index * 10 + ord(ch) - 48
                    pos, ch = move_next(pos)
                while ch == " ":
                    pos, ch = move_next(pos)
                if ch == ",":
                    pos, ch = move_next(pos)
                    while ch == " ":
                        pos, ch = move_next(pos)
                    if ch == "-":
                        left = True
                        pos, ch = move_next(pos)
                    width = ord(ch) - 48
                    if not 0 <= width < 10:
                        raise _bad_format(pos, ASCII_DIGIT)
                    pos, ch = move_next(pos)
                    while "0" <= ch <= "9" and width < WIDTH_LIMIT:
                        width = width * 10 + ord(ch) - 48
                        pos, ch = move_next(pos)
                    while ch == " ":
                        pos, ch = move_next(pos)
                if ch != "}":
                    if ch != ":":
                        raise _bad_format(pos, UNCLOSED)
                    start = pos
                    while True:
                        pos, ch = move_next(pos)
                        if ch == "}":
                            break
                        if ch == "{":
                            raise _bad_format(pos, UNCLOSED)
                    item_format = text_of(text[start + 1:pos]) or None
            pos += 1
            if index >= len(args):
                raise FormatException(FORMAT_INDEX)
            units = unit_text(_values.formatted(args[index], item_format, provider))
            if width <= len(units):
                self._append_units(units)
            elif left:
                self._append_units(units)
                self._append_repeat(" ", width - len(units))
            else:
                self._append_repeat(" ", width - len(units))
                self._append_units(units)

    def _insert_value(self, index, value):
        if value is None or isinstance(value, str) or isinstance(value, (list, tuple)):
            if not 0 <= index <= self.length:
                raise ArgumentOutOfRangeException("index", LESS_OR_EQUAL)
            if value is not None:
                self._insert_units(index, _units(value))
            return self
        return self._insert_span(index, unit_text(_values.text(value)), 1)

    def _insert_span(self, index, units, count):
        if count < 0:
            raise _negative("count", count)
        if not 0 <= index <= self.length:
            raise ArgumentOutOfRangeException("index", LESS_OR_EQUAL)
        if not units or count == 0:
            return self
        inserting = len(units) * count
        if inserting > self._max_capacity - self.length:
            raise OutOfMemoryException()
        chunk, in_chunk = self._make_room(index, inserting, False)
        while count > 0:
            chunk, in_chunk = self._replace_in_place_at_chunk(chunk, in_chunk, units)
            count -= 1
        return self

    def _insert_chars_range(self, index, value, start_index, char_count):
        if not 0 <= index <= self.length:
            raise ArgumentOutOfRangeException("index", LESS_OR_EQUAL)
        if value is None:
            if start_index == 0 and char_count == 0:
                return self
            raise ArgumentNullException("value")
        if start_index < 0:
            raise _negative("startIndex", start_index)
        if char_count < 0:
            raise _negative("charCount", char_count)
        units = _units(value)
        if start_index > len(units) - char_count:
            raise ArgumentOutOfRangeException("startIndex", LESS_OR_EQUAL)
        if char_count > 0:
            self._insert_units(index, units[start_index:start_index + char_count])
        return self

    def _insert_units(self, index, units):
        if units:
            chunk, in_chunk = self._make_room(index, len(units), False)
            self._replace_in_place_at_chunk(chunk, in_chunk, units)

    def _replace_char(self, old, new, start_index, count):
        current = self.length
        if not 0 <= start_index <= current:
            raise ArgumentOutOfRangeException("startIndex", LESS_OR_EQUAL)
        if count < 0 or start_index > current - count:
            raise ArgumentOutOfRangeException("count", LESS_OR_EQUAL)
        end_index = start_index + count
        chunk = self
        while True:
            end_in_chunk = end_index - chunk._offset
            start_in_chunk = start_index - chunk._offset
            if end_in_chunk >= 0:
                chars = chunk._chars
                for i in range(max(start_in_chunk, 0), min(len(chars), end_in_chunk)):
                    if chars[i] == old:
                        chars[i] = new
            if start_in_chunk >= 0:
                break
            chunk = chunk._previous
        return self

    def _replace_string(self, old, new, start_index, count):
        current = self.length
        if not 0 <= start_index <= current:
            raise ArgumentOutOfRangeException("startIndex", LESS_OR_EQUAL)
        if count < 0 or start_index > current - count:
            raise ArgumentOutOfRangeException("count", LESS_OR_EQUAL)
        replacements = []
        chunk = self._find_chunk_for_index(start_index)
        in_chunk = start_index - chunk._offset
        while count > 0:
            remaining = min(len(chunk._chars) - in_chunk, count)
            text = "".join(chunk._chars)
            while len(old) <= remaining:
                found = text.find(old, in_chunk, in_chunk + remaining)
                if found >= 0:
                    replacements.append(found)
                    consumed = found - in_chunk + len(old)
                    remaining -= consumed
                    in_chunk = found + len(old)
                    count -= consumed
                    if count == 0:
                        break
                else:
                    move = remaining - (len(old) - 1)
                    in_chunk += move
                    count -= move
                    break
            while in_chunk < len(chunk._chars) and count > 0:
                if self._starts_with(chunk, in_chunk, count, old):
                    replacements.append(in_chunk)
                    in_chunk += len(old)
                    count -= len(old)
                else:
                    in_chunk += 1
                    count -= 1
            index = in_chunk + chunk._offset
            if replacements:
                self._replace_all_in_chunk(replacements, chunk, len(old), new)
                index += (len(new) - len(old)) * len(replacements)
                replacements = []
            chunk = self._find_chunk_for_index(index)
            in_chunk = index - chunk._offset
        return self

    def _replace_all_in_chunk(self, replacements, source, remove_count, value):
        delta = (len(value) - remove_count) * len(replacements)
        if not -_checks.INT_MAX - 1 <= delta <= _checks.INT_MAX:
            raise OutOfMemoryException()
        target = source
        target_index = replacements[0]
        if delta > 0:
            target, target_index = self._make_room(target._offset + target_index, delta, True)
        i = 0
        while True:
            target, target_index = self._replace_in_place_at_chunk(target, target_index, value)
            gap_start = replacements[i] + remove_count
            i += 1
            if i >= len(replacements):
                break
            gap_end = replacements[i]
            if delta != 0:
                target, target_index = self._replace_in_place_at_chunk(
                    target, target_index, source._chars[gap_start:gap_end])
            else:
                target_index += gap_end - gap_start
        if delta < 0:
            self._remove(target._offset + target_index, -delta)

    def _starts_with(self, chunk, in_chunk, count, value):
        for ch in value:
            if count == 0:
                return False
            if in_chunk >= len(chunk._chars):
                chunk = self._next(chunk)
                if chunk is None:
                    return False
                in_chunk = 0
            if ch != chunk._chars[in_chunk]:
                return False
            in_chunk += 1
            count -= 1
        return True

    def _replace_in_place_at_chunk(self, chunk, in_chunk, units):
        count = len(units)
        taken = 0
        while count:
            length = min(len(chunk._chars) - in_chunk, count)
            chunk._chars[in_chunk:in_chunk + length] = units[taken:taken + length]
            in_chunk += length
            if in_chunk >= len(chunk._chars):
                chunk = self._next(chunk)
                in_chunk = 0
            count -= length
            taken += length
        return chunk, in_chunk

    def _find_chunk_for_index(self, index):
        result = self
        while result._offset > index:
            result = result._previous
        return result

    def _next(self, chunk):
        if chunk is self:
            return None
        return self._find_chunk_for_index(chunk._offset + len(chunk._chars))

    def _expand_by_a_block(self, min_block_char_count):
        if min_block_char_count + self.length > self._max_capacity:
            raise ArgumentOutOfRangeException("requiredLength", SMALL_CAPACITY)
        new_block_length = max(min_block_char_count, min(self.length, MAX_CHUNK_SIZE))
        if self._offset + len(self._chars) + new_block_length > _checks.INT_MAX:
            raise OutOfMemoryException()
        self._previous = _Chunk(self._chars, self._size, self._offset, self._previous)
        self._offset += len(self._chars)
        self._chars = []
        self._size = new_block_length

    def _make_room(self, index, count, do_not_move_following_chars):
        if count + self.length > self._max_capacity:
            raise ArgumentOutOfRangeException("requiredLength", SMALL_CAPACITY)
        chunk = self
        while chunk._offset > index:
            chunk._offset += count
            chunk = chunk._previous
        in_chunk = index - chunk._offset
        if (not do_not_move_following_chars and len(chunk._chars) <= DEFAULT_CAPACITY * 2
                and chunk._size - len(chunk._chars) >= count):
            chunk._chars[in_chunk:in_chunk] = GAP * count
            return chunk, in_chunk
        previous = chunk._previous
        offset = previous._offset + len(previous._chars) if previous is not None else 0
        new_chunk = _Chunk([GAP] * count, max(count, DEFAULT_CAPACITY), offset, previous)
        head = min(count, in_chunk)
        if head > 0:
            new_chunk._chars[0:head] = chunk._chars[0:head]
            slid = in_chunk - head
            if slid >= 0:
                chunk._chars[0:slid] = chunk._chars[head:head + slid]
                in_chunk = slid
        chunk._previous = new_chunk
        chunk._offset += count
        if head < count:
            chunk = new_chunk
            in_chunk = head
        return chunk, in_chunk

    def _remove(self, start_index, count):
        end_index = start_index + count
        chunk = self
        end_chunk = None
        end_in_chunk = 0
        while True:
            if end_index - chunk._offset >= 0:
                if end_chunk is None:
                    end_chunk = chunk
                    end_in_chunk = end_index - end_chunk._offset
                if start_index - chunk._offset >= 0:
                    in_chunk = start_index - chunk._offset
                    break
            else:
                chunk._offset -= count
            chunk = chunk._previous
        copy_target = in_chunk
        if end_chunk is not chunk:
            copy_target = 0
            del chunk._chars[in_chunk:]
            end_chunk._previous = chunk
            end_chunk._offset = chunk._offset + len(chunk._chars)
            if in_chunk == 0:
                end_chunk._previous = chunk._previous
                chunk = end_chunk
        del end_chunk._chars[copy_target:end_in_chunk]
        return chunk, in_chunk
