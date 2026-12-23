import os
import re
import urllib.parse
from typing import overload

from dotnet.encoding import StringBuilder, UTF8Encoding
from dotnet.exceptions import UriFormatException
from dotnet.xml import Uri, UriKind
from aspose.foundation.base.arrayutil import find_char_in_array
from aspose.foundation.base.platformutilpal import is_unix_like
from aspose.foundation.base.stringutil import byte_to_hex, has_chars, hex_char_to_digit, is_hex_digit, starts_with_ordinal_ignore_case
from aspose.foundation.bidi.unicodeutil import is_surrogate_pair

__valid_uri_chars = ['-', '.', '_', '~', ':', '/', '?', '#', '[', ']', '@', '!', '$', '&', "'", '(', ')', '*', '+', ',', ';', '%', '=']
__chars_that_are_escaped_in_uri = ' <>{}|^[]`"%#'
__chars_not_valid_in_escaped_uri = list(__chars_that_are_escaped_in_uri.replace("%", ""))
__slashes = ['/', '\\']
__file_scheme_prefix = "file:///"


def add_file_scheme_prefix(uri: str) -> str:
    return __file_scheme_prefix + uri


@overload
def append_escape_char(stringBuilder: StringBuilder, ch: str, /) -> None: ...
@overload
def append_escape_char(stringBuilder: StringBuilder, ch: int, /) -> None: ...
def append_escape_char(stringBuilder: StringBuilder, ch: str | int, /) -> None:
    if isinstance(ch, str):
        append_escape_char(stringBuilder, ord(ch) & 0xFF)
        return
    stringBuilder.append('%')
    stringBuilder.append(byte_to_hex(ch))


def append_escaped_utf_8(builder: StringBuilder, s: str) -> None:
    units = sum(2 if ord(c) > 0xFFFF else 1 for c in s)
    buf = [0] * (3 * units)
    count = UTF8Encoding().get_bytes(s, 0, units, buf, 0)
    for b in buf[:count]:
        append_escape_char(builder, b)


def append_sub_address(address: str, subAddress: str) -> str:
    if address is None:
        address = ''
    if has_chars(subAddress):
        address += '#' + subAddress
    return address


def combine_href(basePart: str, relativePart: str) -> str:
    if not has_chars(basePart):
        return relativePart

    separator = '\\' if '\\' in basePart else '/'
    mirroredSeparator = '/' if separator == '\\' else '\\'

    basePart = basePart.replace(mirroredSeparator, separator)
    relativePart = relativePart.replace(mirroredSeparator, separator)

    if is_href_with_scheme(basePart) and relativePart.startswith("//"):
        basePart = basePart.replace('\\', '/')
        relativePart = relativePart.replace('\\', '/')
        return get_scheme(basePart) + ":" + relativePart

    if is_href_with_scheme(basePart) and relativePart.startswith("/"):
        basePart = basePart.replace('\\', '/')
        relativePart = relativePart.replace('\\', '/')
        schemeAndAuthority = get_scheme_and_authority(basePart)
        if has_chars(schemeAndAuthority):
            return schemeAndAuthority + relativePart
        return basePart + relativePart

    basePartEndsWithSeparator = basePart[-1] == separator
    relativePartStartsWithSeparator = relativePart.startswith(separator)

    if basePartEndsWithSeparator and relativePartStartsWithSeparator:
        return basePart.rstrip(separator) + relativePart

    if basePartEndsWithSeparator or relativePartStartsWithSeparator:
        return basePart + relativePart

    return basePart + separator + relativePart


def construct_absolute_uri(baseUri: str, originalUri: str) -> str:
    if is_absolute_href(originalUri) and not is_fake_absolute_local_file_path_unix(baseUri, originalUri):
        return originalUri
    return combine_href(baseUri, originalUri)


def construct_unescaped_absolute_uri(baseUri: str, originalUri: str) -> str:
    absoluteUri = construct_absolute_uri(baseUri, originalUri)
    if not is_href_with_scheme(absoluteUri):
        absoluteUri = unescape_href(absoluteUri)
    return absoluteUri


def create_uri_safely(uriString: str) -> Uri:
    if not has_chars(uriString):
        return None
    try:
        uriString = uriString.replace('\\', '/')
        return Uri(uriString, UriKind.RelativeOrAbsolute)
    except UriFormatException:
        return None


def escape_general_href_to_uri(href: str) -> str:
    builder = StringBuilder()
    for ch in href:
        if ch == '\\':
            builder.append('/')
        elif is_regular_ascii_char(ch) and ch != ' ':
            builder.append(ch)
        elif is_ascii_char(ch):
            append_escape_char(builder, ch)
        else:
            builder.append(ch)

    return escape_unicode(builder.to_string())


def escape_href(href: str) -> str:
    return escape_href_anyway(href) if is_href_that_needs_escaping(href) else href


def escape_href_anyway(href: str) -> str:
    href = href.strip()

    builder = StringBuilder()
    for ch in href:
        if is_char_that_needs_escaping(ch):
            append_escape_char(builder, ch)
        else:
            builder.append(ch)

    return builder.to_string()


def escape_unicode(href: str) -> str:
    if not is_unicode_escape_required(href):
        return href

    builder = StringBuilder()
    i = 0
    while i < len(href):
        ch = href[i]
        i += 1

        if not is_ascii_char(ch):
            s = ch
            if is_surrogate_pair(href, i - 1):
                s = href[i - 1:i + 1]
                i += 1
            append_escaped_utf_8(builder, s)
        else:
            builder.append(ch)

    return builder.to_string()


@overload
def find_uri(s: str, /) -> tuple[int, str]: ...
@overload
def find_uri(s: str, index: int, /) -> tuple[int, str]: ...
def find_uri(s: str, uri: str | int = ..., uri_3: str = ..., /) -> tuple[int, str]:
    index = uri if isinstance(uri, int) else 0

    schemeIndex, schemeName = find_uri_scheme(s, index)
    if schemeIndex == -1:
        return (-1, "")

    i = schemeIndex + len(schemeName)
    while i < len(s):
        c = s[i]
        if not c.isalnum() and not find_char_in_array(__valid_uri_chars, c):
            break
        i += 1

    return (schemeIndex, s[schemeIndex:i])


@overload
def find_uri_scheme(s: str, /) -> tuple[int, str]: ...
@overload
def find_uri_scheme(s: str, index: int, /) -> tuple[int, str]: ...
def find_uri_scheme(s: str, schemeName: str | int, schemeName_3: str = ..., /) -> tuple[int, str]:
    index = schemeName if isinstance(schemeName, int) else 0

    i = index
    while i < len(s) and not s[i].isalpha():
        i += 1

    schemeIndex = i

    i += 1
    c = '\0'
    while i < len(s):
        c = s[i]
        if not c.isalnum() and c not in (".", "+", "-"):
            break
        i += 1

    if c != ':':
        i += 1
        if i < len(s):
            return find_uri_scheme(s, i)
        return (-1, "")

    return (schemeIndex, s[schemeIndex:i])


def get_absolute_file_name(masterFileName: str, fileName: str) -> str:
    if masterFileName is not None and os.path.basename(fileName) == fileName:
        return os.path.join(os.path.dirname(masterFileName), os.path.basename(fileName))
    return fileName


def get_address(href: str) -> str:

    hashPos = href.find('#')
    if hashPos < 0:
        return href
    return href[:hashPos]


def get_directory_href(href: str) -> str:
    index = max(href.rfind('/'), href.rfind('\\'))
    return "." if index < 0 else href[:max(index, 1)]


def get_directory_href_with_scheme(href: str) -> str:

    schemeAndAuthority = get_scheme_and_authority(href)

    hrefWithoutSchemeAndAuthority = href[len(schemeAndAuthority):]

    indexOfLastSlash = max(hrefWithoutSchemeAndAuthority.rfind('/'), hrefWithoutSchemeAndAuthority.rfind('\\'))

    if indexOfLastSlash != -1:
        return schemeAndAuthority + hrefWithoutSchemeAndAuthority[:indexOfLastSlash + 1]
    return schemeAndAuthority


def get_extension(baseHref: str, resourceHref: str) -> str:
    absoluteHref = construct_absolute_uri(baseHref, resourceHref)
    if not has_chars(absoluteHref):
        return ''

    fileNameEndPosition = len(absoluteHref)
    if is_href_with_scheme(absoluteHref):
        schemeEndPosition = absoluteHref.find(':')
        queryStartPosition = absoluteHref.find('?')
        if queryStartPosition > schemeEndPosition:
            fileNameEndPosition = queryStartPosition

    if fileNameEndPosition <= 0:
        return ''

    for extensionStartPosition in range(fileNameEndPosition - 1, -1, -1):
        currentChar = absoluteHref[extensionStartPosition]
        if currentChar == '.':
            return absoluteHref[extensionStartPosition + 1:fileNameEndPosition]
        if currentChar == '\\' or currentChar == '/':
            break
    return ''


def get_scheme(uri: str) -> str:

    schemeEndIndex = uri.find(':')

    return uri[:schemeEndIndex]


def get_scheme_and_authority(uri: str) -> str:

    match = re.match(r"^[^:]*:[/]*[^/]+", uri)

    return match.group(0) if match else ''


def get_sub_address(href: str) -> str:

    hashPos = href.find('#')
    if hashPos < 0:
        return ''
    return href[hashPos + 1:].rstrip("'\"")


def has_file_scheme(uri: str) -> bool:
    return uri.startswith(__file_scheme_prefix)


def href_to_uri(href: str) -> str:
    if not has_chars(href):
        return href

    if is_absolute_local_file_path_windows(href) or is_unc_path(href):
        path = href.replace("%", "%25")

        pathEscaped = try_native_escape(path)
        if pathEscaped is not None:
            return pathEscaped

        return escape_general_href_to_uri(add_file_scheme_prefix(path))

    uriEscaped = try_native_escape(href)
    if uriEscaped is not None:
        return uriEscaped

    return escape_general_href_to_uri(href)


def is_absolute_href(href: str) -> bool:
    return (
        is_href_with_scheme(href)
        or is_absolute_local_file_path(href)
        or is_unc_path(href)
    )


def is_absolute_local_file_path(href: str) -> bool:
    return is_absolute_local_file_path_windows(href) or is_absolute_local_file_path_unix(href)


def is_absolute_local_file_path_unix(href: str) -> bool:
    return len(href) > 1 and href[0] == '/' and href[1] != '/' and is_unix_like()


def is_absolute_local_file_path_windows(href: str) -> bool:
    return len(href) > 2 and is_drive_letter(href[0]) and href[1] == ':' and href[2] in ('\\', '/')


def is_ascii_char(ch: str) -> bool:
    return ord(ch) < 0x80


def is_char_that_needs_escaping(ch: str) -> bool:
    return __chars_that_are_escaped_in_uri.find(ch) >= 0


def is_cid(href: str) -> bool:
    return href.startswith("cid:")


def is_drive_letter(c: str) -> bool:
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')


def is_escaped_char_string(s: str) -> bool:
    return len(s) == 3 and s[0] == '%' and is_hex_digit(s[1]) and is_hex_digit(s[2])


def is_fake_absolute_local_file_path_unix(baseUri: str, originalUri: str) -> bool:
    return is_absolute_local_file_path_unix(originalUri) and is_href_with_scheme(baseUri)


def is_file_path(href: str) -> bool:
    return is_absolute_local_file_path(href) or is_unc_path(href)


def is_href_that_needs_escaping(href: str) -> bool:
    if not has_chars(href):
        return False

    if is_absolute_local_file_path_windows(href) or is_unc_path(href):
        return False

    if any(c in href for c in __chars_not_valid_in_escaped_uri):
        return True

    for i in range(len(href)):
        if href[i] == '%' and i + 2 < len(href) and not is_escaped_char_string(href[i:i + 3]):
            return True

    return False


def is_href_with_scheme(href: str) -> bool:
    if href.startswith("\\\\?\\"):
        return False

    return href.find(':') > 1


def is_path_with_extension(href: str) -> bool:
    indexDot = href.rfind('.')
    indexSlash = max(href.rfind('/'), href.rfind('\\'))
    indexSchemaEnd = href.find("://")

    return indexDot > indexSlash and (indexSchemaEnd < 0 or indexSchemaEnd + 2 != indexSlash)


def is_regular_ascii_char(ch: str) -> bool:
    return ' ' <= ch <= '~'


def is_sub_address_only(href: str) -> bool:
    return href.startswith("#")


def is_unc_path(href: str) -> bool:
    return href.startswith("\\\\")


def is_unicode_escape_required(href: str) -> bool:
    for c in href:
        if not is_ascii_char(c):
            return True
    return False


def remove_file_scheme_prefix(uri: str) -> str:

    localUri = uri[len(__file_scheme_prefix):]
    if len(localUri) > 1 and localUri[0] == '\\' and localUri[1] != '\\':
        localUri = '\\' + localUri

    return localUri


def remove_java_script(href: str) -> str:
    return "javascript:void(0)" if starts_with_ordinal_ignore_case(href, "javascript:") else href


def replace_file_protocol_prefix(uri: str) -> str:
    return uri.replace(__file_scheme_prefix, '')


def try_native_escape(href: str) -> str:
    uri = create_uri_safely(href)
    if uri is None or not uri.is_absolute_uri:
        return None

    escaped = urllib.parse.quote(uri.original_string, safe="%:/?#[]@!$&'()*+,;=~-._")

    return escape_unicode(escaped)


def unescape_char_string(s: str) -> str:
    return chr(hex_char_to_digit(s[1]) * 0x10 + hex_char_to_digit(s[2]))


def unescape_href(href: str) -> str:
    if not has_chars(href):
        return href

    builder = StringBuilder()

    index = 0

    while index < len(href):
        ch = href[index]

        if ch == '%' and index + 2 < len(href):
            escapeString = href[index:index + 3]

            if is_escaped_char_string(escapeString):
                builder.append(unescape_char_string(escapeString))
                index += 3
                continue

        builder.append(ch)

        index += 1

    return builder.to_string()