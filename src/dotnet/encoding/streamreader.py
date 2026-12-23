from __future__ import annotations
import re


from dotnet.encoding.textreader import NO_BUFFER, TextReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ObjectDisposedException
    from dotnet.encoding import _files
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
    from dotnet.encoding._text import text_of
    from dotnet.encoding.encoding import Encoding
    from dotnet.encoding.utf32encoding import UTF32Encoding
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')
    _files = _lazy_import(globals(), '_files', 'dotnet.encoding', '_files')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding.encoding', 'Encoding')
    UTF32Encoding = _lazy_import(globals(), 'UTF32Encoding', 'dotnet.encoding.utf32encoding', 'UTF32Encoding')

DEFAULT_BUFFER_SIZE = 1024
MIN_BUFFER_SIZE = 128
NEWLINE = re.compile("[\r\n]")


class StreamReader(TextReader):

    dotnet_name = "System.IO.StreamReader"

    def __init__(self, stream, encoding=None, detectEncodingFromByteOrderMarks=True, bufferSize=-1, leaveOpen=False):
        if isinstance(encoding, bool):
            encoding, detectEncodingFromByteOrderMarks = None, encoding
        if isinstance(stream, str):
            _ioerrors.check_path(stream)
            if bufferSize == -1:
                bufferSize = DEFAULT_BUFFER_SIZE
            if bufferSize <= 0:
                raise _ioerrors.not_positive("bufferSize", bufferSize)
            stream, leaveOpen = _files.open_file(stream, _files.READ), False
        if stream is None:
            raise ArgumentNullException("stream")
        if not _streamio.can_read(stream):
            raise ArgumentException(_ioerrors.NOT_READABLE)
        if bufferSize == -1:
            bufferSize = DEFAULT_BUFFER_SIZE
        if bufferSize <= 0:
            raise _ioerrors.not_positive("bufferSize", bufferSize)
        if encoding is None:
            encoding = Encoding.UTF8
        self._stream = stream
        self._encoding = encoding
        self._decoder = encoding.get_decoder()
        bufferSize = max(bufferSize, MIN_BUFFER_SIZE)
        self._bytes = bytearray(bufferSize)
        self._max_chars = encoding.get_max_char_count(bufferSize)
        self._chars = ""
        self._char_pos = 0
        self._char_len = 0
        self._byte_len = 0
        self._byte_pos = 0
        self._detect_encoding = bool(detectEncodingFromByteOrderMarks)
        preamble = len(encoding.get_preamble())
        self._check_preamble = 0 < preamble <= bufferSize
        self._closable = not leaveOpen
        self._disposed = False
        self._is_blocked = False

    def _check_disposed(self):
        if self._disposed:
            raise ObjectDisposedException(type(self).__name__, _ioerrors.READER_CLOSED)

    def dispose(self, disposing=True):
        if self._disposed:
            return
        self._disposed = True
        if self._closable:
            try:
                if disposing:
                    _streamio.close(self._stream)
            finally:
                self._chars = ""
                self._char_pos = 0
                self._char_len = 0

    @property
    def current_encoding(self):
        return self._encoding

    @property
    def base_stream(self):
        return self._stream

    def discard_buffered_data(self):
        self._byte_len = 0
        self._chars = ""
        self._char_len = 0
        self._char_pos = 0
        if self._encoding is not None:
            self._decoder = self._encoding.get_decoder()
        self._is_blocked = False

    @property
    def end_of_stream(self):
        self._check_disposed()
        if self._char_pos < self._char_len:
            return False
        return self._read_buffer() == 0

    def peek(self):
        self._check_disposed()
        if self._char_pos == self._char_len and self._read_buffer() == 0:
            return -1
        return ord(self._chars[self._char_pos])

    def read(self, buffer=NO_BUFFER, index=0, count=0):
        if buffer is NO_BUFFER:
            self._check_disposed()
            if self._char_pos == self._char_len and self._read_buffer() == 0:
                return -1
            self._char_pos += 1
            return ord(self._chars[self._char_pos - 1])
        _ioerrors.check_array(buffer, index, count)
        return self._read_span(buffer, index, count)

    def _read_span(self, buffer, index, count):
        self._check_disposed()
        chars_read = 0
        to_user = False
        while count > 0:
            n = self._char_len - self._char_pos
            if n == 0:
                n, to_user = self._read_buffer_into(buffer, index + chars_read, count)
            if n == 0:
                break
            n = min(n, count)
            if not to_user:
                start = index + chars_read
                buffer[start:start + n] = list(self._chars[self._char_pos:self._char_pos + n])
                self._char_pos += n
            chars_read += n
            count -= n
            if self._is_blocked:
                break
        return chars_read

    def read_to_end(self):
        self._check_disposed()
        parts = []
        while True:
            parts.append(self._chars[self._char_pos:self._char_len])
            self._char_pos = self._char_len
            self._read_buffer()
            if self._char_len <= 0:
                return text_of("".join(parts))

    def read_block(self, buffer, index, count):
        _ioerrors.check_array(buffer, index, count)
        self._check_disposed()
        return super().read_block(buffer, index, count)

    def _compress(self, n):
        self._bytes[0:self._byte_len - n] = self._bytes[n:self._byte_len]
        self._byte_len -= n

    def _detect(self):
        data = self._bytes
        self._detect_encoding = False
        changed = True
        first = data[0] | data[1] << 8
        if first == 0xFFFE:
            self._encoding = Encoding.big_endian_unicode
            self._compress(2)
        elif first == 0xFEFF:
            if self._byte_len < 4 or data[2] != 0 or data[3] != 0:
                self._encoding = Encoding.unicode
                self._compress(2)
            else:
                self._encoding = Encoding.UTF32
                self._compress(4)
        elif self._byte_len >= 3 and first == 0xBBEF and data[2] == 0xBF:
            self._encoding = Encoding.UTF8
            self._compress(3)
        elif self._byte_len >= 4 and first == 0 and data[2] == 0xFE and data[3] == 0xFF:
            self._encoding = UTF32Encoding(True, True)
            self._compress(4)
        else:
            changed = False
            if self._byte_len == 2:
                self._detect_encoding = True
        if changed:
            self._decoder = self._encoding.get_decoder()
            self._max_chars = self._encoding.get_max_char_count(len(data))

    def _is_preamble(self):
        if not self._check_preamble:
            return False
        preamble = self._encoding.get_preamble()
        length = min(self._byte_len, len(preamble))
        for i in range(self._byte_pos, length):
            if self._bytes[i] != preamble[i]:
                self._byte_pos = 0
                self._check_preamble = False
                return False
        self._byte_pos = length
        if self._byte_pos == len(preamble):
            self._compress(len(preamble))
            self._byte_pos = 0
            self._check_preamble = False
            self._detect_encoding = False
        return self._check_preamble

    def _fill(self, offset):
        data = _streamio.read(self._stream, len(self._bytes) - offset)
        self._bytes[offset:offset + len(data)] = data
        return len(data)

    def _load(self):
        if self._check_preamble:
            n = self._fill(self._byte_pos)
            if n == 0:
                return False
            self._byte_len += n
        else:
            self._byte_len = self._fill(0)
            if self._byte_len == 0:
                return False
        self._is_blocked = self._byte_len < len(self._bytes)
        return True

    def _reset_chars(self):
        self._chars = ""
        self._char_len = 0
        self._char_pos = 0
        if not self._check_preamble:
            self._byte_len = 0

    def _read_buffer(self):
        self._reset_chars()
        eof = False
        while True:
            if not self._load():
                eof = True
                break
            if self._is_preamble():
                continue
            if self._detect_encoding and self._byte_len >= 2:
                self._detect()
            self._chars = self._decoder._read(self._bytes, 0, self._byte_len, False)
            self._char_len = len(self._chars)
            if self._char_len:
                break
        if eof:
            self._chars = self._decoder._read(self._bytes, 0, self._byte_len, True)
            self._char_len = len(self._chars)
            self._byte_pos = 0
            self._byte_len = 0
        return self._char_len

    def _read_buffer_into(self, buffer, offset, length):
        self._reset_chars()
        eof = False
        chars_read = 0
        to_user = length >= self._max_chars
        while True:
            if not self._load():
                eof = True
                break
            if self._is_preamble():
                continue
            if self._detect_encoding and self._byte_len >= 2:
                self._detect()
                to_user = length >= self._max_chars
            chars_read = self._decode_to(buffer, offset, length, to_user, False)
            if chars_read:
                break
        if eof:
            chars_read = self._decode_to(buffer, offset, length, to_user, True)
            self._byte_pos = 0
            self._byte_len = 0
        self._is_blocked = self._is_blocked and chars_read < length
        return chars_read, to_user

    def _decode_to(self, buffer, offset, length, to_user, flush):
        if to_user:
            units = self._decoder._read(self._bytes, 0, self._byte_len, flush, length)
            buffer[offset:offset + len(units)] = list(units)
            return len(units)
        self._chars = self._decoder._read(self._bytes, 0, self._byte_len, flush)
        self._char_len = len(self._chars)
        return self._char_len

    def read_line(self):
        self._check_disposed()
        if self._char_pos == self._char_len and self._read_buffer() == 0:
            return None
        parts = []
        while True:
            span = self._chars[self._char_pos:self._char_len]
            found = NEWLINE.search(span)
            if found is not None:
                i = found.start()
                parts.append(span[:i])
                self._char_pos += i + 1
                if span[i] == "\r" and (self._char_pos < self._char_len or self._read_buffer() > 0):
                    if self._chars[self._char_pos] == "\n":
                        self._char_pos += 1
                return text_of("".join(parts))
            parts.append(span)
            if self._read_buffer() <= 0:
                return text_of("".join(parts))
