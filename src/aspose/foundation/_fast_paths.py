"""Fast paths of the port's readers."""
from __future__ import annotations

import os
import re

_OFF = ("0", "off", "false", "no")

ENABLED: bool = os.environ.get("ASPOSE_WORDS_FOSS_FAST_PATHS", "").strip().lower() not in _OFF


def set_enabled(flag: bool) -> bool:
    """Turn every fast path on (True) or off (False)."""
    global ENABLED
    previous = ENABLED
    ENABLED = bool(flag)
    return previous


simple_number = re.compile(r"[+-]?[0-9]{1,15}(?:\.[0-9]{1,15})?", re.ASCII).fullmatch


class _Declined:
    __slots__ = ()

    def __repr__(self) -> str:
        return "DECLINED"


# Returned by a fast path that declines: the block then runs the port's function.
DECLINED = _Declined()

_AnyXmlReader = None
_XmlTextReader = None
_Attr = None
_reader_types: dict = {}


def _bind_xml() -> None:
    global _AnyXmlReader, _XmlTextReader, _Attr
    from dotnet.xml.xmltextreader import XmlTextReader, _Attr as Attr
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    _AnyXmlReader, _XmlTextReader, _Attr = AnyXmlReader, XmlTextReader, Attr


def _reader_ok(t: type) -> bool:
    """Whether readers of class *t* match attributes as ``AnyXmlReader.read_attribute`` expects."""
    ok = _reader_types.get(t)
    if ok is None:
        if _AnyXmlReader is None:
            _bind_xml()
        base = _AnyXmlReader
        ok = _reader_types[t] = issubclass(t, base) and all(
            getattr(t, n) is getattr(base, n) for n in ("get_name_internal", "local_name"))
    return ok


def element_attribute(reader, name, default):
    """``AnyXmlReader.read_attribute(reader, name, default)`` for a reader on an element, else ``DECLINED``."""
    if _reader_types.get(type(reader)) is not True and not _reader_ok(type(reader)):
        return DECLINED
    if reader._AnyXmlReader__use_full_element_name is not False:
        return DECLINED
    inner = reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader or inner._view is not None or inner._at != -1:
        return DECLINED
    for a in inner._attrs:
        if a.local == name:
            return a.value
    return default


def read_attribute(reader, name, default):
    """Fast path of ``AnyXmlReader.read_attribute``."""
    if _reader_types.get(type(reader)) is not True and not _reader_ok(type(reader)):
        return DECLINED
    if reader._AnyXmlReader__use_full_element_name is not False:
        return DECLINED
    inner = reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader:
        return DECLINED
    view = inner._view
    attrs = inner._attrs
    if view is None:
        if inner._at != -1:
            return DECLINED
        for a in attrs:
            if a.local == name:
                return a.value
        return default
    at = inner._at
    if type(view) is not _Attr or type(at) is not int or not 0 <= at < len(attrs) or attrs[at] is not view:
        return DECLINED
    result = default
    for i in range(at + 1, len(attrs)):
        a = attrs[i]
        if a.local == name:
            result = a.value
            break
    inner._at = -1
    inner._view = None
    return result


_ELEMENT = 1
_END_ELEMENT = 15
from dotnet.xml._fast_xml import GAPPY as _GAPPY, SKIP as _SKIP_WHITESPACE  # noqa: E402


def next_child(inner, parent: str) -> bool:
    """``AnyXmlReader.read_child(parent)`` of a reader whose ``XmlTextReader`` is *inner*."""
    if inner._view is not None:
        inner._at = -1
        inner._view = None
    if inner._empty and inner._local == parent:
        return False
    if id(inner) not in _GAPPY:
        while inner.read():
            t = inner._type
            if t == _ELEMENT:
                return True
            if t == _END_ELEMENT and inner._local == parent:
                return False
        return False
    d = inner.__dict__
    previous = d.get(_SKIP_WHITESPACE)
    d[_SKIP_WHITESPACE] = True
    try:
        while inner.read():
            t = inner._type
            if t == _ELEMENT:
                return True
            if t == _END_ELEMENT and inner._local == parent:
                return False
        return False
    finally:
        if previous is None:
            d.pop(_SKIP_WHITESPACE, None)
        else:
            d[_SKIP_WHITESPACE] = previous


_TEXT = 3
_CDATA = 4
_SIGNIFICANT_WHITESPACE = 14


def next_text_child(inner, parent: str) -> bool:
    """``AnyXmlReader.read_child_with_text_values(parent, TextAndSignificant)`` on *inner*."""
    if inner._view is not None:
        inner._at = -1
        inner._view = None
    if inner._empty and inner._local == parent:
        return False
    while inner.read():
        t = inner._type
        if t == _ELEMENT or t == _TEXT or t == _SIGNIFICANT_WHITESPACE or t == _CDATA:
            return True
        if t == _END_ELEMENT and inner._local == parent:
            return False
    return False


_WHITESPACE = 13
_STRING_NODES = (_TEXT, _CDATA, _WHITESPACE, _SIGNIFICANT_WHITESPACE)
_Interactive = None


def ignore_element(inner) -> None:
    """``AnyXmlReader.ignore_element()`` on *inner*."""
    if inner._view is not None:
        inner._at = -1
        inner._view = None
    if inner._empty:
        return
    name = inner._local
    while not (inner._type == _END_ELEMENT and inner._local == name):
        inner.read()
        if inner._type == _ELEMENT:
            inner.skip()


def read_string(inner):
    """``XmlTextReader.read_string()`` of *inner* on an element just reached with ``next_child``."""
    global _Interactive
    if _Interactive is None:
        from dotnet.xml.readstate import ReadState
        _Interactive = ReadState.Interactive
    if inner._state != _Interactive or inner._view is not None or inner._type != _ELEMENT:
        return DECLINED
    if inner._empty:
        return ""
    if not inner.read():
        from dotnet.exceptions import InvalidOperationException
        from dotnet.xml import _messages
        raise InvalidOperationException(_messages.XML_INVALID_OPERATION)
    t = inner._type
    if t == _END_ELEMENT:
        return ""
    result = ""
    while t in _STRING_NODES:
        result += inner._value
        if not inner.read():
            break
        t = inner._type
    return result


def plain_inner(reader):
    """The ``XmlTextReader`` of *reader* when the package part paths may walk it, else None."""
    if _AnyXmlReader is None:
        _bind_xml()
    if type(reader) is not _AnyXmlReader or reader._AnyXmlReader__use_full_element_name is not False:
        return None
    inner = reader._AnyXmlReader__reader
    if type(inner) is not _XmlTextReader or inner._view is not None:
        return None
    return inner
