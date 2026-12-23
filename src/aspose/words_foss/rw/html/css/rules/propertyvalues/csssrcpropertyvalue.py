from __future__ import annotations
from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import cssescape
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat import CssFontFaceFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontsource import CssFontSource
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.values.cssurivalue import CssUriValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from dotnet.encoding import StringBuilder
else:
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    CssFontFaceFormat = _lazy_import(globals(), 'CssFontFaceFormat', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat', 'CssFontFaceFormat')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')
    CssStringValue = _lazy_import(globals(), 'CssStringValue', 'aspose.words_foss.rw.html.css.rules.values.cssstringvalue', 'CssStringValue')
    CssUriValue = _lazy_import(globals(), 'CssUriValue', 'aspose.words_foss.rw.html.css.rules.values.cssurivalue', 'CssUriValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssSrcPropertyValue(CssPropertyValue):
    def __init__(self, fontSources: list[CssFontSource]) -> None:
        super().__init__(CssSrcPropertyValue.convert_sources_to_css_values(fontSources))
        self.__font_sources = fontSources

    @staticmethod
    def convert_sources_to_css_values(fontSources: list[CssFontSource]) -> CssValueList:
        css_values = CssValueList()
        for font_source in fontSources:
            if font_source.is_local:
                css_values.add(CssFunctionValue("local", CssStringValue(font_source.name_or_uri)))
            else:
                css_values.add(CssUriValue(font_source.name_or_uri))
                if font_source.is_supported_format:
                    css_values.add(
                        CssFunctionValue(
                            "format",
                            CssStringValue(CssSrcPropertyValue.format_to_string(font_source.format)),
                        )
                    )
        return css_values

    @property
    def font_sources(self) -> list[CssFontSource]:
        return self.__font_sources

    @staticmethod
    def format_to_string(format: CssFontFaceFormat) -> str:
        if format == CssFontFaceFormat.Collection:
            return "collection"
        if format == CssFontFaceFormat.EmbeddedOpentype:
            return "embedded-opentype"
        if format == CssFontFaceFormat.OpenType:
            return "opentype"
        if format == CssFontFaceFormat.Svg:
            return "svg"
        if format == CssFontFaceFormat.TrueType:
            return "truetype"
        if format == CssFontFaceFormat.Woff:
            return "woff"
        if format == CssFontFaceFormat.Woff2:
            return "woff2"
        return ""

    def value_to_css(self, sb: StringBuilder) -> None:
        delimiter = ", "
        font_sources = self.font_sources
        i = 0
        while i < len(font_sources):
            if i != 0:
                sb.append(delimiter)
            font_source = font_sources[i]
            if font_source.is_local:
                sb.append("local('")
                sb.append(cssescape.escape_single_quoted_string(font_source.name_or_uri))
                sb.append("')")
            else:
                sb.append("url('")
                sb.append(cssescape.escape_single_quoted_string(font_source.name_or_uri))
                sb.append("')")

                if font_source.is_supported_format:
                    sb.append(' ')
                    sb.append("format(")
                    sb.append(CssSrcPropertyValue.format_to_string(font_source.format))
                    sb.append(')')
            i += 1