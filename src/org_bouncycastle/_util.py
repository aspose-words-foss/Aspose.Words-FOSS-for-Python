"""C# array semantics for byte[]: bytearray (or a list of int) as a mutable buffer."""
from __future__ import annotations

from dotnet.encoding import _fast_switch
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle._exceptions import DataLengthException
    from org_bouncycastle._exceptions import OutputLengthException
else:
    DataLengthException = _lazy_import(globals(), 'DataLengthException', 'org_bouncycastle._exceptions', 'DataLengthException')
    OutputLengthException = _lazy_import(globals(), 'OutputLengthException', 'org_bouncycastle._exceptions', 'OutputLengthException')


def is_array(value) -> bool:
    return isinstance(value, (bytes, bytearray, memoryview, list, tuple))


def as_bytes(data, off: int = 0, length: int | None = None) -> bytes:
    if (type(off) is int and off == 0 and type(data) in (list, bytearray)
            and (length is None or (type(length) is int and length == len(data))) and _fast_switch.enabled()):
        return bytes(data)
    return _as_bytes_port(data, off, length)

def _as_bytes_port(data, off: int = 0, length: int | None = None) -> bytes:
    if data is None:
        raise ValueError("Value cannot be null.")
    if length is None:
        length = len(data) - off
    if off < 0 or length < 0 or off + length > len(data):
        raise ValueError("Offset and length were out of bounds for the array.")
    return bytes(data[off:off + length])


def array_copy(src, src_off: int, dst, dst_off: int, length: int) -> None:
    """Array.Copy: copies without changing the destination's length; going out of bounds is an error."""
    if length < 0 or src_off < 0 or dst_off < 0:
        raise ValueError("Non-negative number required.")
    if src_off + length > len(src) or dst_off + length > len(dst):
        raise ValueError("Source array was not long enough. Check srcIndex and length, "
                         "and the array's lower bounds.")
    dst[dst_off:dst_off + length] = bytes(src[src_off:src_off + length])


def check_data_length(buf, off: int, length: int, message: str) -> None:
    if off > len(buf) - length:
        raise DataLengthException(message)


def check_output_length(buf, off: int, length: int, message: str) -> None:
    if buf is None or off > len(buf) - length:
        raise OutputLengthException(message)


def clear(buf, off: int = 0, length: int | None = None) -> None:
    if length is None:
        length = len(buf) - off
    for i in range(off, off + length):
        buf[i] = 0


def unpack_int_be(value: int, length: int) -> bytes:
    return value.to_bytes(length, "big")


def snake(name: str) -> str:
    """The package's naming rule: GetIV -> get_iv, ToByteArrayUnsigned -> to_byte_array_unsigned."""
    import re
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name).lower()


def alias_fields(cls, *names: str) -> None:
    """Static fields with C# names are also given a name by the package's rule."""
    for name in names:
        setattr(cls, snake(name), getattr(cls, name))
