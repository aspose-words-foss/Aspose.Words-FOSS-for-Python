from __future__ import annotations

from dotnet.globalization.compareoptions import CompareOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import NotSupportedException
    from dotnet.globalization import _collation
    from dotnet.globalization import _collationdata
    from dotnet.globalization import _collationordinal
    from dotnet.globalization import _errors
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _collation = _lazy_import(globals(), '_collation', 'dotnet.globalization', '_collation')
    _collationdata = _lazy_import(globals(), '_collationdata', 'dotnet.globalization', '_collationdata')
    _collationordinal = _lazy_import(globals(), '_collationordinal', 'dotnet.globalization', '_collationordinal')
    _errors = _lazy_import(globals(), '_errors', 'dotnet.globalization', '_errors')

INVALID_FLAG = "Value of flags is invalid."
ORDINAL_FLAG = "CompareOption.Ordinal cannot be used with other options."
OFFSET_LENGTH = "Offset and length must refer to a position in the string."
INDEX_LESS_OR_EQUAL = "Index was out of range. Must be non-negative and less than or equal to the size of the collection."
INDEX_LESS = "Index was out of range. Must be non-negative and less than the size of the collection."
COUNT = "Count must be positive and count must refer to a location within the string/array/collection."
UNSUPPORTED = ("CompareOptions.{0} is not supported by dotnet.globalization: culture-sensitive operations support only "
               "None, IgnoreCase and StringSort.")
IGNORE_FLAGS = (CompareOptions.IgnoreCase | CompareOptions.IgnoreSymbols | CompareOptions.IgnoreNonSpace |
                CompareOptions.IgnoreWidth | CompareOptions.IgnoreKanaType)
COMPARE_FLAGS = IGNORE_FLAGS | CompareOptions.StringSort | CompareOptions.NumericOrdering
CULTURE_FLAGS = IGNORE_FLAGS | CompareOptions.NumericOrdering
SUPPORTED_FLAGS = CompareOptions.IgnoreCase
NON_SPECIAL = frozenset("\t\v\f !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz"
                        "{|}~")


def _options_failed(options):
    return ArgumentException(ORDINAL_FLAG if options & CompareOptions.Ordinal else INVALID_FLAG, "options")


def _check_for_compare(options):
    if options & ~COMPARE_FLAGS and options not in (CompareOptions.Ordinal, CompareOptions.OrdinalIgnoreCase):
        raise _options_failed(options)


def _special(ch):
    return ch not in NON_SPECIAL


def _any_special(s):
    return any(ch not in NON_SPECIAL for ch in s)


def _lower_ascii(ch):
    return "a" <= ch <= "z"


def _upper_ascii(ch):
    return chr(ord(ch) - 0x20) if _lower_ascii(ch) else ch


def _span(s, start, count):
    return 0 <= start <= len(s) and 0 <= count <= len(s) - start


class CompareInfo:

    def __init__(self, row):
        self._row = row

    @property
    def name(self):
        return self._row["name"]

    @property
    def LCID(self):
        return self._row["lcid"]

    def _ascii_ordinal(self):
        name = self.name
        return name == "" or name == "en" or name.startswith("en-")

    def _table(self, options):
        flags = options & CULTURE_FLAGS
        if flags & ~SUPPORTED_FLAGS:
            raise NotSupportedException(UNSUPPORTED.format(CompareOptions(flags & ~SUPPORTED_FLAGS).name))
        base, ignore_case = _collationdata.variants(self.name)
        return _collationdata.table(ignore_case if flags else base)

    def compare(self, *args):
        if len(args) in (2, 3):
            return self._compare(args[0], args[1], args[2] if len(args) == 3 else CompareOptions.None_)
        if len(args) in (4, 5):
            string1, offset1, string2, offset2 = args[:4]
            return self._compare_range(string1, offset1, 0 if string1 is None else len(string1) - offset1,
                                       string2, offset2, 0 if string2 is None else len(string2) - offset2,
                                       args[4] if len(args) == 5 else CompareOptions.None_)
        return self._compare_range(*args[:6], args[6] if len(args) == 7 else CompareOptions.None_)

    def _compare(self, string1, string2, options):
        if string1 is None or string2 is None:
            _check_for_compare(options)
            return (0 if string2 is None else -1) if string1 is None else 1
        return self._compare_spans(string1, string2, options)

    def _compare_range(self, string1, offset1, length1, string2, offset2, length2, options):
        valid = ((offset1 == 0 and length1 == 0) if string1 is None else _span(string1, offset1, length1)) and \
            ((offset2 == 0 and length2 == 0) if string2 is None else _span(string2, offset2, length2))
        if not valid:
            for param, value in (("length1", length1), ("length2", length2), ("offset1", offset1), ("offset2", offset2)):
                if value < 0:
                    raise _errors.negative(param, value)
            if offset1 > (0 if string1 is None else len(string1)) - length1:
                raise ArgumentOutOfRangeException("string1", OFFSET_LENGTH)
            raise ArgumentOutOfRangeException("string2", OFFSET_LENGTH)
        if string1 is None or string2 is None:
            return self._compare(string1, string2, options)
        return self._compare_spans(string1[offset1:offset1 + length1], string2[offset2:offset2 + length2], options)

    def _compare_spans(self, string1, string2, options):
        if not options & ~COMPARE_FLAGS:
            if string1 == string2:
                return 0
            return _collation.compare(self._table(options), string1, string2)
        if options == CompareOptions.Ordinal:
            return _collationordinal.compare(string1, string2)
        if options == CompareOptions.OrdinalIgnoreCase:
            return _collationordinal.compare_ignore_case(string1, string2)
        raise _options_failed(options)

    def is_prefix(self, source, prefix, options=CompareOptions.None_):
        if source is None:
            raise ArgumentNullException("source")
        if prefix is None:
            raise ArgumentNullException("prefix")
        return self._affix(source, prefix, options, True)

    def is_suffix(self, source, suffix, options=CompareOptions.None_):
        if source is None:
            raise ArgumentNullException("source")
        if suffix is None:
            raise ArgumentNullException("suffix")
        return self._affix(source, suffix, options, False)

    def _affix(self, source, value, options, forward):
        if value == "":
            return True
        if not options & ~IGNORE_FLAGS:
            table = self._table(options)
            if self._ascii_ordinal() and not options & CompareOptions.IgnoreSymbols:
                ascii = self._ascii_prefix if forward else self._ascii_suffix
                found = ascii(source, value, options & CompareOptions.IgnoreCase)
                if found is not None:
                    return found
            return _collation.affix(table, value, source, forward)
        if options == CompareOptions.Ordinal:
            return source.startswith(value) if forward else source.endswith(value)
        if options == CompareOptions.OrdinalIgnoreCase:
            if forward:
                return _collationordinal.starts_with_ignore_case(source, value)
            return _collationordinal.ends_with_ignore_case(source, value)
        raise _options_failed(options)

    @staticmethod
    def _ascii_prefix(source, prefix, ignore_case):
        length = min(len(source), len(prefix))
        for i in range(length):
            a = source[i]
            b = prefix[i]
            if a >= "\x80" or b >= "\x80" or _special(a) or _special(b):
                return None
            if a == b or ignore_case and _upper_ascii(a) == _upper_ascii(b):
                continue
            if i < len(source) - 1 and source[i + 1] >= "\x80" or i < len(prefix) - 1 and prefix[i + 1] >= "\x80":
                return None
            return False
        if len(source) < len(prefix):
            b = prefix[length]
            return None if b >= "\x80" or _special(b) else False
        if len(source) > len(prefix):
            a = source[length]
            if a >= "\x80" or _special(a):
                return None
        return True

    @staticmethod
    def _ascii_suffix(source, suffix, ignore_case):
        length = min(len(source), len(suffix))
        for k in range(1, length + 1):
            a = source[-k]
            b = suffix[-k]
            if a >= "\x80" or b >= "\x80" or _special(a) or _special(b):
                return None
            if a == b or ignore_case and _upper_ascii(a) == _upper_ascii(b):
                continue
            if k < len(source) and source[-k - 1] >= "\x80" or k < len(suffix) and suffix[-k - 1] >= "\x80":
                return None
            return False
        if len(source) < len(suffix):
            b = suffix[len(suffix) - 1 - length]
            return None if b >= "\x80" or _special(b) else False
        if len(source) > len(suffix):
            a = source[len(source) - 1 - length]
            if a >= "\x80" or _special(a):
                return None
        return True

    def index_of(self, source, value, *args):
        if args and isinstance(args[-1], CompareOptions):
            options = args[-1]
            args = args[:-1]
        else:
            options = CompareOptions.None_
        if source is None:
            raise ArgumentNullException("source")
        if value is None:
            raise ArgumentNullException("value")
        if not args:
            return self._index_of(source, value, options, True)
        start = args[0]
        count = args[1] if len(args) > 1 else len(source) - start
        if not _span(source, start, count):
            if not 0 <= start <= len(source):
                raise ArgumentOutOfRangeException("startIndex", INDEX_LESS_OR_EQUAL)
            raise ArgumentOutOfRangeException("count", COUNT)
        result = self._index_of(source[start:start + count], value, options, True)
        return result + start if result >= 0 else result

    def last_index_of(self, source, value, *args):
        if args and isinstance(args[-1], CompareOptions):
            options = args[-1]
            args = args[:-1]
        else:
            options = CompareOptions.None_
        if source is None:
            raise ArgumentNullException("source")
        if value is None:
            raise ArgumentNullException("value")
        if not args:
            return self._index_of(source, value, options, False)
        start = args[0]
        count = args[1] if len(args) > 1 else start + 1
        while not 0 <= start < len(source):
            if start == -1 and len(source) == 0:
                count = 0
                break
            if start != len(source):
                raise ArgumentOutOfRangeException("startIndex", INDEX_LESS)
            start -= 1
            if count > 0:
                count -= 1
        start = start - count + 1
        if not _span(source, start, count):
            raise ArgumentOutOfRangeException("count", COUNT)
        result = self._index_of(source[start:start + count], value, options, False)
        return result + start if result >= 0 else result

    def _index_of(self, source, value, options, forward):
        if not options & ~IGNORE_FLAGS:
            if value == "":
                return 0 if forward else len(source)
            table = self._table(options)
            if self._ascii_ordinal() and not options & CompareOptions.IgnoreSymbols:
                found = self._ascii_index(source, value, options & CompareOptions.IgnoreCase, forward)
                if found is not None:
                    return found
            return self._icu_index(table, source, value, forward)
        if options == CompareOptions.Ordinal:
            return source.find(value) if forward else source.rfind(value)
        if options == CompareOptions.OrdinalIgnoreCase:
            return _collationordinal.index_of_ignore_case(source, value, forward)
        raise ArgumentException(INVALID_FLAG, "options")

    @staticmethod
    def _ascii_index(source, value, ignore_case, forward):
        if _any_special(value):
            return None
        if len(value) > len(source):
            return None if _any_special(source) else -1
        if forward:
            starts = range(0, len(source) - len(value) + 1)
        else:
            starts = range(len(source) - len(value), -1, -1)
        for i in starts:
            matched = True
            for k in range(len(value)):
                a = source[i + k]
                b = value[k]
                if a >= "\x80" or _special(a):
                    return None
                if a == b or ignore_case and _upper_ascii(a) == _upper_ascii(b):
                    continue
                if i + k < len(source) - 1 and source[i + k + 1] >= "\x80":
                    return None
                matched = False
                break
            if matched:
                if i + len(value) < len(source) and source[i + len(value)] >= "\x80":
                    return None
                return i
        if ignore_case:
            rest = source[len(source) - len(value) + 1:] if forward else source[:len(source) - len(value)]
            if _any_special(rest):
                return None
        return -1

    @staticmethod
    def _icu_index(table, source, value, forward):
        if source == "":
            return 0 if _collation.compare(table, value, source) == 0 else -1
        result, length = _collation.search(table, value, source, forward)
        if not forward and result >= 0 and length == 0 and \
                _collationordinal.utf16_length(source[:result]) >= _collationordinal.utf16_length(source) - 2:
            return len(source)
        return result

    def equals(self, value):
        return isinstance(value, CompareInfo) and self.name == value.name

    def get_hash_code(self):
        return hash(self.name)

    def to_string(self):
        return "CompareInfo - " + self.name

    def __eq__(self, other):
        return self.equals(other)

    def __hash__(self):
        return self.get_hash_code()

    def __str__(self):
        return self.to_string()
