from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat import CssFontFaceFormat
    from aspose.words_foss.rw.htmlcommon.dataurl import DataUrl
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    CssFontFaceFormat = _lazy_import(globals(), 'CssFontFaceFormat', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat', 'CssFontFaceFormat')
    DataUrl = _lazy_import(globals(), 'DataUrl', 'aspose.words_foss.rw.htmlcommon.dataurl', 'DataUrl')


def _ordinal_ignore_case_equals(a: str | None, b: str | None) -> bool:
    if a is None or b is None:
        return a is b
    return a.upper() == b.upper()


class CssFontSource:
    def __init__(self, isLocal: bool, nameOrUri: str, format: CssFontFaceFormat) -> None:
        self.__is_local = isLocal
        self.__name_or_uri = nameOrUri
        self.__format = self.detect_format(format)

    @staticmethod
    def create_external(uri: str, format: CssFontFaceFormat) -> CssFontSource:
        return CssFontSource(False, uri, format)

    @staticmethod
    def create_local(familyName: str) -> CssFontSource:
        return CssFontSource(True, familyName, CssFontFaceFormat.Unknown)

    def detect_format(self, format: CssFontFaceFormat) -> CssFontFaceFormat:
        if (format == CssFontFaceFormat.EmbeddedOpentype) or self.has_extension("eot") or self.has_media_type("eot"):
            return CssFontFaceFormat.EmbeddedOpentype
        if (format == CssFontFaceFormat.Woff) or self.has_extension("woff") or self.has_media_type("woff"):
            return CssFontFaceFormat.Woff
        if (format == CssFontFaceFormat.TrueType) or self.has_extension("ttf") or self.has_media_type("ttf"):
            return CssFontFaceFormat.TrueType
        return CssFontFaceFormat.Unknown

    @property
    def format(self) -> CssFontFaceFormat:
        return self.__format

    def has_extension(self, extension: str) -> bool:
        file_extension = uriutil.get_extension("", self.__name_or_uri)
        return _ordinal_ignore_case_equals(extension, file_extension)

    def has_media_type(self, mediaType: str) -> bool:
        data_url = DataUrl.parse(self.__name_or_uri)
        return (data_url is not None) and CssFontSource.is_font_with_type(data_url.media_type, mediaType)

    @staticmethod
    def is_font_with_type(mediaType: str, fontType: str) -> bool:
        return (_ordinal_ignore_case_equals(mediaType, "font/" + fontType)
                or _ordinal_ignore_case_equals(mediaType, "application/x-font-" + fontType))

    @property
    def is_local(self) -> bool:
        return self.__is_local

    @property
    def is_supported_format(self) -> bool:
        return self.__format in (
            CssFontFaceFormat.Woff,
            CssFontFaceFormat.EmbeddedOpentype,
            CssFontFaceFormat.TrueType,
        )

    @property
    def name_or_uri(self) -> str:
        return self.__name_or_uri