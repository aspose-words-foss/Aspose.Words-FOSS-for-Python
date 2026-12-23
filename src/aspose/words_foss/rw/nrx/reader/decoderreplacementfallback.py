from __future__ import annotations
from typing import overload

from dotnet.encoding import DecoderFallback
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import DecoderFallbackBuffer
    from aspose.words_foss.rw.nrx.reader.decoderreplacementfallbackbuffer import DecoderReplacementFallBackBuffer
else:
    DecoderReplacementFallBackBuffer = _lazy_import(globals(), 'DecoderReplacementFallBackBuffer', 'aspose.words_foss.rw.nrx.reader.decoderreplacementfallbackbuffer', 'DecoderReplacementFallBackBuffer')


class DecoderReplacementFallBack(DecoderFallback):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, replacement: str, /) -> None: ...

    def __init__(self, replacement: str = ..., /) -> None:
        super().__init__()
        if replacement is ...:
            replacement = "?"
        self.__default_string: str = replacement
        self.__buffer: DecoderReplacementFallBackBuffer = DecoderReplacementFallBackBuffer(self.__default_string)

    def create_fallback_buffer(self) -> DecoderFallbackBuffer:
        return self.__buffer

    @property
    def default_string(self) -> str:
        return self.__default_string

    @default_string.setter
    def default_string(self, value: str) -> None:
        self.__default_string = value

    @property
    def max_char_count(self) -> int:
        return sum(2 if ord(c) > 0xFFFF else 1 for c in self.__default_string)