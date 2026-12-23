from __future__ import annotations
from dotnet.encoding import EncoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import EncoderFallbackBuffer
    from aspose.words_foss.rw.nrx.reader.encodererrorfallbackbuffer import EncoderErrorFallBackBuffer
else:
    EncoderErrorFallBackBuffer = _lazy_import(globals(), 'EncoderErrorFallBackBuffer', 'aspose.words_foss.rw.nrx.reader.encodererrorfallbackbuffer', 'EncoderErrorFallBackBuffer')


class EncoderErrorFallBack(EncoderFallback):
    def __init__(self) -> None:
        super().__init__()
        self.__buffer: EncoderErrorFallBackBuffer = EncoderErrorFallBackBuffer()

    def create_fallback_buffer(self) -> EncoderFallbackBuffer:
        return self.__buffer

    @property
    def is_error(self) -> bool:
        return self.__buffer.is_error

    @property
    def max_char_count(self) -> int:
        return 0