from __future__ import annotations
from dotnet.encoding import Encoding
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.decoderreplacementfallback import DecoderReplacementFallBack
    from aspose.words_foss.rw.nrx.reader.encoderreplacementfallback import EncoderReplacementFallBack
else:
    DecoderReplacementFallBack = _lazy_import(globals(), 'DecoderReplacementFallBack', 'aspose.words_foss.rw.nrx.reader.decoderreplacementfallback', 'DecoderReplacementFallBack')
    EncoderReplacementFallBack = _lazy_import(globals(), 'EncoderReplacementFallBack', 'aspose.words_foss.rw.nrx.reader.encoderreplacementfallback', 'EncoderReplacementFallBack')

__unicode_encoding: Encoding = None
__win_1252_encoding: Encoding = Encoding.get_encoding(1252)


def _static_init() -> None:
    global __unicode_encoding
    # WORDSNET-20508 Incomplete surrogate character. Lets start with very simple replacement fallback.
    __unicode_encoding = Encoding.get_encoding(
        1200,  # "Unicode"
        EncoderReplacementFallBack(),
        DecoderReplacementFallBack("\x01"),
    )


def get_encoding(isUnicode: bool) -> Encoding:
    return __unicode_encoding if isUnicode else __win_1252_encoding


def get_w_char_length_bytes(value: str) -> int:
    return get_w_char_length_chars(value) * 2


def get_w_char_length_chars(value: str) -> int:
    # C# Length counts UTF-16 code units; a code point outside the BMP is two.
    return sum(2 if ord(ch) > 0xFFFF else 1 for ch in value) + 1


_static_init()