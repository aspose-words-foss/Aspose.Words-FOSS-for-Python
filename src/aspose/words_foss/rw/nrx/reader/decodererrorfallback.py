from __future__ import annotations
from dotnet.encoding import DecoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import DecoderFallbackBuffer
    from aspose.words_foss.rw.nrx.reader.decodererrorfallbackbuffer import DecoderErrorFallbackBuffer
else:
    DecoderErrorFallbackBuffer = _lazy_import(globals(), 'DecoderErrorFallbackBuffer', 'aspose.words_foss.rw.nrx.reader.decodererrorfallbackbuffer', 'DecoderErrorFallbackBuffer')


class DecoderErrorFallBack(DecoderFallback):
    def __init__(self) -> None:
        super().__init__()
        self.__buffer: DecoderErrorFallbackBuffer = DecoderErrorFallbackBuffer()

    def create_fallback_buffer(self) -> DecoderFallbackBuffer:
        return self.__buffer

    @property
    def is_error(self) -> bool:
        return self.__buffer.is_error

    @property
    def max_char_count(self) -> int:
        return 0