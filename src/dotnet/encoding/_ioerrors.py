from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import ObjectDisposedException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ObjectDisposedException = _lazy_import(globals(), 'ObjectDisposedException', 'dotnet.exceptions', 'ObjectDisposedException')

STREAM_CLOSED = "Cannot access a closed Stream."
FILE_CLOSED = "Cannot access a closed file."
READER_CLOSED = "Cannot read from a closed TextReader."
WRITER_CLOSED = "Cannot write to a closed TextWriter."
NOT_READABLE = "Stream was not readable."
NOT_WRITABLE = "Stream was not writable."
UNREADABLE = "Stream does not support reading."
UNSEEKABLE = "Stream does not support seeking."
UNWRITABLE = "Stream does not support writing."
OFF_LEN = ("Offset and length were out of bounds for the array or count is greater than the number of elements "
           "from index to the end of the source collection.")
INDEX_COUNT = "Index and count must refer to a location within the buffer."
NON_NEGATIVE = "Non-negative number required."
END_OF_STREAM = "Unable to read beyond the end of the stream."
BAD_7_BIT = "Too many bytes in what should have been a 7-bit encoded integer."
STRING_LENGTH = "BinaryReader encountered an invalid string length of {0} characters."
SURROGATE = ("Unicode surrogate characters must be written out as pairs together in the same call, not "
             "individually. Consider passing in a character array instead.")
SEEK_BEFORE = "An attempt was made to move the position before the beginning of the stream."
STREAM_LENGTH = "Stream length must be non-negative and less than 2^31 - 1 - origin."
SMALL_CAPACITY = "capacity was less than the current size."
NOT_EXPANDABLE = "Memory stream is not expandable."
BUFFER_HIDDEN = "MemoryStream's internal buffer cannot be accessed."
SEEK_ORIGIN = "Invalid seek origin."
TOO_LONG = "Stream was too long."
EMPTY = "The value cannot be an empty string."
MISSING_FILE = "Could not find file '{0}'."
MISSING_PART = "Could not find a part of the path '{0}'."
DENIED = "Access to the path '{0}' is denied."
INT_MAX = 0x7FFFFFFF


def negative(param, value):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be a non-negative value.")


def not_positive(param, value):
    return ArgumentOutOfRangeException(param, value, f"{param} ('{value}') must be a non-negative and non-zero value.")


def closed_stream(name=None):
    return ObjectDisposedException(name, STREAM_CLOSED)


def check_path(path):
    if path is None:
        raise ArgumentNullException("path")
    if path == "":
        raise ArgumentException(EMPTY, "path")


def check_array(buffer, index, count, name="buffer"):
    if buffer is None:
        raise ArgumentNullException(name)
    if index < 0:
        raise negative("index", index)
    if count < 0:
        raise negative("count", count)
    if len(buffer) - index < count:
        raise ArgumentException(OFF_LEN)


def check_buffer(buffer, offset, count):
    if buffer is None:
        raise ArgumentNullException("buffer")
    if offset < 0:
        raise ArgumentOutOfRangeException("offset", NON_NEGATIVE)
    if count < 0 or count > len(buffer) - offset:
        raise ArgumentOutOfRangeException("count", OFF_LEN)
