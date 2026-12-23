from __future__ import annotations

import io
from typing import Any


def _stream(client_data: Any, *methods: str) -> Any:
    if isinstance(client_data, io.TextIOBase):
        raise TypeError('clientData must be a binary stream, got a text stream')
    for name in methods:
        if not callable(getattr(client_data, name, None)):
            raise TypeError(
                f'clientData is not a stream: {type(client_data).__name__} has no {name}()'
            )
    return client_data


def _check_range(buffer: Any, offset: int, count: int) -> None:
    if offset < 0 or count < 0:
        raise ValueError('offset and count must not be negative')
    if offset + count > len(buffer):
        raise ValueError('offset and count run past the end of buffer')


def _seek(stream: Any, offset: int, origin: int) -> int:
    position = stream.seek(offset, origin)
    if position is None:
        position = stream.tell()
    return int(position)


class TiffStream:
    """The byte I/O behind a Tiff.

    Tiff does all its reading, writing and positioning through these five
    methods and calls them positionally. By default client_data is a Python
    binary stream; a subclass overrides the methods to keep the bytes elsewhere.
    """

    def read(self, client_data: Any, buffer: bytearray, offset: int, count: int) -> int:
        """Fill buffer[offset:offset + count] in place and return how many bytes came; 0 at the end."""
        stream = _stream(client_data, 'read')
        _check_range(buffer, offset, count)
        if count == 0:
            return 0
        data = stream.read(count)
        if not data:
            return 0
        got = len(data)
        buffer[offset:offset + got] = data
        return got

    def write(self, client_data: Any, buffer: bytes | bytearray, offset: int, count: int) -> None:
        """Write buffer[offset:offset + count] to the stream, all of it."""
        stream = _stream(client_data, 'write')
        _check_range(buffer, offset, count)
        pending = memoryview(bytes(buffer[offset:offset + count]))
        while len(pending) > 0:
            written = stream.write(pending)
            if written is None:
                return
            if written <= 0:
                raise OSError('the stream accepted no bytes')
            pending = pending[written:]

    def seek(self, client_data: Any, offset: int, origin: int) -> int:
        """Move to offset counted from origin (0 start, 1 current, 2 end); return the new position."""
        stream = _stream(client_data, 'seek')
        if origin not in (io.SEEK_SET, io.SEEK_CUR, io.SEEK_END):
            raise ValueError(f'origin must be 0, 1 or 2, got {origin!r}')
        return _seek(stream, offset, origin)

    def close(self, client_data: Any) -> None:
        """Close the stream."""
        _stream(client_data, 'close').close()

    def size(self, client_data: Any) -> int:
        """Length of the stream in bytes; the current position stays where it was."""
        stream = _stream(client_data, 'seek', 'tell')
        position = stream.tell()
        try:
            return _seek(stream, 0, io.SEEK_END)
        finally:
            stream.seek(position, io.SEEK_SET)
