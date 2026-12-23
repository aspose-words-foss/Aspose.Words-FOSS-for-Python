from __future__ import annotations
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from aspose.foundation.base import arrayutil
    from aspose.foundation.charset import charsetdetector
    from aspose.foundation.charset import codepage
    from aspose.foundation.base import encodingutil
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    charsetdetector = _lazy_import(globals(), 'charsetdetector', 'aspose.foundation.charset', 'charsetdetector')
    codepage = _lazy_import(globals(), 'codepage', 'aspose.foundation.charset', 'codepage')
    encodingutil = _lazy_import(globals(), 'encodingutil', 'aspose.foundation.base', 'encodingutil')


class CustomTextReader:
    __buffer_initial_size: int = 512

    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], encoding: Encoding, /) -> None: ...
    def __init__(self, stream: typing.IO[bytes], encoding: Encoding = ..., /) -> None:
        if encoding is ...:
            encoding = None
        self.__stream: typing.IO[bytes] = stream
        self.__stream_init_pos: int = 0
        self.__detection_buffer: list[int] = arrayutil.EmptyByteArray
        self.__bytes_read: int = 0
        self.__text_buffer: str = None
        self.__text_cursor: int = 0
        self.__bom: list[int] = []
        self.__read_limit: int = 0
        self.__is_reset_read_limit_available: bool = True
        self.__encoding: Encoding = None

        self.reset_read_limit()
        self.__stream = stream
        self.__stream_init_pos = stream.tell()
        if encoding is not None:
            self.__encoding = encoding
        else:
            self.__encoding = charsetdetector.CharsetDetector.detect(self.__stream)

        # WORDSNET-24468 Fallback to UTF8, when encoding cannot be properly detected by CharsetDetector.
        if self.__encoding is None:
            self.__encoding = Encoding.UTF8

        self.read_more()

        # Detect BOM at the beginning to ignore it when reading even single-byte encodings.
        self.__bom = codepage.get_bom(self.__detection_buffer)

        self.__text_buffer = self.__encoding.get_string(
            self.__detection_buffer, len(self.__bom), self.__bytes_read - len(self.__bom))

    def contains(self, value: str) -> bool:
        n = min(len(self.__text_buffer), 512)
        return self.__text_buffer[0:n].find(value) != -1

    def contains_binary(self, bytes: list[int]) -> bool:
        if self.__bytes_read < len(bytes):
            return False

        found = False
        i = 0
        while i < self.__bytes_read - len(bytes) and not found:
            for j in range(len(bytes)):
                if self.__detection_buffer[j + i] != bytes[j]:
                    found = False
                    break
                found = True
            i += 1

        return found

    @property
    def cur_char(self) -> str:
        if self.__text_cursor < len(self.__text_buffer):
            return self.__text_buffer[self.__text_cursor]
        return '\x00'

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @overload
    def has_binary_prefix(self, asciiString: str, /) -> bool: ...
    @overload
    def has_binary_prefix(self, bytes: list[int], /) -> bool: ...
    def has_binary_prefix(self, asciiString: str | list[int], /) -> bool:
        if self.__bytes_read < len(asciiString):
            return False

        if isinstance(asciiString, str):
            for i in range(len(asciiString)):
                if self.__detection_buffer[i] != ord(asciiString[i]):
                    return False
            return True

        for i in range(len(asciiString)):
            if self.__detection_buffer[i] != asciiString[i]:
                return False
        return True

    @property
    def has_chars(self) -> bool:

        if self.__read_limit <= 0:
            return False

        if self.__text_cursor < len(self.__text_buffer):
            return True

        if not self.is_read_completely and self.read_more():
            self.__text_buffer = self.__encoding.get_string(
                self.__detection_buffer, len(self.__bom), self.__bytes_read - len(self.__bom))

        return self.__text_cursor < len(self.__text_buffer)

    @property
    def is_read_completely(self) -> bool:
        return self.__bytes_read != len(self.__detection_buffer)

    def lock_reset_read_limit(self) -> None:
        self.__is_reset_read_limit_available = False

    @property
    def next_char(self) -> str:
        if self.__text_cursor + 1 < len(self.__text_buffer):
            return self.__text_buffer[self.__text_cursor + 1]
        return '\x00'

    def read_char(self) -> str:
        if not self.has_chars:
            return '\x00'

        self.__read_limit -= 1
        c = self.__text_buffer[self.__text_cursor]
        self.__text_cursor += 1
        return c

    def read_more(self) -> bool:
        if self.is_read_completely:
            return False

        old_bytes_read = self.__bytes_read
        if len(self.__detection_buffer) == 0:
            size = self.__buffer_initial_size
        else:
            size = len(self.__detection_buffer) * 4
        self.__detection_buffer = [0] * size
        self.read_to_existing_buffer()
        return self.__bytes_read > old_bytes_read

    def read_to_existing_buffer(self) -> None:
        self.__stream.seek(self.__stream_init_pos)
        self.__bytes_read = 0

        while True:
            n = streams.read(self.__stream, self.__detection_buffer, self.__bytes_read,
                             len(self.__detection_buffer) - self.__bytes_read)
            if n == 0:
                break
            self.__bytes_read += n

    def reset_read_limit(self) -> None:
        if self.__is_reset_read_limit_available:
            self.__read_limit = 1024

    def reset_state(self) -> None:
        self.__stream.seek(self.__stream_init_pos)
        self.__text_buffer = None
        self.__text_cursor = 0
        self.__is_reset_read_limit_available = True
        self.reset_read_limit()

    def rewind_stream(self) -> None:
        self.__stream.seek(self.__stream_init_pos + self.utf_7_bom_shift)

    def set_encoding_by_bom(self) -> None:
        self.reset_state()

        # WORDSNET-23607 Set encoding by BOM.
        code_page = codepage.get_by_bom(self.__bom)
        if code_page != codepage.Unknown:
            self.__encoding = encodingutil.get_encoding(code_page)

        self.__text_buffer = self.__encoding.get_string(
            self.__detection_buffer, len(self.__bom), self.__bytes_read - len(self.__bom))

    def set_encoding_latin(self) -> None:
        self.reset_state()
        self.__text_buffer = self.__encoding.get_string(
            self.__detection_buffer, len(self.__bom), self.__bytes_read - len(self.__bom))

    def step_back(self) -> None:
        if self.__text_cursor == 0:
            pass

        self.__read_limit += 1
        self.__text_cursor -= 1

    def step_first(self) -> None:
        self.__text_cursor = 0
        self.__is_reset_read_limit_available = True
        self.reset_read_limit()

    @property
    def stream(self) -> typing.IO[bytes]:
        return self.__stream

    @property
    def total_chars_read(self) -> int:
        return self.__text_cursor

    @property
    def utf_7_bom_shift(self) -> int:
        # UTF7 BOM has unique length among other BOMs, so we can use it here.
        if len(self.__bom) == len(codepage.Utf7Bom):
            return len(self.__bom)
        return 0