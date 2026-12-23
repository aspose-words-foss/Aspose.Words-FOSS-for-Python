from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

NON_NEGATIVE = "Non-negative number required."
INDEX_COUNT = "Index and count must refer to a location within the buffer."
INDEX_RANGE = "Index was out of range. Must be non-negative and less than or equal to the size of the collection."
ARRAY_NULL = "Array cannot be null."
TOO_MANY_CHARS = "Too many characters. The resulting number of bytes is larger than what can be returned as an int."
TOO_MANY_BYTES = "Too many bytes. The resulting number of chars is larger than what can be returned as an int."
INT_MAX = 0x7FFFFFFF


def null(param, array=False):
    return ArgumentNullException(param, ARRAY_NULL if array else None)


def negative(param, value, plain):
    if plain:
        return ArgumentOutOfRangeException(param, NON_NEGATIVE)
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be a non-negative value.")


def greater(param, value, other):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be less than or equal to '{other}'.")


def out_of_buffer(param):
    return ArgumentOutOfRangeException(param, INDEX_COUNT)


def out_of_range(param):
    return ArgumentOutOfRangeException(param, INDEX_RANGE)


def overflow(param, chars):
    return ArgumentOutOfRangeException(param, TOO_MANY_CHARS if chars else TOO_MANY_BYTES)


def too_small(encoding, what):
    if what == "bytes":
        head = "The output byte buffer is too small to contain the encoded data"
        fallback = encoding.encoder_fallback
    else:
        head = "The output char buffer is too small to contain the decoded characters"
        fallback = encoding.decoder_fallback
    name = getattr(type(fallback), "dotnet_name", type(fallback).__qualname__)
    if encoding._nls:
        return ArgumentException(f"{head}, encoding '{encoding.encoding_name}' fallback '{name}'.", what)
    return ArgumentException(f"{head}, encoding codepage '{encoding.code_page}' and fallback '{name}'.", what)
