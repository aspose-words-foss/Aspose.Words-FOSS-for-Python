from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.foundation.fonts.woff import woffconverter
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat import CssFontFaceFormat
    from aspose.words_foss.rw.html.css.rules.cssfontfacerule import CssFontFaceRule
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.fonts.embeddedfontformat import EmbeddedFontFormat
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')
    woffconverter = _lazy_import(globals(), 'woffconverter', 'aspose.foundation.fonts.woff', 'woffconverter')
    CssFontFaceFormat = _lazy_import(globals(), 'CssFontFaceFormat', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat', 'CssFontFaceFormat')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    EmbeddedFontFormat = _lazy_import(globals(), 'EmbeddedFontFormat', 'aspose.words_foss.model.fonts.embeddedfontformat', 'EmbeddedFontFormat')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class CssFontFaceProvider:
    def __init__(self, fontFaceRules: list[CssFontFaceRule], baseUri: str, resourceLoader: HtmlResourceLoader, document: Document) -> None:
        self.__font_face_rules: list[CssFontFaceRule] = fontFaceRules
        self.__base_uri: str = baseUri
        self.__resource_loader: HtmlResourceLoader = resourceLoader
        self.__document: Document = document
        self.__processed_font_families: CaseInsensitiveHashSet = CaseInsensitiveHashSet()

    def embed_font(self, fontFamily: str, isEot: bool, fontData: list[int], fontFaceRule: CssFontFaceRule) -> None:
        font_info = FontInfo(fontFamily)

        embedded_font_format = EmbeddedFontFormat.EmbeddedOpenType if isEot else EmbeddedFontFormat.OpenType

        font_info.add_embedded_font(
            fontData,
            embedded_font_format,
            fontFaceRule.get_embedded_font_style(),
            False)
        font = font_info.get_embedded_font_parsed_any_style()
        if (font is not None) and font.is_print_preview:
            self.warn(
                WarningType.FontEmbedding,
                f"The loaded font has license restrictions on embedding. '{fontFamily}' only has `Print & Preview` permissions.")

        self.__document.font_infos.merge(font_info)

    def import_font_face_to_document(self, fontFamily: str) -> bool:
        if self.__processed_font_families.contains(fontFamily):
            return True

        for font_face_rule in self.__font_face_rules:
            if not font_face_rule.declares_font_family(fontFamily):
                continue

            sources = font_face_rule.get_sources()
            if sources is None:
                continue

            for source in sources:
                font_data = None

                if source.is_local:
                    font = self.__document.font_provider.get_tt_font(source.name_or_uri, font_face_rule.get_font_style())
                    if font is not None:
                        if stringutil.equals_ignore_case(fontFamily, source.name_or_uri):
                            return True
                        font_data = font.data.get_font_bytes()
                else:
                    if not source.is_supported_format:
                        continue

                    font_data = self.__resource_loader.load_font(self.__base_uri, source.name_or_uri)
                    if (source.format == CssFontFaceFormat.Woff) and (font_data is not None):
                        font_data = woffconverter.convert(MemoryStream(font_data))

                if font_data is not None:
                    self.embed_font(
                        fontFamily,
                        source.format == CssFontFaceFormat.EmbeddedOpentype,
                        font_data,
                        font_face_rule)
                    self.__processed_font_families.add(fontFamily)
                    return True

        return False

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.__document.warning_callback is not None:
            self.__document.warning_callback.warning(
                WarningInfo(warningType, WarningSource.Html, description))