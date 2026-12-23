from __future__ import annotations
import copy


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from dotnet.encoding import _checks
    from dotnet.encoding import _data
    from dotnet.encoding import _streams
    from dotnet.encoding._fallbacks import BestFitDecoderFallback
    from dotnet.encoding._fallbacks import BestFitEncoderFallback
    from dotnet.encoding._fallbacks import DecodingPass
    from dotnet.encoding._fallbacks import EncodingPass
    from dotnet.encoding._fallbacks import Latin1BestFitFallback
    from dotnet.encoding._fallbacks import Utf7DecoderFallback
    from dotnet.encoding._text import byte_view
    from dotnet.encoding._text import chars_of
    from dotnet.encoding._text import text_of
    from dotnet.encoding._text import units_of
    from dotnet.encoding.decoderexceptionfallback import DecoderExceptionFallback
    from dotnet.encoding.decoderreplacementfallback import DecoderReplacementFallback
    from dotnet.encoding.encoderexceptionfallback import EncoderExceptionFallback
    from dotnet.encoding.encoderreplacementfallback import EncoderReplacementFallback
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    _checks = _lazy_import(globals(), '_checks', 'dotnet.encoding', '_checks')
    _data = _lazy_import(globals(), '_data', 'dotnet.encoding', '_data')
    _streams = _lazy_import(globals(), '_streams', 'dotnet.encoding', '_streams')
    BestFitDecoderFallback = _lazy_import(globals(), 'BestFitDecoderFallback', 'dotnet.encoding._fallbacks', 'BestFitDecoderFallback')
    BestFitEncoderFallback = _lazy_import(globals(), 'BestFitEncoderFallback', 'dotnet.encoding._fallbacks', 'BestFitEncoderFallback')
    DecodingPass = _lazy_import(globals(), 'DecodingPass', 'dotnet.encoding._fallbacks', 'DecodingPass')
    EncodingPass = _lazy_import(globals(), 'EncodingPass', 'dotnet.encoding._fallbacks', 'EncodingPass')
    Latin1BestFitFallback = _lazy_import(globals(), 'Latin1BestFitFallback', 'dotnet.encoding._fallbacks', 'Latin1BestFitFallback')
    Utf7DecoderFallback = _lazy_import(globals(), 'Utf7DecoderFallback', 'dotnet.encoding._fallbacks', 'Utf7DecoderFallback')
    byte_view = _lazy_import(globals(), 'byte_view', 'dotnet.encoding._text', 'byte_view')
    chars_of = _lazy_import(globals(), 'chars_of', 'dotnet.encoding._text', 'chars_of')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')
    DecoderReplacementFallback = _lazy_import(globals(), 'DecoderReplacementFallback', 'dotnet.encoding.decoderreplacementfallback', 'DecoderReplacementFallback')
    EncoderReplacementFallback = _lazy_import(globals(), 'EncoderReplacementFallback', 'dotnet.encoding.encoderreplacementfallback', 'EncoderReplacementFallback')

NO_DATA = ("No data is available for encoding {0}. For information on defining a custom encoding, "
           "see the documentation for the Encoding.RegisterProvider method.")
UNKNOWN_NAME = ("'{0}' is not a supported encoding name. For information on defining a custom encoding, "
                "see the documentation for the Encoding.RegisterProvider method.")
UTF7_DISABLED = "Support for UTF-7 is disabled. See https://aka.ms/dotnet-warnings/SYSLIB0001 for more information."
READ_ONLY = "Instance is read-only."
CODE_PAGE_RANGE = "Valid values are between 0 and 65535, inclusive."
NLS = ("sbcs", "dbcs", "eucjp", "gb18030", "iso2022", "iscii")
FAST = ("utf8", "ascii", "latin1")
BASE = ("utf16", "utf32", "utf7")
UTF7 = 65000
DEFAULT = 0

_MAKERS = {}
_PAGES = {}


def register(kind, maker):
    _MAKERS[kind] = maker


def default_fallbacks(code_page, fit=None):
    meta = _data.page(code_page)
    return _fallback(meta["encoderFallback"], code_page, fit), _fallback(meta["decoderFallback"], code_page, fit)


def _fallback(row, code_page, fit):
    kind = row["type"]
    if kind == "System.Text.EncoderReplacementFallback":
        return EncoderReplacementFallback("".join(map(chr, row["defaultString"])))
    if kind == "System.Text.DecoderReplacementFallback":
        return DecoderReplacementFallback("".join(map(chr, row["defaultString"])))
    if kind == "System.Text.InternalEncoderBestFitFallback":
        return BestFitEncoderFallback(code_page, fit)
    if kind == "System.Text.EncoderLatin1BestFitFallback":
        return Latin1BestFitFallback(fit)
    if kind == "System.Text.InternalDecoderBestFitFallback":
        return BestFitDecoderFallback(code_page)
    if kind == "System.Text.UTF7Encoding+DecoderUTF7Fallback":
        return Utf7DecoderFallback()
    raise ValueError(kind)


class _Static:

    def __init__(self, code_page):
        self._code_page = code_page

    def __get__(self, obj, owner):
        return Encoding._shared(self._code_page)


class Encoding:

    dotnet_name = "System.Text.Encoding"

    ASCII = _Static(20127)
    UTF8 = _Static(65001)
    unicode = _Static(1200)
    big_endian_unicode = _Static(1201)
    UTF32 = _Static(12000)
    UTF7 = _Static(UTF7)
    default = _Static(DEFAULT)
    latin_1 = _Static(28591)

    def __init__(self, codePage=0, encoderFallback=None, decoderFallback=None):
        self._code_page = codePage
        self._kind = "custom"
        self._encoder_fallback = encoderFallback
        self._decoder_fallback = decoderFallback
        self._read_only = True
        self._sealed = False

    def _setup(self, code_page, kind, encoder_fallback, decoder_fallback):
        self._code_page = code_page
        self._kind = kind
        self._encoder_fallback = encoder_fallback
        self._decoder_fallback = decoder_fallback
        self._read_only = True
        self._sealed = False

    @classmethod
    def _shared(cls, code_page):
        found = _PAGES.get(code_page)
        if found is None:
            kind = "utf8" if code_page == DEFAULT else _data.page(code_page)["kind"]
            found = _MAKERS[kind](code_page)
            found._read_only = True
            _PAGES[code_page] = found
        return found

    @property
    def _nls(self):
        return self._kind in NLS

    @property
    def _fast(self):
        return self._kind in FAST

    @property
    def _base(self):
        return self._kind in BASE

    @property
    def _meta(self):
        return _data.page(self._code_page)

    @staticmethod
    def get_encoding(*args):
        if len(args) == 3:
            code_page, encoder_fallback, decoder_fallback = args
            base = Encoding.get_encoding(code_page)
            result = base.clone()
            result.encoder_fallback = encoder_fallback
            result.decoder_fallback = decoder_fallback
            return result
        name = args[0]
        if name is None or isinstance(name, str):
            return Encoding._by_name(name)
        return Encoding._by_code_page(name)

    @staticmethod
    def _by_name(name):
        if name is None:
            raise ArgumentNullException("name")
        code_page = _names().get(name.upper())
        if code_page is None:
            raise ArgumentException(UNKNOWN_NAME.format(name), "name")
        return Encoding._by_code_page(code_page)

    @staticmethod
    def _by_code_page(code_page):
        if code_page < 0 or code_page > 65535:
            raise ArgumentOutOfRangeException("codepage", CODE_PAGE_RANGE)
        if code_page == DEFAULT:
            return Encoding._shared(DEFAULT)
        if code_page in _data.info()["unsupported"]:
            raise ArgumentException(f"{code_page} is not a supported code page.", "codepage")
        if code_page in _data.info()["disabled"]:
            raise NotSupportedException(UTF7_DISABLED)
        if _data.page(code_page) is None:
            raise NotSupportedException(NO_DATA.format(code_page))
        return Encoding._shared(code_page)

    @staticmethod
    def convert(*args):
        source, target, data = args[:3]
        if len(args) == 3 and data is None:
            raise ArgumentNullException("bytes")
        if source is None:
            raise ArgumentNullException("srcEncoding")
        if target is None:
            raise ArgumentNullException("dstEncoding")
        if data is None:
            raise ArgumentNullException("bytes")
        if len(args) == 3:
            return target.get_bytes(source.get_chars(data, 0, len(data)))
        return target.get_bytes(source.get_chars(data, args[3], args[4]))

    @staticmethod
    def register_provider(provider):
        if provider is None:
            raise ArgumentNullException("provider")

    def clone(self):
        other = copy.copy(self)
        other._read_only = False
        other._sealed = False
        return other

    @property
    def code_page(self):
        return self._code_page

    @property
    def web_name(self):
        return self._meta["webName"]

    @property
    def encoding_name(self):
        return self._meta["encodingName"]

    @property
    def header_name(self):
        return self._meta["headerName"]

    @property
    def body_name(self):
        return self._meta["bodyName"]

    @property
    def windows_code_page(self):
        return self._meta["windowsCodePage"]

    @property
    def is_single_byte(self):
        return self._meta["isSingleByte"]

    @property
    def is_browser_display(self):
        return self._meta["isBrowserDisplay"]

    @property
    def is_browser_save(self):
        return self._meta["isBrowserSave"]

    @property
    def is_mail_news_display(self):
        return self._meta["isMailNewsDisplay"]

    @property
    def is_mail_news_save(self):
        return self._meta["isMailNewsSave"]

    @property
    def is_read_only(self):
        return self._read_only

    @property
    def encoder_fallback(self):
        return self._encoder_fallback

    @encoder_fallback.setter
    def encoder_fallback(self, value):
        if self._read_only:
            raise InvalidOperationException(READ_ONLY)
        if value is None:
            raise ArgumentNullException("value")
        self._encoder_fallback = value

    @property
    def decoder_fallback(self):
        return self._decoder_fallback

    @decoder_fallback.setter
    def decoder_fallback(self, value):
        if self._read_only:
            raise InvalidOperationException(READ_ONLY)
        if value is None:
            raise ArgumentNullException("value")
        self._decoder_fallback = value

    def get_preamble(self):
        return list(bytes.fromhex(self._meta["preamble"]))

    def get_decoder(self):
        return _streams.EncodingDecoder(self)

    def get_encoder(self):
        return _streams.EncodingEncoder(self)

    def _held_count(self, state):
        return 0

    def _decoder_has_state(self, state):
        return bool(state.leftover)

    def _overflow_state(self, state, data, room):
        return state

    @property
    def _corelib(self):
        return self._kind in FAST or self._kind in BASE

    @property
    def _plain_decoder(self):
        return self._nls

    @property
    def _plain_encoder(self):
        return self._nls

    def _identity(self):
        return (self._code_page,)

    def equals(self, value):
        return (isinstance(value, Encoding) and type(value)._family is type(self)._family
                and value._identity() == self._identity()
                and _same(self._encoder_fallback, value._encoder_fallback)
                and _same(self._decoder_fallback, value._decoder_fallback))

    _family = "encoding"

    def get_hash_code(self):
        return (hash(self._identity()) + _hash(self._encoder_fallback) + _hash(self._decoder_fallback)) & 0x7FFFFFFF

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def get_max_byte_count(self, charCount):
        if charCount < 0:
            raise _checks.negative("charCount", charCount, self._nls or self._sealed and self._kind == "utf8")
        result = self._max_bytes(charCount)
        if result > _checks.INT_MAX:
            raise _checks.overflow("charCount", True)
        return result

    def get_max_char_count(self, byteCount):
        if byteCount < 0:
            raise _checks.negative("byteCount", byteCount,
                                   self._nls or self._sealed and self._kind == "utf8" or self._kind == "latin1")
        result = self._max_chars(byteCount)
        if result > _checks.INT_MAX:
            raise _checks.overflow("byteCount", False)
        return result

    def _encoder_factor(self):
        return max(self._encoder_fallback.max_char_count, 1)

    def _decoder_factor(self):
        return max(self._decoder_fallback.max_char_count, 1)

    def _decoded(self, data, start, end, passes=2):
        fallback = DecodingPass(self._decoder_fallback)
        if passes == 2 and fallback.custom:
            if not self._decode(data, start, end, fallback):
                return ""
            fallback = DecodingPass(self._decoder_fallback)
        return text_of(self._decode(data, start, end, fallback))

    def _encoded(self, units, start, end, passes=2):
        fallback = EncodingPass(self._encoder_fallback)
        if passes == 2 and fallback.custom:
            self._encode(units, start, end, fallback)
            fallback = EncodingPass(self._encoder_fallback)
        return self._encode(units, start, end, fallback)

    def _text_bytes(self, text):
        fast = self._encode_fast(text)
        if fast is not None:
            return fast
        units = units_of(text)
        return self._encoded(units, 0, len(units))

    def _encode_fast(self, text):
        return None

    def _decode_fast(self, data, start, end):
        return None

    def _string(self, data, start, end, passes=2):
        fast = self._decode_fast(data, start, end)
        if fast is not None:
            return fast
        return self._decoded(data, start, end, passes)

    def _range(self, data, index, count, plain_names):
        if data is None:
            raise _checks.null("bytes", self._fast)
        index_name, count_name = plain_names
        if index < 0:
            raise _checks.negative(index_name, index, not self._base)
        if count < 0:
            raise _checks.negative(count_name, count, not self._base)
        view = byte_view(data)
        if len(view) - index < count:
            raise _checks.out_of_buffer("bytes")
        return view

    def get_string(self, *args):
        if len(args) == 1:
            if args[0] is None:
                raise _checks.null("bytes")
            view = byte_view(args[0])
            return self._string(view, 0, len(view))
        data, index, count = args
        names = ("byteIndex", "byteCount") if self._kind == "ascii" else ("index", "count")
        view = self._range(data, index, count, names)
        return self._string(view, index, index + count)

    def get_chars(self, *args):
        if len(args) == 1:
            if args[0] is None:
                raise _checks.null("bytes")
            view = byte_view(args[0])
            return chars_of(self._string(view, 0, len(view)))
        if len(args) == 3:
            data, index, count = args
            view = self._range(data, index, count, ("index", "count"))
            return chars_of(self._string(view, index, index + count))
        data, byte_index, byte_count, chars, char_index = args
        if data is None:
            raise _checks.null("bytes", self._fast)
        if chars is None:
            raise _checks.null("chars", self._fast)
        view = self._range(data, byte_index, byte_count, ("byteIndex", "byteCount"))
        if char_index < 0 or char_index > len(chars):
            raise _checks.out_of_range("charIndex")
        decoded = chars_of(self._string(view, byte_index, byte_index + byte_count, passes=1))
        if len(decoded) > len(chars) - char_index:
            raise _checks.too_small(self, "chars")
        chars[char_index:char_index + len(decoded)] = decoded
        return len(decoded)

    def get_char_count(self, *args):
        if len(args) == 1:
            if args[0] is None:
                raise _checks.null("bytes")
            view = byte_view(args[0])
            return len(chars_of(self._string(view, 0, len(view), passes=1)))
        data, index, count = args
        view = self._range(data, index, count, ("index", "count"))
        return len(chars_of(self._string(view, index, index + count, passes=1)))

    def _units(self, text, name):
        if text is None:
            raise _checks.null(name)
        return units_of(text)

    def get_bytes(self, *args):
        if len(args) == 1:
            text = args[0]
            if text is None or isinstance(text, str):
                if text is None:
                    raise _checks.null("s")
                return list(self._text_bytes(text))
            units = units_of(text)
            return list(self._encoded(units, 0, len(units)))
        if len(args) == 3:
            text, index, count = args
            if text is None or isinstance(text, str):
                if text is None:
                    raise _checks.null("s")
                units = units_of(text)
                if index < 0:
                    raise _checks.negative("index", index, False)
                if count < 0:
                    raise _checks.negative("count", count, False)
                if index > len(units) - count:
                    raise _checks.greater("index", index, len(units) - count)
                return list(self._encoded(units, index, index + count))
            units = self._chars_range(text, index, count, ("index", "count"))
            return list(self._encoded(units, index, index + count))
        text, char_index, char_count, target, byte_index = args
        string = text is None or isinstance(text, str)
        if text is None:
            if self._kind == "ascii":
                raise _checks.null("chars", True)
            raise _checks.null("s", self._fast)
        if target is None:
            raise _checks.null("bytes", self._fast)
        units = self._chars_range(text, char_index, char_count, ("charIndex", "charCount"),
                                  "s" if string else "chars")
        if byte_index < 0 or byte_index > len(target):
            raise _checks.out_of_range("byteIndex")
        encoded = self._encoded(units, char_index, char_index + char_count, passes=1)
        if len(encoded) > len(target) - byte_index:
            raise _checks.too_small(self, "bytes")
        target[byte_index:byte_index + len(encoded)] = encoded
        return len(encoded)

    def _chars_range(self, text, index, count, names, buffer="chars"):
        if text is None:
            raise _checks.null(buffer)
        if index < 0:
            raise _checks.negative(names[0], index, not self._base)
        if count < 0:
            raise _checks.negative(names[1], count, not self._base)
        units = units_of(text)
        if len(units) - index < count:
            raise _checks.out_of_buffer(buffer)
        return units

    def get_byte_count(self, *args):
        if len(args) == 1:
            text = args[0]
            if text is None:
                raise _checks.null("chars" if self._kind in ("ascii", "utf8") else "s")
            units = units_of(text)
            return len(self._encoded(units, 0, len(units), passes=1))
        text, index, count = args
        if text is None or isinstance(text, str):
            if text is None:
                raise _checks.null("s")
            units = units_of(text)
            if index < 0:
                raise _checks.negative("index", index, False)
            if count < 0:
                raise _checks.negative("count", count, False)
            if index > len(units) - count:
                raise _checks.greater("index", index, len(units) - count)
        else:
            units = self._chars_range(text, index, count, ("index", "count"))
        return len(self._encoded(units, index, index + count, passes=1))


def _same(a, b):
    return a is b or (a is not None and a.equals(b))


def _hash(fallback):
    return fallback.get_hash_code() if fallback is not None else 0


_NAMES = {}


def _names():
    if not _NAMES:
        for name, code_page in _data.info()["names"].items():
            _NAMES[name.upper()] = code_page
    return _NAMES
