"""Org.BouncyCastle.Asn1.Utilities.FilterStream : Stream."""
from __future__ import annotations

import io


class FilterStream(io.RawIOBase):
    """A wrapper stream: reading and writing are passed through to the underlying stream."""

    def __init__(self, s) -> None:
        super().__init__()
        self.s = s

    @property
    def can_read(self) -> bool:
        return self.s.readable()

    @property
    def can_seek(self) -> bool:
        return self.s.seekable()

    @property
    def can_write(self) -> bool:
        return self.s.writable()

    def readable(self) -> bool:
        return self.s.readable()

    def seekable(self) -> bool:
        return self.s.seekable()

    def writable(self) -> bool:
        return self.s.writable()

    @property
    def length(self) -> int:
        pos = self.s.tell()
        end = self.s.seek(0, io.SEEK_END)
        self.s.seek(pos)
        return end

    @property
    def position(self) -> int:
        return self.s.tell()

    @position.setter
    def position(self, value: int) -> None:
        self.s.seek(value)

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        return self.s.seek(offset, whence)

    def tell(self) -> int:
        return self.s.tell()

    def read(self, *args):
        """read(size) the Python way, or Read(byte[] buffer, int offset, int count) the C# way."""
        if len(args) == 3:
            buffer, offset, count = args
            data = self.s.read(count)
            buffer[offset:offset + len(data)] = data
            return len(data)
        return self.s.read(*args)

    def readinto(self, b) -> int:
        data = self.s.read(len(b))
        b[:len(data)] = data
        return len(data)

    def read_byte(self) -> int:
        data = self.s.read(1)
        return data[0] if data else -1

    def write(self, *args):
        if len(args) == 3:
            buffer, offset, count = args
            self.s.write(bytes(buffer[offset:offset + count]))
            return None
        return self.s.write(*args)

    def write_byte(self, value: int) -> None:
        self.s.write(bytes([value & 0xFF]))

    def flush(self) -> None:
        self.s.flush()

    def close(self) -> None:
        if not self.closed:
            try:
                self.s.close()
            finally:
                super().close()
