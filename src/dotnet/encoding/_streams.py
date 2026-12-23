from __future__ import annotations
from dotnet.encoding.decoder import Decoder
from dotnet.encoding.encoder import Encoder
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import _checks
    from dotnet.encoding._fallbacks import DecodingPass
    from dotnet.encoding._fallbacks import EncodingPass
    from dotnet.encoding._stream import StreamState
    from dotnet.encoding._text import byte_view
    from dotnet.encoding._text import chars_of
    from dotnet.encoding._text import text_of
    from dotnet.encoding._text import unit_text
    from dotnet.encoding._text import units_of
else:
    _checks = _lazy_import(globals(), '_checks', 'dotnet.encoding', '_checks')
    DecodingPass = _lazy_import(globals(), 'DecodingPass', 'dotnet.encoding._fallbacks', 'DecodingPass')
    EncodingPass = _lazy_import(globals(), 'EncodingPass', 'dotnet.encoding._fallbacks', 'EncodingPass')
    StreamState = _lazy_import(globals(), 'StreamState', 'dotnet.encoding._stream', 'StreamState')
    byte_view = _lazy_import(globals(), 'byte_view', 'dotnet.encoding._text', 'byte_view')
    chars_of = _lazy_import(globals(), 'chars_of', 'dotnet.encoding._text', 'chars_of')
    text_of = _lazy_import(globals(), 'text_of', 'dotnet.encoding._text', 'text_of')
    unit_text = _lazy_import(globals(), 'unit_text', 'dotnet.encoding._text', 'unit_text')
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')


class EncodingDecoder(Decoder):

    def __init__(self, encoding):
        self._encoding = encoding
        self._state = StreamState()

    def reset(self):
        self._state = StreamState()

    def _decode(self, view, start, end, flush):
        state = self._state.copy()
        state.flush = flush
        text = text_of(self._encoding._decode(view, start, end, DecodingPass(self._encoding.decoder_fallback), state))
        return chars_of(text), state

    @property
    def _has_state(self):
        return self._encoding._decoder_has_state(self._state)

    def _read(self, data, start, end, flush, room=None):
        data = bytes(data[start:end])
        state = self._state.copy()
        state.flush = flush
        fallback = DecodingPass(self._encoding.decoder_fallback)
        units = unit_text(self._encoding._decode(data, 0, len(data), fallback, state))
        if room is not None and len(units) > room:
            self._state = self._encoding._overflow_state(self._state, data, room)
            raise _checks.too_small(self._encoding, "chars")
        self._state = state
        return units

    def _view(self, data, index, count, names):
        e = self._encoding
        if data is None:
            raise _checks.null("bytes")
        if index < 0:
            raise _checks.negative(names[0], index, e._plain_decoder)
        if count < 0:
            raise _checks.negative(names[1], count, e._plain_decoder)
        view = byte_view(data)
        if len(view) - index < count:
            raise _checks.out_of_buffer("bytes")
        return view

    def get_char_count(self, bytes, index, count, flush=False):
        view = self._view(bytes, index, count, ("index", "count"))
        return len(self._decode(view, index, index + count, flush)[0])

    def get_chars(self, bytes, byteIndex, byteCount, chars, charIndex, flush=False):
        if bytes is None:
            raise _checks.null("bytes")
        if chars is None:
            raise _checks.null("chars")
        view = self._view(bytes, byteIndex, byteCount, ("byteIndex", "byteCount"))
        if charIndex < 0 or charIndex > len(chars):
            raise _checks.out_of_range("charIndex")
        decoded, state = self._decode(view, byteIndex, byteIndex + byteCount, flush)
        if len(decoded) > len(chars) - charIndex:
            raise _checks.too_small(self._encoding, "chars")
        chars[charIndex:charIndex + len(decoded)] = decoded
        self._state = state
        return len(decoded)


class EncodingEncoder(Encoder):

    def __init__(self, encoding):
        self._encoding = encoding
        self._state = StreamState()

    def reset(self):
        self._state = StreamState()

    def _encode(self, units, start, end, flush):
        state = self._state.copy()
        state.flush = flush
        out = self._encoding._encode(units, start, end, EncodingPass(self._encoding.encoder_fallback), state)
        return out, state

    def _bytes(self, units, flush):
        state = self._state.copy()
        state.flush = flush
        out = self._encoding._encode(units, 0, len(units), EncodingPass(self._encoding.encoder_fallback), state)
        self._state = state
        return bytes(out)

    def _units(self, chars, index, count, names):
        e = self._encoding
        if chars is None:
            raise _checks.null("chars")
        if index < 0:
            raise _checks.negative(names[0], index, e._plain_encoder)
        if count < 0:
            raise _checks.negative(names[1], count, e._plain_encoder)
        units = units_of(chars)
        if len(units) - index < count:
            raise _checks.out_of_buffer("chars")
        return units

    def get_byte_count(self, chars, index, count, flush):
        units = self._units(chars, index, count, ("index", "count"))
        encoded, state = self._encode(units, index, index + count, flush)
        return len(encoded) + self._encoding._held_count(state)

    def get_bytes(self, chars, charIndex, charCount, bytes, byteIndex, flush):
        if chars is None:
            raise _checks.null("chars")
        if bytes is None:
            raise _checks.null("bytes")
        units = self._units(chars, charIndex, charCount, ("charIndex", "charCount"))
        if byteIndex < 0 or byteIndex > len(bytes):
            raise _checks.out_of_range("byteIndex")
        encoded, state = self._encode(units, charIndex, charIndex + charCount, flush)
        if len(encoded) > len(bytes) - byteIndex:
            raise _checks.too_small(self._encoding, "bytes")
        bytes[byteIndex:byteIndex + len(encoded)] = encoded
        self._state = state
        return len(encoded)
