from __future__ import annotations
import functools
import inspect
import io
from types import FunctionType


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import NotSupportedException
    from dotnet.encoding import _ioerrors
    from dotnet.encoding import _streamio
else:
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _ioerrors = _lazy_import(globals(), '_ioerrors', 'dotnet.encoding', '_ioerrors')
    _streamio = _lazy_import(globals(), '_streamio', 'dotnet.encoding', '_streamio')

COPY_BUFFER = 81920
ADAPTED = "__dotnet_adapted__"
VARIADIC = inspect.CO_VARARGS | inspect.CO_VARKEYWORDS


def _required(fn):
    code = fn.__code__
    if code.co_flags & VARIADIC:
        return -1
    return code.co_argcount - len(fn.__defaults__ or ()) - 1


def _read_some(self, cs, size):
    buffer = [0] * size
    n = cs(self, buffer, 0, size)
    return bytes(buffer[:n])


def _read(cs):
    @functools.wraps(cs)
    def read(self, *args, **kwargs):
        if len(args) + len(kwargs) >= 3:
            return cs(self, *args, **kwargs)
        size = args[0] if args else kwargs.get("size", -1)
        if size is not None and size >= 0:
            return _read_some(self, cs, size)
        parts = []
        while True:
            chunk = _read_some(self, cs, COPY_BUFFER)
            if not chunk:
                return b"".join(parts)
            parts.append(chunk)
    return read


def _write(cs):
    @functools.wraps(cs)
    def write(self, *args, **kwargs):
        if len(args) + len(kwargs) >= 3:
            return cs(self, *args, **kwargs)
        data = bytes(args[0] if args else kwargs["b"])
        cs(self, list(data), 0, len(data))
        return len(data)
    return write


def _seek(cs):
    @functools.wraps(cs)
    def seek(self, offset, *args, **kwargs):
        if not args:
            args = (kwargs.pop("whence", kwargs.pop("origin", io.SEEK_SET)),)
        return cs(self, offset, *args, **kwargs)
    return seek


def _dispose(cs):
    @functools.wraps(cs)
    def dispose(self, *args, **kwargs):
        if args or kwargs:
            return cs(self, *args, **kwargs)
        self.close()
        return None
    return dispose


SHAPES = {"read": (3, _read), "write": (3, _write), "seek": (2, _seek), "dispose": (1, _dispose)}


class Stream:

    dotnet_name = "System.IO.Stream"

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        for name, (arity, adapt) in SHAPES.items():
            own = cls._own(name)
            if own is not None and _required(own) == arity:
                adapted = adapt(own)
                setattr(adapted, ADAPTED, True)
                setattr(cls, name, adapted)

    @classmethod
    def _own(cls, name):
        for klass in cls.__mro__:
            if klass is Stream or (klass is not cls and issubclass(klass, Stream)):
                return None
            own = klass.__dict__.get(name)
            if own is not None:
                return own if isinstance(own, FunctionType) and not getattr(own, ADAPTED, False) else None
        return None

    @property
    def can_read(self):
        return False

    @property
    def can_seek(self):
        return False

    @property
    def can_write(self):
        return False

    @property
    def can_timeout(self):
        return False

    @property
    def length(self):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)

    @property
    def position(self):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)

    @position.setter
    def position(self, value):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)

    @property
    def closed(self):
        return getattr(self, "_Stream__closed", False)

    @closed.setter
    def closed(self, value):
        self.__closed = bool(value)

    def read(self, *args, **kwargs):
        raise NotSupportedException(_ioerrors.UNREADABLE)

    def write(self, *args, **kwargs):
        raise NotSupportedException(_ioerrors.UNWRITABLE)

    def seek(self, offset, origin=io.SEEK_SET):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)

    def set_length(self, value):
        raise NotSupportedException(_ioerrors.UNSEEKABLE)

    def flush(self):
        pass

    def read_byte(self):
        data = self.read(1)
        return data[0] if data else -1

    def write_byte(self, value):
        self.write(bytes((value & 0xFF,)))

    def copy_to(self, destination, bufferSize=COPY_BUFFER):
        while True:
            data = self.read(bufferSize)
            if not data:
                return
            _streamio.write(destination, data)

    def close(self):
        self.dispose(True)
        self.__closed = True

    def dispose(self, disposing=None):
        if disposing is None:
            self.close()

    def readable(self):
        return not self.closed and bool(self.can_read)

    def writable(self):
        return not self.closed and bool(self.can_write)

    def seekable(self):
        return not self.closed and bool(self.can_seek)

    def tell(self):
        return self.position

    def readinto(self, b):
        data = self.read(len(b))
        b[:len(data)] = data
        return len(data)

    def readall(self):
        return self.read(-1)

    def truncate(self, size=None):
        size = self.position if size is None else size
        self.set_length(size)
        return size

    def isatty(self):
        return False

    def fileno(self):
        raise io.UnsupportedOperation("fileno")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
        return False


io.RawIOBase.register(Stream)
