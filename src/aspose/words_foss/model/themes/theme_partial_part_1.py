from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base.language import Language
from dotnet.exceptions import Exception
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore


class Theme_partial_part_1:
    """Part 1 of Theme: a mixin that Theme inherits."""

    @staticmethod
    def apply(theme: Theme, runPr: RunPr) -> None:
        from aspose.words_foss.model.formatting import fontattr
        from aspose.words_foss.model.text.complexfontname import ComplexFontName
        from aspose.words_foss.model.text.runpr import RunPr

        # Theme can be null and it's OK. In this case all theme-related fonts should be resolved to Times.

        applied_pr = RunPr()

        apply_theme_color = False
        i = 0
        while i < runPr.count:
            key = runPr.get_key(i)
            value = runPr.get_by_index(i)
            if key in (fontattr.NameAscii, fontattr.NameFarEast, fontattr.NameOther, fontattr.NameBi):
                applied_pr.set_attr(key, ComplexFontName.from_name(ComplexFontName.resolve(value, theme)))
            elif key == fontattr.ThemeColor:
                # AM Apply theme color. The problem here is that we need to delete ThemeColor.
                # It has to be gone when ThemeColor and Color is combined into one attribute.
                apply_theme_color = True
            i += 1

        applied_pr.expand_to(runPr)
        if apply_theme_color:
            # AM. In common both Color and ThemeColor are present, so we need to just delete ThemeColor.
            # But it will be incorrect if only ThemeColor specified. We need to correctly resolve this color.
            runPr.remove(fontattr.ThemeColor)

    @staticmethod
    def built_in_theme() -> Theme:
        from aspose.words_foss.model.themes.theme import Theme

        # Implementing Singleton in C# http://msdn.microsoft.com/en-us/library/ms998558.aspx
        if Theme._Theme__default_theme is None:
            with Theme._Theme__default_theme_sync_root:
                if Theme._Theme__default_theme is None:
                    Theme._Theme__default_theme = Theme.read_built_in_theme("Aspose.Words.Resources.AllStyles2007.docx")

        return Theme._Theme__default_theme

    def create_theme_override(self) -> Theme:
        # Build theme override part which is theme itself but has another root element.
        theme_override = self.clone()

        self.theme_part.stream.seek(0)
        reader = AnyXmlReader(self.theme_part.stream)

        override_xml_stream = MemoryStream()
        builder = AnyXmlBuilder(override_xml_stream, False)

        builder.start_document("a:themeOverride")
        builder.write_attribute_string("xmlns:a", theme_override.theme_namespace)

        reader.read_child("theme")
        reader.read_child("themeElements")

        while not reader.is_end_element("themeElements"):
            builder.write_raw(reader.read_outer_xml())

        builder.end_document()

        override_xml_stream.position = 0

        theme_override.theme_part.stream = override_xml_stream

        return theme_override

    def get_font_name(self, themeFont: ThemeFontCore) -> str:
        from aspose.words_foss.model.themes.theme import Theme
        from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore

        # Select major or minor fonts.
        if (themeFont & ThemeFontCore.GroupMask) == ThemeFontCore.Major:
            theme_fonts = self._Theme__major_fonts
        else:
            theme_fonts = self._Theme__minor_fonts
        if theme_fonts is None:
            return None

        # Select theme font language and the default font to use in case the font specified by the language will not be found.
        region = themeFont & ThemeFontCore.RegionMask
        if region == ThemeFontCore.Ascii or region == ThemeFontCore.HAnsi:
            theme_font_lang = self._Theme__theme_font_languages.Latin
            default_font = theme_fonts.LatinFontInfo
        elif region == ThemeFontCore.Bidi:
            theme_font_lang = self._Theme__theme_font_languages.Bidi
            default_font = theme_fonts.ComplexScriptFontInfo
        elif region == ThemeFontCore.EastAsia:
            theme_font_lang = self._Theme__theme_font_languages.EastAsia
            default_font = theme_fonts.EastAsianFontInfo
        else:
            theme_font_lang = Language.NoProof
            default_font = None

        # Try to select the font specified by the theme font language.
        script = Theme.language_to_script(theme_font_lang)
        if stringutil.has_chars(script):
            supp_font = dictionaryextension.get_value_or_null(theme_fonts.supplemental_fonts, script)
            if supp_font is not None and stringutil.has_chars(supp_font.typeface):
                return supp_font.typeface

        # Ok, a font according to the theme font language is not specified, return the default font for the region.
        return default_font.name if default_font is not None else None

    @staticmethod
    def read_built_in_theme(resourceName: str) -> Theme:
        from aspose.words_foss import _builtin_resources
        stored = _builtin_resources.load_theme(resourceName)
        if stored is not None:
            return stored
        return Theme_partial_part_1._read_built_in_theme_port(resourceName)

    @staticmethod
    def _read_built_in_theme_port(resourceName: str) -> Theme:
        from aspose.words_foss.model.document.document import Document
        from aspose.words_foss.resourceutil import fetch_resource_stream

        try:
            # INSP DD: Do themes differ from word to word version? If yes we should probably consider Document.CompatibilityOptions.OptimizeFor
            with fetch_resource_stream(resourceName) as stream:
                doc = Document(stream, None, False)
                return doc.get_theme_internal()
        except Exception as e:
            # JAVA: Catch and rethrow RuntimeException for java.
            # This needed to not propagate throws exception clause to attribute fetching methods.
            raise InvalidOperationException("Cannot load built in theme from an embedded resource.", e)

    @staticmethod
    def theme_fonts_equals(a: Theme, b: Theme) -> bool:
        from aspose.words_foss.model.text.runpr import RunPr

        if a is b:
            return True

        if a is None:
            return False

        if b is None:
            return False

        for theme_font in RunPr.ThemeFontAttrs:
            if a.get_font_name(theme_font) != b.get_font_name(theme_font):
                return False

        return True

    @property
    def theme_namespace(self) -> str:
        return self._Theme__theme_namespace