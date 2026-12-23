from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import unicodeutil
    from aspose.foundation.bidi.stringutf32enumerator import StringUtf32Enumerator
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.fonts.ifontprovider import IFontProvider
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.rw.html.reader.htmlcachedfont import HtmlCachedFont
    from aspose.words_foss.rw.html.reader.htmlfontfallbackrange import HtmlFontFallbackRange
    from aspose.words_foss.rw.html.reader.htmlfontfallbackrangebuilder import HtmlFontFallbackRangeBuilder
    from aspose.words_foss.model.document import wordutil
else:
    unicodeutil = _lazy_import(globals(), 'unicodeutil', 'aspose.foundation.bidi', 'unicodeutil')
    StringUtf32Enumerator = _lazy_import(globals(), 'StringUtf32Enumerator', 'aspose.foundation.bidi.stringutf32enumerator', 'StringUtf32Enumerator')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    HtmlCachedFont = _lazy_import(globals(), 'HtmlCachedFont', 'aspose.words_foss.rw.html.reader.htmlcachedfont', 'HtmlCachedFont')
    HtmlFontFallbackRange = _lazy_import(globals(), 'HtmlFontFallbackRange', 'aspose.words_foss.rw.html.reader.htmlfontfallbackrange', 'HtmlFontFallbackRange')
    HtmlFontFallbackRangeBuilder = _lazy_import(globals(), 'HtmlFontFallbackRangeBuilder', 'aspose.words_foss.rw.html.reader.htmlfontfallbackrangebuilder', 'HtmlFontFallbackRangeBuilder')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')


class HtmlFontFallbackUtil:
    __empty_indexes: list[int] = []

    def __init__(self, fontProvider: IFontProvider) -> None:
        self.__font_provider: IFontProvider = fontProvider
        self.__cached_fonts: StringToObjDictionary[HtmlCachedFont] = StringToObjDictionary(False)

    def get_cached_font(self, category: CharacterCategory, font: Font) -> HtmlCachedFont:
        if category == CharacterCategory.Ascii:
            family_name = font.name_ascii
        elif category == CharacterCategory.ComplexScript:
            family_name = font.name_bi
        elif category == CharacterCategory.FarEast:
            family_name = font.name_far_east
        elif category == CharacterCategory.Other:
            family_name = font.name_other
        else:
            family_name = font.name_other

        result = self.__cached_fonts[family_name]
        if result is None:
            result = HtmlCachedFont(self.__font_provider, family_name)
            self.__cached_fonts.add(family_name, result)
        return result

    @staticmethod
    def get_character_category(utf32Char: int) -> CharacterCategory:
        # We should probably also consider character category hints here, but this would complicate the code.
        # It is unlikely that we will have a category hint, however, because this code is used mainly when building
        # a document from scratch.
        if utf32Char <= 0xFFFF:
            return wordutil.get_character_category(utf32Char & 0xFFFF)
        return CharacterCategory.Other

    def get_font_fallback_ranges(self, text: str, font: Font) -> list[HtmlFontFallbackRange]:

        missing_character_indexes = self.get_indexes_of_characters_without_glyphs(text, font)

        if len(missing_character_indexes) == 0:
            # The fast path. No font changes are needed.
            return [HtmlFontFallbackRange(text)]
        # The slow path. Find fallback fonts for each missing glyph.
        return self.split_into_font_fallback_ranges(text, font, missing_character_indexes)

    def get_indexes_of_characters_without_glyphs(self, text: str, font: Font) -> list[int]:
        # We delay instantiation of the resulting list, because it is rarely needed (situations where a font contains
        # no glyph for a character are uncommon).
        result = None

        # The category here was chosen arbitrarily. We just need something to start with.
        last_category = CharacterCategory.Ascii
        cached_font = self.get_cached_font(last_category, font)

        # Process the text character-by-character.
        enumerator = StringUtf32Enumerator(text)
        while enumerator.move_next():
            code = enumerator.current
            category = self.get_character_category(code)

            # The font changes only when the character category changes, so we can reuse the last font if the category
            # has not changed.
            if category != last_category:
                cached_font = self.get_cached_font(category, font)
                last_category = category

            # Check glyph availability.
            if not cached_font.has_glyph_for(code):
                # Delayed instantiation of the resulting list.
                if result is None:
                    result = IntList()
                result.add(enumerator.offset)

        if result is None:
            return HtmlFontFallbackUtil.__empty_indexes
        return result.to_array()

    def split_into_font_fallback_ranges(self, text: str, font: Font, missingCharacterIndexes: list[int]) -> list[HtmlFontFallbackRange]:
        last_unprocessed_index = 0
        range_builder = HtmlFontFallbackRangeBuilder()
        for missing_character_index in missingCharacterIndexes:

            # Append a range of characters that do not require fallback (have glyphs in the font).
            if missing_character_index > last_unprocessed_index:
                range_text = text[last_unprocessed_index:missing_character_index]
                range_builder.append(range_text, None)

            # Determine a fallback font required to render the current missing character.
            missing_character_code = unicodeutil.convert_to_utf_32(text, missing_character_index)
            category = self.get_character_category(missing_character_code)
            cached_font = self.get_cached_font(category, font)
            # If the fallback font cannot be found, the fallback font name will be null
            # and font fallback will be disabled for the character.
            fallback_font_name = cached_font.get_fallback_font_name(missing_character_code, self.__font_provider)
            # Append the current missing character to fallback ranges.
            missing_character_text = unicodeutil.convert_from_utf_32(missing_character_code)
            range_builder.append(missing_character_text, fallback_font_name)
            last_unprocessed_index = missing_character_index + len(missing_character_text)

        # Append the last range of characters that do not require fallback. This range lasts from the last missing
        # character to the end of text.
        if last_unprocessed_index < len(text):
            range_builder.append(text[last_unprocessed_index:], None)

        return range_builder.get_ranges()