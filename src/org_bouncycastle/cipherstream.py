"""Org.BouncyCastle.Crypto.IO.CipherStream : Stream."""
from __future__ import annotations

import io


class CipherStream(io.RawIOBase):
    """Reading decrypts (or encrypts) the stream's data through ReadCipher,
    writing — through WriteCipher; without a cipher the data passes through as-is."""

    def __init__(self, stream, read_cipher, write_cipher) -> None:
        """CipherStream(Stream stream, IBufferedCipher readCipher, IBufferedCipher writeCipher)."""
        super().__init__()
        self._stream = stream
        self._in_cipher = read_cipher
        self._out_cipher = write_cipher
        self._in_buf = None
        self._in_pos = 0
        self._in_stream_ended = False
        self._released = False

    @property
    def read_cipher(self):
        return self._in_cipher

    @property
    def write_cipher(self):
        return self._out_cipher

    @property
    def can_read(self) -> bool:
        return self._stream.readable()

    @property
    def can_write(self) -> bool:
        return self._stream.writable()

    @property
    def can_seek(self) -> bool:
        return False

    def readable(self) -> bool:
        return self._stream.readable()

    def writable(self) -> bool:
        return self._stream.writable()

    def seekable(self) -> bool:
        return False

    def read_byte(self) -> int:
        if self._in_cipher is None:
            data = self._stream.read(1)
            return data[0] if data else -1
        if self._in_buf is None or self._in_pos >= len(self._in_buf):
            if not self._fill_in_buf():
                return -1
        value = self._in_buf[self._in_pos]
        self._in_pos += 1
        return value

    def read(self, *args):
        """Read(byte[] buffer, int offset, int count) -> int; read(size=-1) -> bytes the Python way."""
        if len(args) == 3:
            buffer, offset, count = args
            data = self._read_bytes(count)
            buffer[offset:offset + len(data)] = data
            return len(data)
        size = args[0] if args else -1
        if size is None or size < 0:
            chunks = []
            while True:
                chunk = self._read_bytes(8192)
                if not chunk:
                    return b"".join(chunks)
                chunks.append(chunk)
        return self._read_bytes(size)

    def readinto(self, b) -> int:
        data = self._read_bytes(len(b))
        b[:len(data)] = data
        return len(data)

    def _read_bytes(self, count: int) -> bytes:
        if self._in_cipher is None:
            return self._stream.read(count)
        out = bytearray()
        while len(out) < count:
            if self._in_buf is None or self._in_pos >= len(self._in_buf):
                if not self._fill_in_buf():
                    break
            take = min(count - len(out), len(self._in_buf) - self._in_pos)
            out += self._in_buf[self._in_pos:self._in_pos + take]
            self._in_pos += take
        return bytes(out)

    def _fill_in_buf(self) -> bool:
        if self._in_stream_ended:
            return False
        self._in_pos = 0
        while True:
            self._in_buf = self._read_and_process_block()
            if self._in_buf is None:
                return False
            if len(self._in_buf) > 0:
                return True

    def _read_and_process_block(self):
        block_size = self._in_cipher.get_block_size()
        read_size = 256 if block_size == 0 else block_size
        while True:
            block = self._stream.read(read_size)
            if not block:
                self._in_stream_ended = True
                final = self._in_cipher.do_final()
                return final if final is not None and len(final) > 0 else None
            processed = self._in_cipher.process_bytes(block, 0, len(block))
            if processed is not None and len(processed) > 0:
                return processed

    def write(self, *args):
        """Write(byte[] buffer, int offset, int count); write(b) the Python way."""
        if len(args) == 3:
            buffer, offset, count = args
        else:
            buffer, offset, count = args[0], 0, len(args[0])
        if self._out_cipher is None:
            self._stream.write(bytes(buffer[offset:offset + count]))
        else:
            data = self._out_cipher.process_bytes(buffer, offset, count)
            if data is not None:
                self._stream.write(bytes(data))
        return None if len(args) == 3 else count

    def write_byte(self, value: int) -> None:
        self.write(bytes([value & 0xFF]), 0, 1)

    def flush(self) -> None:
        if not self._released:
            self._stream.flush()

    def close(self) -> None:
        if self.closed:
            return
        if self._released:
            super().close()
            return
        try:
            if self._out_cipher is not None:
                data = self._out_cipher.do_final()
                self._stream.write(bytes(data))
            self._stream.flush()
            self._stream.close()
        finally:
            self._released = True
            super().close()

    def __del__(self) -> None:
        self._released = True
        super().__del__()
