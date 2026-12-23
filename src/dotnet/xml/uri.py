from __future__ import annotations

import os
import re
from enum import IntEnum

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import UriFormatException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    UriFormatException = _lazy_import(globals(), 'UriFormatException', 'dotnet.exceptions', 'UriFormatException')

_AUTHORITY = 0x1
_OPTIONAL_AUTHORITY = 0x2
_QUERY = 0x20
_FRAGMENT = 0x40
_EMPTY_HOST = 0x80
_MAILTO = 0x4000
_DOS = 0x100000
_CONVERT = 0x400000
_COMPRESS = 0x800000
_FILE_PATH = 0x1000000
_UNESCAPE_DOTS = 0x2000000
_FILE = 0x8000000

_HTTP = _AUTHORITY | _QUERY | _FRAGMENT | _CONVERT | _COMPRESS | _FILE_PATH
_SCHEMES = {
    "http": (80, _HTTP),
    "https": (443, _HTTP),
    "ws": (80, _HTTP),
    "wss": (443, _HTTP),
    "ftp": (21, _AUTHORITY | _FRAGMENT | _CONVERT | _COMPRESS | _FILE_PATH),
    "file": (-1, _AUTHORITY | _EMPTY_HOST | _FRAGMENT | _QUERY | _DOS | _COMPRESS | _FILE_PATH | _UNESCAPE_DOTS | _FILE),
    "gopher": (70, _AUTHORITY | _FRAGMENT),
    "nntp": (119, _AUTHORITY | _FRAGMENT),
    "news": (-1, _FRAGMENT),
    "uuid": (-1, _FRAGMENT),
    "mailto": (25, _EMPTY_HOST | _FRAGMENT | _QUERY | _MAILTO),
    "telnet": (23, _AUTHORITY | _FRAGMENT),
    "ldap": (389, _AUTHORITY | _EMPTY_HOST | _QUERY | _FRAGMENT),
    "net.tcp": (808, _AUTHORITY | _QUERY | _FRAGMENT | _CONVERT | _COMPRESS | _FILE_PATH | _UNESCAPE_DOTS),
    "net.pipe": (-1, _AUTHORITY | _QUERY | _FRAGMENT | _CONVERT | _COMPRESS | _FILE_PATH | _UNESCAPE_DOTS),
}
_UNKNOWN = (-1, _OPTIONAL_AUTHORITY | _EMPTY_HOST | _QUERY | _FRAGMENT | _DOS | _CONVERT | _COMPRESS)

_SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]*")
_ESCAPE = re.compile(r"%[0-9A-Fa-f]{2}")
_ESCAPES = re.compile(r"(?:%[0-9A-Fa-f]{2})+")
_DOTS_AND_SLASHES = re.compile(r"%(2[Ee]|2[Ff]|5[Cc])")
_DOTS_AND_SLASH = re.compile(r"%(2[Ee]|2[Ff])")
_SHOWN_ESCAPE = re.compile(r"%(?=2[Ff]|5[Cc])")
_HOST = re.compile(r"(?:[\w\-]+(?:\.[\w\-]+)*\.?)?")
_UNRESERVED = frozenset("-.0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ_abcdefghijklmnopqrstuvwxyz~")
_RESERVED = frozenset("!#$&'()*+,/:;=?@[]")
_NOT_SAFE = frozenset(";/?:@&=+$,#[]!'()*%\\")
_PATH_KEEP = (_UNRESERVED | _RESERVED) - frozenset("#?")
_QUERY_KEEP = (_UNRESERVED | _RESERVED) - frozenset("#")
_FRAGMENT_KEEP = _UNRESERVED | _RESERVED
_WS = " \t\r\n"

_EMPTY = "Invalid URI: The URI is empty."
_FORMAT = "Invalid URI: The format of the URI could not be determined."
_DOS_PATH = "Invalid URI: A Dos path must be rooted, for example, 'c:\\\\'."
_HOSTNAME = "Invalid URI: The hostname could not be parsed."
_PORT = "Invalid URI: Invalid port specified."
_AUTHORITY_HOST = "Invalid URI: The Authority/Host could not be parsed."
_RELATIVE = "This operation is not supported for a relative URI."
_NOT_RELATIVE = "A relative URI cannot be created because the 'uriString' parameter represents an absolute URI."


class UriKind(IntEnum):

    RelativeOrAbsolute = 0
    Absolute = 1
    Relative = 2


class _Relative(Exception):

    def __init__(self, message: str = _FORMAT) -> None:
        super().__init__(message)
        self.message = message


def _decode_run(run: str, keep) -> str:
    data = [int(run[i + 1:i + 3], 16) for i in range(0, len(run), 3)]
    out = []
    i = 0
    while i < len(data):
        b = data[i]
        if b < 0x80:
            ch = chr(b)
            out.append(run[i * 3:i * 3 + 3] if keep(ch) else ch)
            i += 1
            continue
        size = 2 if 0xC2 <= b <= 0xDF else 3 if 0xE0 <= b <= 0xEF else 4 if 0xF0 <= b <= 0xF4 else 0
        if size and i + size <= len(data):
            try:
                ch = bytes(data[i:i + size]).decode("utf-8")
            except UnicodeDecodeError:
                ch = None
            if ch is not None and not 0x80 <= ord(ch) <= 0x9F:
                out.append(ch)
                i += size
                continue
        out.append(run[i * 3:i * 3 + 3])
        i += 1
    return "".join(out)


def _fix(text: str) -> str:
    text = _iri(text)
    if "%" not in text:
        return text
    return "".join("%25" if ch == "%" and not _ESCAPE.match(text, i) else ch for i, ch in enumerate(text))


def _iri(text: str) -> str:
    if "%" not in text:
        return text
    return _ESCAPES.sub(lambda m: _decode_run(m.group(0), lambda ch: ch not in _UNRESERVED), text)


def _safe(text: str) -> str:
    if "%" not in text:
        return text
    return _ESCAPES.sub(lambda m: _decode_run(m.group(0), lambda ch: ch in _NOT_SAFE or ch < " " or ch == "\x7f"),
                        text)


def _unescape(text: str) -> str:
    if "%" not in text:
        return text
    return _ESCAPES.sub(lambda m: _decode_run(m.group(0), lambda ch: False), text)


def _escape(text: str, keep: frozenset, literal_percent: bool = False) -> str:
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "%":
            if not literal_percent and _ESCAPE.match(text, i):
                out.append(text[i:i + 3])
                i += 3
                continue
            out.append("%25")
        elif ch in keep:
            out.append(ch)
        else:
            out.append("".join(f"%{b:02X}" for b in ch.encode("utf-8", "surrogatepass")))
        i += 1
    return "".join(out)


def _compress(path: str, convert: bool, as_file: bool) -> str:
    if not path:
        return path
    span = path.replace("\\", "/") if convert else path
    removed: list[tuple[int, int]] = []
    slash_count = 0
    last_slash = 0
    dot_count = 0
    remove_segments = 0
    for i in range(len(span) - 1, -1, -1):
        ch = span[i]
        if ch == "/":
            slash_count += 1
        else:
            if slash_count > 1:
                last_slash = i + 1
            slash_count = 0
        if ch == ".":
            dot_count += 1
            continue
        if dot_count:
            skip = as_file and (dot_count > 2 or ch != "/")
            if not skip and ch == "/":
                if ((last_slash == i + dot_count + 1 or (last_slash == 0 and i + dot_count + 1 == len(span)))
                        and dot_count <= 2):
                    removed.append((i + 1, dot_count + (0 if last_slash == 0 else 1)))
                    last_slash = i
                    if dot_count == 2:
                        remove_segments += 1
                    dot_count = 0
                    continue
            dot_count = 0
        if ch == "/":
            if remove_segments:
                remove_segments -= 1
                removed.append((i + 1, last_slash - i))
            last_slash = i
    if as_file and slash_count <= 1:
        if remove_segments and span[0] != "/":
            removed.append((0, last_slash + 1))
        elif dot_count and (last_slash == dot_count or (last_slash == 0 and dot_count == len(span))):
            removed.append((0, dot_count + (0 if last_slash == 0 else 1)))
    if not removed:
        return span
    out = []
    read = 0
    for start, length in reversed(removed):
        if read < start:
            out.append(span[read:start])
        read = max(read, start + length)
    out.append(span[read:])
    return "".join(out)


def _full_path(path: str) -> str:
    if not path.startswith("/"):
        path = os.getcwd().rstrip("/") + "/" + path
    parts: list[str] = []
    for segment in path.split("/"):
        if segment in ("", "."):
            continue
        if segment == "..":
            if parts:
                parts.pop()
            continue
        parts.append(segment)
    full = "/" + "/".join(parts)
    if path.endswith("/") and parts:
        full += "/"
    return full


class Uri:

    dotnet_name = "System.Uri"

    def __init__(self, uriString: str, uriKind: UriKind = UriKind.Absolute) -> None:
        self._original = uriString
        self._absolute = False
        self._relative = uriString
        self._scheme = ""
        self._flags = 0
        self._user = ""
        self._host = ""
        self._port = ""
        self._path = ""
        self._query = ""
        self._fragment = ""
        self._implicit = False
        self._unc = False
        self._dos = False
        self._unix = False
        self._literal = ""
        try:
            self._parse(uriString, uriKind)
        except _Relative as relative:
            if uriKind == UriKind.Absolute:
                raise UriFormatException(relative.message) from None
            self._relative_to(uriString)
            return
        if uriKind == UriKind.Relative:
            if not self._implicit:
                raise UriFormatException(_NOT_RELATIVE)
            self._relative_to(uriString)

    def _relative_to(self, text: str) -> None:
        self._absolute = False
        self._relative = _iri(text)
        self._scheme = self._host = self._port = self._user = self._path = self._query = self._fragment = ""
        self._literal = ""
        self._flags = 0
        self._implicit = self._unc = self._dos = self._unix = False

    def _parse(self, text: str, kind: UriKind) -> None:
        body = text.strip(_WS)
        if not body:
            raise _Relative(_EMPTY)
        if body[0] == "/" and (len(body) == 1 or body[1] not in "/\\"):
            if kind != UriKind.Absolute:
                raise _Relative()
            self._implicit_file(body, unix=True)
            return
        if body[0] in "/\\" and len(body) > 1 and body[1] in "/\\":
            if kind != UriKind.Absolute and body[0] == "/":
                raise _Relative()
            self._implicit_file(body, unc=True)
            return
        if len(body) >= 2 and body[1] in ":|":
            if body[0].isascii() and body[0].isalpha():
                if len(body) > 2 and body[2] in "\\/":
                    self._implicit_file(body, dos=True)
                    return
                raise UriFormatException(_DOS_PATH)
            raise _Relative()
        colon = body.find(":")
        if colon <= 0 or len(body) < 3:
            raise _Relative()
        scheme = body[:colon]
        if _SCHEME.fullmatch(scheme) is None:
            raise _Relative()
        self._explicit(scheme.lower(), body[colon + 1:])

    def _implicit_file(self, path: str, unix: bool = False, unc: bool = False, dos: bool = False) -> None:
        self._absolute = True
        self._implicit = True
        self._scheme = "file"
        self._flags = _SCHEMES["file"][1]
        literal = _iri(path)
        if unix:
            self._unix = True
            self._literal = _compress(literal, False, True)
        elif unc:
            literal = literal.replace("\\", "/").lstrip("/")
            end = literal.find("/")
            host, path = (literal, "/") if end < 0 else (literal[:end], literal[end:])
            if not host or not _HOST.fullmatch(host):
                raise UriFormatException(_HOSTNAME)
            self._unc = True
            self._host = host.lower()
            self._literal = _compress(path, False, True)
        else:
            literal = literal.replace("\\", "/")
            self._dos = True
            self._literal = "/" + literal[:2] + _compress(literal[2:], False, True)
        self._path = self._literal

    def _explicit(self, scheme: str, rest: str) -> None:
        port, flags = _SCHEMES.get(scheme, _UNKNOWN)
        self._absolute = True
        self._scheme = scheme
        self._flags = flags
        authority = None
        if flags & _FILE:
            if rest[:2] in ("//", "\\\\", "/\\", "\\/"):
                authority, rest = _split_authority(rest[2:], True)
            elif rest[:1] in ("/", "\\"):
                authority = ""
            else:
                raise _Relative(_AUTHORITY_HOST)
        elif flags & _AUTHORITY:
            if not rest.startswith("//"):
                raise _Relative(_AUTHORITY_HOST)
            authority, rest = _split_authority(rest[2:], bool(flags & _CONVERT))
        elif flags & _OPTIONAL_AUTHORITY and rest.startswith("//"):
            authority, rest = _split_authority(rest[2:], True)
        elif flags & _MAILTO:
            authority, rest = _split_authority(rest, False)
        if authority is not None:
            self._authority(authority, port)
        path, query, fragment = rest, "", ""
        if flags & _FRAGMENT and "#" in path:
            path, fragment = path.split("#", 1)
        if flags & _QUERY and "?" in path:
            path, query = path.split("?", 1)
            query = "?" + query
        path = _fix(path)
        if flags & _UNESCAPE_DOTS:
            pattern = _DOTS_AND_SLASHES if flags & _CONVERT else _DOTS_AND_SLASH
            path = pattern.sub(lambda m: chr(int(m.group(1), 16)), path)
        if flags & _FILE and authority == "" and path.startswith("\\"):
            path = "/" + path.lstrip("\\")
        if flags & _CONVERT:
            path = path.replace("\\", "/")
        if flags & _FILE and len(path) >= 3 and path[0] == "/" and path[1].isalpha() and path[2] in ":|":
            self._dos = True
        if authority is not None and flags & (_AUTHORITY | _FILE) and not path:
            path = "/"
        if flags & _COMPRESS:
            head = 3 if self._dos else 0
            path = path[:head] + _compress(path[head:], bool(flags & _CONVERT), bool(flags & _FILE_PATH))
        self._path = path
        self._query = _fix(query)
        self._fragment = "#" + _fix(fragment) if flags & _FRAGMENT and "#" in rest else ""
        if flags & _FILE and self._host:
            self._unc = True

    def _authority(self, authority: str, default_port: int) -> None:
        user = ""
        if "@" in authority:
            user, authority = authority.split("@", 1)
            user += "@"
        port = ""
        if authority.startswith("["):
            end = authority.find("]")
            if end < 0:
                raise UriFormatException(_HOSTNAME)
            host, tail = authority[:end + 1], authority[end + 1:]
            if tail:
                if not tail.startswith(":"):
                    raise UriFormatException(_HOSTNAME)
                port = tail[1:]
        else:
            host, sep, port = authority.partition(":")
            if not _HOST.fullmatch(host):
                raise UriFormatException(_HOSTNAME)
        if port:
            if not port.isascii() or not port.isdigit() or int(port) > 65535:
                raise UriFormatException(_PORT)
            port = "" if int(port) == default_port else str(int(port))
        if not host and not self._flags & _EMPTY_HOST:
            raise UriFormatException(_HOSTNAME)
        self._user = user
        self._host = host.lower()
        self._port = port

    @property
    def original_string(self) -> str:
        return self._original

    @property
    def is_absolute_uri(self) -> bool:
        return self._absolute

    @property
    def scheme(self) -> str:
        self._require()
        return self._scheme

    @property
    def host(self) -> str:
        self._require()
        return self._host

    @property
    def is_unc(self) -> bool:
        self._require()
        return self._unc

    @property
    def is_file(self) -> bool:
        self._require()
        return self._scheme == "file"

    def _require(self) -> None:
        if not self._absolute:
            raise InvalidOperationException(_RELATIVE)

    def _server(self) -> str:
        if self._flags & _MAILTO:
            return f"{self._scheme}:{self._user}{self._host}"
        if self._implicit or self._flags & (_AUTHORITY | _FILE) or self._host or self._user:
            port = f":{self._port}" if self._port else ""
            return f"{self._scheme}://{self._user}{self._host}{port}"
        return f"{self._scheme}:"

    def _escaped(self) -> tuple[str, str, str]:
        if self._implicit:
            return _escape(self._literal, _PATH_KEEP, literal_percent=True), "", ""
        return _escape(self._path, _PATH_KEEP), _escape(self._query, _QUERY_KEEP), _escape(self._fragment, _FRAGMENT_KEEP)

    @property
    def absolute_uri(self) -> str:
        self._require()
        return self._server() + "".join(self._escaped())

    @property
    def local_path(self) -> str:
        self._require()
        path = self._literal if self._implicit else _unescape(self._path)
        if self._scheme == "file":
            if self._dos:
                return path[1:].replace("/", "\\")
            if self._unc:
                return "\\\\" + self._host + ("" if path == "/" else path.replace("/", "\\"))
        return path

    def _display_path(self) -> str:
        if self._implicit:
            return _SHOWN_ESCAPE.sub("%25", self._literal.replace("#", "%23").replace("?", "%3F"))
        path = _safe(self._path)
        if not self._flags & _QUERY:
            path = path.replace("?", "%3F")
        if not self._flags & _FRAGMENT:
            path = path.replace("#", "%23")
        return path

    def to_string(self) -> str:
        if not self._absolute:
            return self._relative
        return self._server() + self._display_path() + _safe(self._query) + _safe(self._fragment)

    def __str__(self) -> str:
        return self.to_string()

    def __repr__(self) -> str:
        return f"Uri({self.to_string()!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Uri) or self._absolute != other._absolute:
            return False
        if not self._absolute:
            return self._relative == other._relative
        return self._identity() == other._identity()

    def __hash__(self) -> int:
        return hash(self._identity() if self._absolute else self._relative)

    def _identity(self) -> str:
        path, query, _ = self._escaped()
        return self._server() + path + query


def _split_authority(rest: str, backslash: bool) -> tuple[str, str]:
    end = len(rest)
    for mark in "/?#\\" if backslash else "/?#":
        at = rest.find(mark)
        if 0 <= at < end:
            end = at
    return rest[:end], rest[end:]


def _combine(base: Uri, relative: str) -> str:
    first = relative[0]
    if base._dos and first in "/\\" and (len(relative) == 1 or relative[1] not in "/\\"):
        original = base._original
        idx = original.find(":")
        if not base._implicit:
            idx = original.find(":", idx + 1)
        return original[:idx + 1] + relative
    if base._scheme == "file" and first in "/\\":
        if len(relative) >= 2 and relative[1] in "/\\":
            return relative if base._implicit else "file:" + relative
        if base._unc:
            path = base._literal if base._implicit else _unescape(base._path)
            at = path.find("/", 1)
            share = path if at < 0 else path[:at]
            prefix = "\\\\" if base._implicit else "file://"
            return prefix + base._host + share + relative
        return "file://" + relative
    convert = bool(base._flags & _CONVERT)
    if first == "/" or (first == "\\" and convert):
        if len(relative) >= 2 and relative[1] == "/":
            return base._scheme + ":" + relative
        left = base._server()
        return left + "/" + relative[1:] if first == "\\" else left + relative
    if base._implicit:
        left = base._host if base._unix else "\\\\" + base._host
        path = base._literal
    else:
        left = base._server()
        path = _safe(base._path)
    path = path[:path.rfind("/") + 1]
    start = len(path)
    path += relative
    query = "?" if base._flags & _QUERY else None
    fragment = "#" if not base._implicit and base._flags & _FRAGMENT else None
    extra = ""
    for i, ch in enumerate(relative):
        if ch == query or ch == fragment:
            extra = relative[i:]
            path = path[:start + i]
            break
    as_file = bool(base._flags & _FILE_PATH)
    if base._implicit and base._dos:
        return path[1:3] + _compress(path[3:], convert, as_file) + extra
    return left + _compress(path, convert, as_file) + extra


def resolve(base: Uri | None, relative: str) -> Uri:
    if base is None:
        uri = Uri(relative, UriKind.RelativeOrAbsolute)
        if not uri.is_absolute_uri and uri.original_string:
            uri = Uri(_full_path(relative))
        return uri
    uri = Uri(relative, UriKind.RelativeOrAbsolute)
    if uri.is_absolute_uri:
        return uri
    text = relative.strip(_WS)
    if not text:
        return Uri(base._server() + base._display_path() + _safe(base._query) + _safe(base._fragment))
    if text[0] == "#" and not base._implicit and base._flags & _FRAGMENT:
        path, query, _ = base._escaped()
        return Uri(base._server() + path + query + text)
    if text[0] == "?" and not base._implicit and base._flags & _QUERY:
        return Uri(base._server() + base._escaped()[0] + text)
    for i, ch in enumerate(text):
        if ch in "/\\?#":
            break
        if ch == ":":
            if i >= 2 and _SCHEME.fullmatch(text[:i]):
                if text[:i].lower() != base._scheme or base._scheme == "file":
                    return Uri(text)
                text = text[i + 1:]
            break
    if not text:
        return Uri(base._original)
    return Uri(_combine(base, text))
