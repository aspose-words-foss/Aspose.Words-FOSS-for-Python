from __future__ import annotations
from dotnet.encoding.decoderfallback import DecoderFallback
from dotnet.encoding.decoderfallbackbuffer import DecoderFallbackBuffer
from dotnet.encoding.encoderfallback import EncoderFallback
from dotnet.encoding.encoderfallbackbuffer import EncoderFallbackBuffer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding._text import units_of
else:
    units_of = _lazy_import(globals(), 'units_of', 'dotnet.encoding._text', 'units_of')


class BestFitEncoderFallback(EncoderFallback):

    dotnet_name = "System.Text.InternalEncoderBestFitFallback"

    def __init__(self, code_page, fit=None):
        self._code_page = code_page
        self._fit = fit or {}

    def create_fallback_buffer(self):
        return FitBuffer(lambda units: self._fit.get(units[0], "?") if len(units) == 1 else "??")

    @property
    def max_char_count(self):
        return 1

    def equals(self, value):
        return type(value) is type(self) and value._code_page == self._code_page

    def get_hash_code(self):
        return self._code_page

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _encode_unknown(self, units, index, fit):
        return units_of(fit)


class Latin1BestFitFallback(BestFitEncoderFallback):

    dotnet_name = "System.Text.EncoderLatin1BestFitFallback"

    def __init__(self, fit=None):
        super().__init__(28591, fit)

    def equals(self, value):
        return isinstance(value, Latin1BestFitFallback)

    def get_hash_code(self):
        return 28591


class BestFitDecoderFallback(DecoderFallback):

    dotnet_name = "System.Text.InternalDecoderBestFitFallback"

    def __init__(self, code_page):
        self._code_page = code_page

    def create_fallback_buffer(self):
        return FitBuffer(lambda unknown: "?")

    @property
    def max_char_count(self):
        return 1

    def equals(self, value):
        return type(value) is type(self) and value._code_page == self._code_page

    def get_hash_code(self):
        return self._code_page

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _decode_unknown(self, unknown, index, fit):
        return fit


class Utf7DecoderFallback(DecoderFallback):

    dotnet_name = "System.Text.UTF7Encoding+DecoderUTF7Fallback"

    def create_fallback_buffer(self):
        return FitBuffer(lambda unknown: chr(unknown[0]) if unknown[0] else "")

    @property
    def max_char_count(self):
        return 1

    def equals(self, value):
        return isinstance(value, Utf7DecoderFallback)

    def get_hash_code(self):
        return 984

    def __eq__(self, value):
        return self.equals(value)

    def __hash__(self):
        return self.get_hash_code()

    def _decode_unknown(self, unknown, index, fit):
        return chr(unknown[0]) if unknown[0] else ""


class FitBuffer(EncoderFallbackBuffer, DecoderFallbackBuffer):

    def __init__(self, fit):
        self._fit = fit
        self._chars = ""
        self._index = 0

    def fallback(self, *args):
        if len(args) == 3:
            self._chars = self._fit([ord(args[0]), ord(args[1])])
        elif isinstance(args[0], str):
            self._chars = self._fit([ord(args[0])])
        else:
            self._chars = self._fit(list(args[0]))
        self._index = 0
        return len(self._chars) > 0

    def get_next_char(self):
        if self._index >= len(self._chars):
            return "\x00"
        self._index += 1
        return self._chars[self._index - 1]

    def move_previous(self):
        if self._index <= 0:
            return False
        self._index -= 1
        return True

    @property
    def remaining(self):
        return len(self._chars) - self._index

    def reset(self):
        self._chars = ""
        self._index = 0


class DecodingPass:

    def __init__(self, fallback):
        self._fallback = fallback
        self._special = getattr(fallback, "_decode_unknown", None)
        self._buffer = None

    @property
    def custom(self):
        return self._special is None

    def __call__(self, unknown, index, fit="?"):
        if self._special is not None:
            return self._special(unknown, index, fit)
        if self._buffer is None:
            self._buffer = self._fallback.create_fallback_buffer()
        out = []
        if self._buffer.fallback(list(unknown), index):
            while True:
                c = self._buffer.get_next_char()
                if not c or c == "\x00":
                    break
                out.append(c)
        return "".join(out)


class EncodingPass:

    def __init__(self, fallback):
        self._fallback = fallback
        self._special = getattr(fallback, "_encode_unknown", None)
        self._buffer = None

    @property
    def fallback(self):
        return self._fallback

    @property
    def custom(self):
        return self._special is None

    def __call__(self, units, index, fit="?"):
        if self._special is not None:
            return self._special(units, index, fit)
        if self._buffer is None:
            self._buffer = self._fallback.create_fallback_buffer()
        if len(units) == 2:
            more = self._buffer.fallback(chr(units[0]), chr(units[1]), index)
        else:
            more = self._buffer.fallback(chr(units[0]), index)
        out = []
        if more:
            while True:
                c = self._buffer.get_next_char()
                if not c or c == "\x00":
                    break
                out.append(c)
        return units_of("".join(out))
