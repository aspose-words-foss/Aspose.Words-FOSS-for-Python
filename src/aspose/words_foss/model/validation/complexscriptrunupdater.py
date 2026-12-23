from __future__ import annotations

from aspose.foundation.base.language import Language
from aspose.words_foss.model.text.run import Run
from aspose.foundation import _fast_paths
from aspose.words_foss import _builtin_resources
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.fonts.truetype.fontunicoderanges import FontUnicodeRanges
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    FontUnicodeRanges = _lazy_import(globals(), 'FontUnicodeRanges', 'aspose.foundation.fonts.truetype.fontunicoderanges', 'FontUnicodeRanges')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')


def _utf16_units(text: str) -> list[str]:
    data = text.encode("utf-16-le", "surrogatepass")
    return [chr(int.from_bytes(data[i:i + 2], "little")) for i in range(0, len(data), 2)]


class ComplexScriptRunUpdater:
    __override_locales: list[ComplexScriptRunUpdater.CharacterInfo]
    __override_emojis: list[ComplexScriptRunUpdater.CharacterInfo]

    class CharacterInfo:
        def __init__(self, fromCharCode: int, toCharCode: int, language: Language, fontName: str, setComplexScript: bool) -> None:
            self.__from_char_code: int = fromCharCode
            self.__to_char_code: int = toCharCode
            self.__language: Language = language
            self.__font_name: str = fontName
            self.__set_complex_script: bool = setComplexScript

        @property
        def font_name(self) -> str:
            return self.__font_name

        @property
        def from_char_code(self) -> int:
            return self.__from_char_code

        @property
        def language(self) -> Language:
            return self.__language

        @property
        def set_complex_script(self) -> bool:
            return self.__set_complex_script

        @property
        def to_char_code(self) -> int:
            return self.__to_char_code

    @classmethod
    def _static_init(cls) -> None:
        cls.__override_locales = cls.get_override_locales()
        cls.__override_emojis = cls.get_override_emojes()

    @staticmethod
    def do_process(run: Run) -> None:
        if _fast_paths.ENABLED:
            text = run.text
            if (_builtin_resources.char_search("complex_script_override")(text) is None
                    and _builtin_resources.surrogate_search(text) is None):
                return
        last_info = None
        units_of = None
        text = None

        i = 0
        while i < run.get_text_length():
            run_text = run.text
            if run_text is not units_of:
                units_of = run_text
                text = _utf16_units(run_text)

            # WORDSNET-19668 Try to get information about the surrogate char, which is an emoji.
            this_info = None
            if (i + 1 < run.get_text_length()
                    and 0xD800 <= ord(text[i]) <= 0xDBFF
                    and 0xDC00 <= ord(text[i + 1]) <= 0xDFFF):
                char_code = unicodeutil.convert_to_utf_32(text[i], text[i + 1])
                this_info = ComplexScriptRunUpdater.get_surrogate_character_info(char_code)
            surrogate = this_info is not None

            if not surrogate:
                this_info = ComplexScriptRunUpdater.get_character_info(text[i])

            if last_info is not this_info:
                new_run = run.split_before(i)
                i = 0

                if last_info is not None:
                    ComplexScriptRunUpdater.force_run_attributes(new_run, last_info)

            # Increase because the surrogate char consists of two Unicode chars.
            if surrogate:
                i += 1
            i += 1

            last_info = this_info

        if last_info is not None:
            ComplexScriptRunUpdater.force_run_attributes(run, last_info)

    @staticmethod
    def force_run_attributes(run: Run, charInfo: ComplexScriptRunUpdater.CharacterInfo) -> None:
        is_complex_script = inlinehelper.get_bool(run, fontattr.ComplexScript)

        if charInfo.set_complex_script:
            # WORDSNET-16910 Update size and formatting, when the "ComplexScript" attribute is not set.
            if not is_complex_script:
                ComplexScriptRunUpdater.update_complex_script_formatting(run)

            run.run_pr.set_attr(fontattr.ComplexScript, AttrBoolEx.True_)

        if charInfo.language != Language.LanguageNotSet:
            run.run_pr.set_attr(fontattr.LocaleIdBi, int(charInfo.language))

        # Change font info in run
        if charInfo.font_name == run.font.name or run.get_text_length() == 0:
            # If required font is already set or text is empty ignore run.
            return

        # First try to get information from FontInfo.Signature to know whether font has this character.
        ch = run.text[0]
        # WORDSNET-17046 Use appropriate font name depending on original value of the "ComplexScript" flag.
        effective_font_name = run.font.name_bi if is_complex_script else run.font.name
        info = run.document.font_infos[effective_font_name]

        if info is not None and not info.get_unicode_ranges().equals(FontUnicodeRanges.Empty):
            # Document has font info, check if font contains glyph, if doesn't contain, change font to default
            set_font = not info.get_unicode_ranges().is_char_in_functional_range(ord(ch))
        else:
            # Document doesn't contain font info, may be user want to override standard font, for example set Arial Unicode MS
            # In this case we need to load font and check if it contains glyph.

            # This case is rare and should not affect performance in common case.
            cur_font = run.document.font_provider.get_tt_font(effective_font_name, FontStyle.Regular)

            # If unable to load selected font info or font doesn't contain glyph, change it to default for language.
            set_font = cur_font is None or not cur_font.glyphs.contains_char_code(ord(ch), True)

        if set_font:
            run.font.name = charInfo.font_name

    @staticmethod
    def get_character_info(ch: str) -> ComplexScriptRunUpdater.CharacterInfo:
        code = ord(ch)
        for char_info in ComplexScriptRunUpdater.__override_locales:
            if char_info.from_char_code <= code <= char_info.to_char_code:
                return char_info

        return None

    @staticmethod
    def get_override_emojes() -> list[ComplexScriptRunUpdater.CharacterInfo]:
        return [
            # Emoticons.
            ComplexScriptRunUpdater.CharacterInfo(0x1F600, 0x1F64F, Language.LanguageNotSet, "Segoe UI Emoji", False),
        ]

    @staticmethod
    def get_override_locales() -> list[ComplexScriptRunUpdater.CharacterInfo]:
        return [
            # For these languages MS Word set locale, complex script and font
            ComplexScriptRunUpdater.CharacterInfo(0x0D80, 0x0DFF, Language.Sinhalese, "Iskoola Pota", True),
            ComplexScriptRunUpdater.CharacterInfo(0x0E00, 0x0E7F, Language.ThaiThailand, "Angsana New", True),
            ComplexScriptRunUpdater.CharacterInfo(0x1800, 0x18FF, Language.MongolianMongolian, "Mongolian Baiti", True),

            # For these languages MS Word sets only font but not locale or complex script flag
            ComplexScriptRunUpdater.CharacterInfo(0x1200, 0x137F, Language.LanguageNotSet, "Nyala", False),
            ComplexScriptRunUpdater.CharacterInfo(0x16A0, 0x16FF, Language.LanguageNotSet, "Segoe UI Historic", False),  # Runic
            ComplexScriptRunUpdater.CharacterInfo(0x1780, 0x17FF, Language.LanguageNotSet, "DaunPenh", False),

            # WORDSNET-16856 It's a range with a single symbol. Mimic MSW for Mac.
            ComplexScriptRunUpdater.CharacterInfo(0x2060, 0x2060, Language.LanguageNotSet, "Segoe UI Symbol", False),
        ]

    @staticmethod
    def get_surrogate_character_info(charCode: int) -> ComplexScriptRunUpdater.CharacterInfo:
        for char_info in ComplexScriptRunUpdater.__override_emojis:
            if char_info.from_char_code <= charCode <= char_info.to_char_code:
                return char_info

        return None

    @staticmethod
    def try_get_surrogate_character_info(run: Run, indexChar: int) -> ComplexScriptRunUpdater.CharacterInfo:
        text = _utf16_units(run.text)

        if (indexChar + 1 < run.get_text_length()
                and 0xD800 <= ord(text[indexChar]) <= 0xDBFF
                and 0xDC00 <= ord(text[indexChar + 1]) <= 0xDFFF):
            char_code = unicodeutil.convert_to_utf_32(text[indexChar], text[indexChar + 1])
            return ComplexScriptRunUpdater.get_surrogate_character_info(char_code)

        return None

    @staticmethod
    def update_complex_script_formatting(run: Run) -> None:
        size = int(inlinehelper.fetch_attr(run, fontattr.Size))
        size_bi = int(inlinehelper.fetch_attr(run, fontattr.SizeBi))
        if size != size_bi:
            run.run_pr[fontattr.SizeBi] = size

        is_bold = inlinehelper.get_bool(run, fontattr.Bold)
        if is_bold != inlinehelper.get_bool(run, fontattr.BoldBi):
            run.run_pr[fontattr.BoldBi] = AttrBoolEx.from_bool(is_bold)

        is_italic = inlinehelper.get_bool(run, fontattr.Italic)
        if is_italic != inlinehelper.get_bool(run, fontattr.ItalicBi):
            run.run_pr[fontattr.ItalicBi] = AttrBoolEx.from_bool(is_italic)


ComplexScriptRunUpdater._static_init()