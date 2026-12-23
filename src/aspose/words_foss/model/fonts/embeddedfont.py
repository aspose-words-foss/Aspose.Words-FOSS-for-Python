from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.embeddedopentype import eotfontfiler
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
else:
    eotfontfiler = _lazy_import(globals(), 'eotfontfiler', 'aspose.foundation.fonts.embeddedopentype', 'eotfontfiler')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    EmbeddedFontFormat = _lazy_import(globals(), 'EmbeddedFontFormat', 'aspose.words_foss.model.fonts.embeddedfontformat', 'EmbeddedFontFormat')


class EmbeddedFont:
    def __init__(self, fontData: list[int], format: EmbeddedFontFormat, style: EmbeddedFontStyle, isSubsetted: bool) -> None:
        if fontData is None:
            raise ArgumentNullException("fontData")

        self.__data: list[int] = fontData
        self.__format: EmbeddedFontFormat = format
        self.__style: EmbeddedFontStyle = style
        self.__is_subsetted: bool = isSubsetted

    @property
    def data(self) -> list[int]:
        return self.__data

    @property
    def format(self) -> EmbeddedFontFormat:
        return self.__format

    def get_as_eot(self, fontName: str) -> EmbeddedFont:
        if self.__data is None:
            return None

        if self.__format == EmbeddedFontFormat.EmbeddedOpenType:
            return self

        eot_data = None
        try:
            eot_data = eotfontfiler.compress_open_type_to_eot(self.__data, fontName, self.__is_subsetted)
        except Exception:
            # Ignore any errors.
            pass

        if eot_data is None:
            return None

        return EmbeddedFont(eot_data, EmbeddedFontFormat.EmbeddedOpenType, self.__style, self.__is_subsetted)

    def get_as_open_type(self) -> EmbeddedFont:
        if self.__data is None:
            return None

        if self.__format == EmbeddedFontFormat.OpenType:
            return self

        open_type_data = eotfontfiler.try_extract_open_type_from_eot(self.__data)

        return None if open_type_data is None else EmbeddedFont(open_type_data, EmbeddedFontFormat.OpenType, self.__style, self.__is_subsetted)

    @property
    def is_subsetted(self) -> bool:
        return self.__is_subsetted

    @property
    def style(self) -> EmbeddedFontStyle:
        return self.__style