from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts import fontutil
    from aspose.foundation.fonts.truetype.fontunicoderanges import FontUnicodeRanges
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.io import streamutil
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.fonts.embeddedfont import EmbeddedFont
    from aspose.words_foss.model.fonts.embeddedfontcollection import EmbeddedFontCollection
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.embeddedfontstyle import EmbeddedFontStyle
    from aspose.words_foss.model.fonts.fontembeddinglicensingrights import FontEmbeddingLicensingRights
    from aspose.words_foss.model.fonts.fontfamily import FontFamily
    from aspose.words_foss.model.fonts.fontpitch import FontPitch
    from aspose.words_foss.model.fonts.fontsignature import FontSignature
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    FontUnicodeRanges = _lazy_import(globals(), 'FontUnicodeRanges', 'aspose.foundation.fonts.truetype.fontunicoderanges', 'FontUnicodeRanges')
    TTFont = _lazy_import(globals(), 'TTFont', 'aspose.foundation.fonts.truetype.ttfont', 'TTFont')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    EmbeddedFont = _lazy_import(globals(), 'EmbeddedFont', 'aspose.words_foss.model.fonts.embeddedfont', 'EmbeddedFont')
    EmbeddedFontCollection = _lazy_import(globals(), 'EmbeddedFontCollection', 'aspose.words_foss.model.fonts.embeddedfontcollection', 'EmbeddedFontCollection')
    EmbeddedFontFormat = _lazy_import(globals(), 'EmbeddedFontFormat', 'aspose.words_foss.model.fonts.embeddedfontformat', 'EmbeddedFontFormat')
    EmbeddedFontStyle = _lazy_import(globals(), 'EmbeddedFontStyle', 'aspose.words_foss.model.fonts.embeddedfontstyle', 'EmbeddedFontStyle')
    FontEmbeddingLicensingRights = _lazy_import(globals(), 'FontEmbeddingLicensingRights', 'aspose.words_foss.model.fonts.fontembeddinglicensingrights', 'FontEmbeddingLicensingRights')
    FontFamily = _lazy_import(globals(), 'FontFamily', 'aspose.words_foss.model.fonts.fontfamily', 'FontFamily')
    FontPitch = _lazy_import(globals(), 'FontPitch', 'aspose.words_foss.model.fonts.fontpitch', 'FontPitch')
    FontSignature = _lazy_import(globals(), 'FontSignature', 'aspose.words_foss.model.fonts.fontsignature', 'FontSignature')


class FontInfo:
    PanoseLength: int = 10
    SigLength: int = 24
    MaxFontNameLength: int = 31

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, name: str, /) -> None: ...

    def __init__(self, name: str = ..., /) -> None:
        self.__pitch: FontPitch = FontPitch(0)
        self.__is_true_type: bool = True
        self.__family: FontFamily = FontFamily(0)
        self.__weight: int = 0
        self.__charset: int = fontutil.UndefinedCharset
        self.__iana_charset: str = None
        self.__panose: list[int] = None
        self.__sig: list[int] = None
        self.__name: str = ""
        self.__alt_name: str = ""
        self.__embedded_fonts: EmbeddedFontCollection = None
        if name is not ...:
            self.set_name(name)

    @overload
    def add_embedded_font(self, fontData: list[int], fontFormat: EmbeddedFontFormat, fontStyle: EmbeddedFontStyle, isSubsetted: bool, /) -> None: ...

    @overload
    def add_embedded_font(self, ttFont: TTFont, /) -> None: ...

    def add_embedded_font(self, fontData: list[int] | TTFont, fontFormat: EmbeddedFontFormat = ..., fontStyle: EmbeddedFontStyle = ..., isSubsetted: bool = ..., /) -> None:
        if isinstance(fontData, TTFont):
            tt_font = fontData
            with tt_font.data.open_stream() as font_data_stream:
                font_data = streamutil.copy_stream_to_byte_array(font_data_stream)
                style = FontInfo.font_style_to_embedded_font_style(tt_font.style)
                self.add_embedded_font(font_data, EmbeddedFontFormat.OpenType, style, False)
            return
        if self.__embedded_fonts is None:
            self.__embedded_fonts = EmbeddedFontCollection()
        self.__embedded_fonts.add(EmbeddedFont(fontData, fontFormat, fontStyle, isSubsetted))

    @property
    def alt_name(self) -> str:
        return self.__alt_name

    @alt_name.setter
    def alt_name(self, value: str) -> None:
        if value is None:
            raise ArgumentNullException("value")
        self.__alt_name = value

    @property
    def charset(self) -> int:
        if self.is_charset_defined:
            return self.__charset
        charset = fontutil.resolve_charset(self.__iana_charset, self.__name)
        return charset if charset != fontutil.UndefinedCharset else fontutil.AnsiCharset

    @charset.setter
    def charset(self, value: int) -> None:
        self.__charset = value
        if self.is_charset_defined:
            self.__iana_charset = None

    def clone(self) -> FontInfo:
        # Don't think I need to clone other fields.
        lhs = copy.copy(self)

        if self.__embedded_fonts is not None:
            lhs.__embedded_fonts = self.__embedded_fonts.clone()

        if self.__panose is not None:
            lhs.__panose = list(self.__panose)

        if self.__sig is not None:
            lhs.__sig = list(self.__sig)

        return lhs

    @property
    def embedding_licensing_rights(self) -> FontEmbeddingLicensingRights:
        # Note: In theory there may be different fsType values on different embedded fonts.
        # Do not consider this case for now because it is a rare case.
        font = self.get_embedded_font_parsed_any_style()
        return FontEmbeddingLicensingRights.from_fs_type(font.fs_type) if font is not None else None

    @property
    def family(self) -> FontFamily:
        return self.__family

    @family.setter
    def family(self, value: FontFamily) -> None:
        self.__family = value

    @staticmethod
    def font_style_to_embedded_font_style(style: FontStyle) -> EmbeddedFontStyle:
        if ((style & FontStyle.Italic) != 0) and ((style & FontStyle.Bold) != 0):
            return EmbeddedFontStyle.BoldItalic
        if (style & FontStyle.Italic) != 0:
            return EmbeddedFontStyle.Italic
        if (style & FontStyle.Bold) != 0:
            return EmbeddedFontStyle.Bold
        return EmbeddedFontStyle.Regular

    def get_alt_name_list(self) -> list[str]:
        answer: list[str] = []
        for font_name in self.__alt_name.split(","):
            font_name_trimmed = font_name.strip(" ")
            if stringutil.has_chars(font_name_trimmed):
                answer.append(font_name_trimmed)
        return answer

    def get_embedded_font(self, format: EmbeddedFontFormat, style: EmbeddedFontStyle) -> list[int]:
        if self.__embedded_fonts is None:
            return None
        embedded_font = self.__embedded_fonts.get(format, style)
        return None if embedded_font is None else embedded_font.data

    def get_embedded_font_as_open_type(self, style: EmbeddedFontStyle) -> list[int]:
        if self.__embedded_fonts is None:
            return None
        return self.__embedded_fonts.get_open_type_data(style)

    def get_embedded_font_parsed(self, style: FontStyle) -> TTFont:
        if self.__embedded_fonts is None:
            return None
        return self.__embedded_fonts.get_tt_font(FontInfo.font_style_to_embedded_font_style(style))

    def get_embedded_font_parsed_any_style(self) -> TTFont:
        if self.__embedded_fonts is None:
            return None
        return self.__embedded_fonts.get_tt_font_any_style()

    def get_embedded_font_with_data(self, style: FontStyle) -> EmbeddedFont:
        if self.__embedded_fonts is None:
            return None

        embedded_style = FontInfo.font_style_to_embedded_font_style(style)

        font = self.__embedded_fonts.get(EmbeddedFontFormat.OpenType, embedded_style)
        if font is not None and font.data is not None:
            return font

        font = self.__embedded_fonts.get(EmbeddedFontFormat.EmbeddedOpenType, embedded_style)
        if font is not None and font.data is not None:
            return font

        return None

    @overload
    def get_embedded_fonts(self, format: EmbeddedFontFormat, /) -> list[EmbeddedFont]: ...

    @overload
    def get_embedded_fonts(self) -> list[EmbeddedFont]: ...

    def get_embedded_fonts(self, format: EmbeddedFontFormat = ..., /) -> list[EmbeddedFont]:
        if format is not ...:
            if self.__embedded_fonts is None:
                return None
            return self.__embedded_fonts.get_fonts(format)

        if self.has_embedded_fonts_by_format(EmbeddedFontFormat.OpenType):
            return self.get_embedded_fonts(EmbeddedFontFormat.OpenType)

        if self.has_embedded_fonts_by_format(EmbeddedFontFormat.EmbeddedOpenType):
            return self.get_embedded_fonts(EmbeddedFontFormat.EmbeddedOpenType)

        return None

    def get_embedded_fonts_count(self, fontFormat: EmbeddedFontFormat) -> int:
        embedded_fonts_count = 0

        embedded_fonts = self.get_embedded_fonts(fontFormat)

        if embedded_fonts is not None:
            for embedded_font in embedded_fonts:
                if embedded_font is not None:
                    embedded_fonts_count += 1

        return embedded_fonts_count

    def get_unicode_ranges(self) -> FontUnicodeRanges:
        ranges = FontUnicodeRanges.Empty if self.__sig is None else FontUnicodeRanges(self.__sig, 0)
        return ranges

    @property
    def has_embedded_fonts(self) -> bool:
        return (self.has_embedded_fonts_by_format(EmbeddedFontFormat.OpenType) or
                self.has_embedded_fonts_by_format(EmbeddedFontFormat.EmbeddedOpenType))

    def has_embedded_fonts_by_format(self, fontFormat: EmbeddedFontFormat) -> bool:
        return self.get_embedded_fonts_count(fontFormat) != 0

    def has_embedded_fonts_by_style(self, fontStyle: FontStyle) -> bool:
        return self.get_embedded_font_with_data(fontStyle) is not None

    @property
    def iana_charset(self) -> str:
        if stringutil.has_chars(self.__iana_charset):
            return self.__iana_charset

        if self.is_charset_defined:
            return fontutil.iana_name_by_charset(self.__charset)
        else:
            return ""

    @iana_charset.setter
    def iana_charset(self, value: str) -> None:
        self.__iana_charset = value
        if stringutil.has_chars(self.__iana_charset):
            self.__charset = fontutil.UndefinedCharset

    @property
    def is_charset_defined(self) -> bool:
        return self.__charset != fontutil.UndefinedCharset

    @property
    def is_true_type(self) -> bool:
        return self.__is_true_type

    @is_true_type.setter
    def is_true_type(self, value: bool) -> None:
        self.__is_true_type = value

    def merge(self, srcFontInfo: FontInfo) -> None:
        self.merge_attributes(srcFontInfo)

        if srcFontInfo.__embedded_fonts is None:
            return

        if self.__embedded_fonts is None:
            self.__embedded_fonts = EmbeddedFontCollection()

        self.__embedded_fonts.merge(srcFontInfo.__embedded_fonts)

    def merge_attributes(self, srcFontInfo: FontInfo) -> None:

        if self.__pitch == FontPitch.Default:
            self.__pitch = srcFontInfo.__pitch

        if self.__alt_name == "":
            self.__alt_name = srcFontInfo.__alt_name

        if self.__family == FontFamily.Auto:
            self.__family = srcFontInfo.__family

        if self.__weight == 0:
            self.__weight = srcFontInfo.__weight

        if self.__is_true_type:
            self.__is_true_type = srcFontInfo.__is_true_type

        if ((not self.is_charset_defined) or (self.__charset == fontutil.AnsiCharset)) and not stringutil.has_chars(self.__iana_charset):
            self.__charset = srcFontInfo.__charset
            self.__iana_charset = srcFontInfo.__iana_charset

        # It's safer to make clones of arrays here but
        # the behaviour is kept consistent with Clone().
        if self.__panose is None:
            self.__panose = srcFontInfo.__panose

        if self.__sig is None:
            self.__sig = srcFontInfo.__sig

        # If signature was not taken from merged font lets build it.
        signature = FontSignature(self.__sig)
        signature.add_charset(srcFontInfo.charset)
        signature.add_charset(self.__charset)
        self.__sig = signature.data

    @property
    def name(self) -> str:
        return self.__name

    @property
    def panose(self) -> list[int]:
        return self.__panose

    @panose.setter
    def panose(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        if value is not None and len(value) != FontInfo.PanoseLength:
            raise ArgumentException("Incorrect array length.")
        self.__panose = value

    @property
    def pitch(self) -> FontPitch:
        return self.__pitch

    @pitch.setter
    def pitch(self, value: FontPitch) -> None:
        self.__pitch = value

    def remove_embedded_fonts(self) -> None:
        self.__embedded_fonts = None

    def set_name(self, name: str) -> None:
        if name is None:
            raise ArgumentNullException("name")


        self.__name = name

    @property
    def sig(self) -> list[int]:
        return self.__sig

    @sig.setter
    def sig(self, value: list[int]) -> None:
        if value is not None and len(value) != FontInfo.SigLength:
            raise ArgumentException("Incorrect array length.")
        self.__sig = value

    @property
    def weight(self) -> int:
        return self.__weight

    @weight.setter
    def weight(self, value: int) -> None:
        self.__weight = value

    get_embedded_font = _api.as_bytes(get_embedded_font)
    get_embedded_font_as_open_type = _api.as_bytes(get_embedded_font_as_open_type)
    panose = _api.as_bytes(panose)


from inspect import getattr_static as _static

FontInfo.__init__ = _api.keywords(_static(FontInfo, '__init__'), False, [[], ['name']])
