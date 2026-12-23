from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class HtmlFontFallbackRange:
    @overload
    def __init__(self, text: str, /) -> None: ...
    @overload
    def __init__(self, text: str, fallbackFontName: str, /) -> None: ...
    def __init__(self, text: str, fallbackFontName: str = ..., /) -> None:
        self.__text = text
        self.__fallback_font_name = None if fallbackFontName is ... else fallbackFontName

    @property
    def fallback_font_name(self) -> str:
        return self.__fallback_font_name

    @property
    def needs_font_fallback(self) -> bool:
        return stringutil.has_chars(self.__fallback_font_name)

    @property
    def text(self) -> str:
        return self.__text