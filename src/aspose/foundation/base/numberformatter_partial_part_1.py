from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbuilder import IStringBuilder


class NumberFormatter_partial_part_1:
    @overload
    def append(self, c: str, /) -> None: ...
    @overload
    def append(self, c: str, cnt: int, /) -> None: ...
    def append(self, c: str, cnt: int = ..., /) -> None:
        units: list[str] = []
        for ch in c:
            code = ord(ch)
            if code > 0xFFFF:
                code -= 0x10000
                units.append(chr(0xD800 + (code >> 10)))
                units.append(chr(0xDC00 + (code & 0x3FF)))
            else:
                units.append(ch)
        if cnt is not ...:
            units = units * cnt
        n = len(units)
        if self._NumberFormatter__ind + n > len(self._NumberFormatter__cbuf):
            self.resize(self._NumberFormatter__ind + n + 10)
        for unit in units:
            self._NumberFormatter__cbuf[self._NumberFormatter__ind] = unit
            self._NumberFormatter__ind += 1

    @overload
    def append_digits(self, start: int, end: int, /) -> None: ...
    @overload
    def append_digits(self, start: int, end: int, sources: list[IChar], sb: IStringBuilder, /) -> None: ...
    def append_digits(self, start: int, end: int, sources: list[IChar] = ..., sb: IStringBuilder = ..., /) -> None:
        if start >= end:
            return
        to_buffer = sb is ...
        if to_buffer:
            i = self._NumberFormatter__ind + (end - start)
            if i > len(self._NumberFormatter__cbuf):
                self.resize(i + 10)
            self._NumberFormatter__ind = i
        else:
            i = sb.length + (end - start)
            sb.length = i
        end += self._NumberFormatter__offset
        start += self._NumberFormatter__offset
        nxt = start + 8 - (start & 0x7)
        while True:
            if nxt == 8:
                v = self._NumberFormatter__val_1
            elif nxt == 16:
                v = self._NumberFormatter__val_2
            elif nxt == 24:
                v = self._NumberFormatter__val_3
            elif nxt == 32:
                v = self._NumberFormatter__val_4
            else:
                v = 0
            v >>= (start & 0x7) << 2
            if nxt > end:
                nxt = end
            for j in range(nxt - start):
                i -= 1
                digit = chr(0x30 | ((v >> (4 * j)) & 0xF))
                if to_buffer:
                    self._NumberFormatter__cbuf[i] = digit
                else:
                    sb.replace(i, digit, self.resolve_source_char(sources, i, sb.length))
            if nxt == end:
                return
            start = nxt
            nxt += 8

    def append_one_digit(self, start: int) -> None:
        if self._NumberFormatter__ind == len(self._NumberFormatter__cbuf):
            self.resize(self._NumberFormatter__ind + 10)
        start += self._NumberFormatter__offset
        if start < 0:
            v = 0
        elif start < 8:
            v = self._NumberFormatter__val_1
        elif start < 16:
            v = self._NumberFormatter__val_2
        elif start < 24:
            v = self._NumberFormatter__val_3
        elif start < 32:
            v = self._NumberFormatter__val_4
        else:
            v = 0
        v >>= (start & 0x7) << 2
        self._NumberFormatter__cbuf[self._NumberFormatter__ind] = chr(0x30 | (v & 0xF))
        self._NumberFormatter__ind += 1

    @staticmethod
    def has_format_drop_option(format: IString) -> bool:
        drop_option_index = NumberFormatter_partial_part_1.index_of_excluding_literals(format, 'x')
        if drop_option_index != -1:
            # WORDSNET-19482 Other placeholders to the left of the drop option reset it.
            placeholder1_index = NumberFormatter_partial_part_1.index_of_excluding_literals(format, '#')
            if placeholder1_index != -1 and placeholder1_index < drop_option_index:
                return False
            placeholder2_index = NumberFormatter_partial_part_1.index_of_excluding_literals(format, '0')
            if placeholder2_index != -1 and placeholder2_index < drop_option_index:
                return False
            decimal_point_index = NumberFormatter_partial_part_1.index_of_excluding_literals(format, '.')
            if decimal_point_index != -1:
                return drop_option_index < decimal_point_index
            return True
        return False

    @staticmethod
    def index_of_excluding_literals(s: IString, c: str) -> int:
        from aspose.foundation.base.numberformatter import NumberFormatter

        index = 0
        enumerator = NumberFormatter.LiteralsAwareCharEnumerator(s, True)
        while enumerator.move_next():
            if c == enumerator.current.to_system_char():
                return index
            index += 1
        return -1

    def reset_char_buf(self, size: int) -> None:
        self._NumberFormatter__ind = 0
        if len(self._NumberFormatter__cbuf) < size:
            self._NumberFormatter__cbuf = ['\0'] * size

    def resize(self, len: int) -> None:
        new_buf = self._NumberFormatter__cbuf[:self._NumberFormatter__ind]
        new_buf += ['\0'] * (len - self._NumberFormatter__ind)
        self._NumberFormatter__cbuf = new_buf

    @staticmethod
    def resolve_source_char(sources: list[IChar], index: int, length: int) -> IChar:
        if sources is None or len(sources) == 0:
            return None
        index -= length - len(sources)
        if index < 0:
            index = 0
        if index >= len(sources):
            return None
        return sources[index]