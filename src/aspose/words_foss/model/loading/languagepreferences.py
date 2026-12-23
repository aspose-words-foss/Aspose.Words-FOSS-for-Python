from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.loading.editinglanguage import EditingLanguage
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    EditingLanguage = _lazy_import(globals(), 'EditingLanguage', 'aspose.words_foss.model.loading.editinglanguage', 'EditingLanguage')


class LanguagePreferences:
    __test_mode: bool = False

    def __init__(self) -> None:
        self.__editing_languages: HashSetGeneric[EditingLanguage] = HashSetGeneric()
        self.__default_editing_language: EditingLanguage = EditingLanguage.EnglishUS

    def add_editing_language(self, language: EditingLanguage) -> None:
        self.__editing_languages.add(language)

    def add_editing_languages(self, languages: list[EditingLanguage]) -> None:
        argumentutil.check_not_null(languages, "languages")
        for language in languages:
            self.add_editing_language(language)

    @property
    def contain_rtl_language(self) -> bool:
        return self.contains_hebrew or self.contains_arabic

    @property
    def contains_arabic(self) -> bool:
        for editing_language in self.__editing_languages:
            if localeclassifier.is_arabic(int(editing_language)):
                return True
        return False

    @property
    def contains_chinese_simplified(self) -> bool:
        return (self.__editing_languages.contains(EditingLanguage.ChinesePRC) or
                self.__editing_languages.contains(EditingLanguage.ChineseSingapore))

    @property
    def contains_chinese_traditional(self) -> bool:
        return (self.__editing_languages.contains(EditingLanguage.ChineseTaiwan) or
                self.__editing_languages.contains(EditingLanguage.ChineseHongKong) or
                self.__editing_languages.contains(EditingLanguage.ChineseMacao))

    @property
    def contains_hebrew(self) -> bool:
        return self.__editing_languages.contains(EditingLanguage.Hebrew)

    @property
    def contains_japanese(self) -> bool:
        return self.__editing_languages.contains(EditingLanguage.Japanese)

    @property
    def default_editing_language(self) -> EditingLanguage:
        return self.__default_editing_language

    @default_editing_language.setter
    def default_editing_language(self, value: EditingLanguage) -> None:
        self.__default_editing_language = value

    @property
    def locale_id(self) -> EditingLanguage:
        if (localeclassifier.is_latin(int(self.__default_editing_language)) or
                localeclassifier.is_cyrillic(int(self.__default_editing_language))):
            return self.__default_editing_language
        return EditingLanguage.EnglishUS

    @property
    def locale_id_bi(self) -> EditingLanguage:
        if localeclassifier.is_arabic(int(self.__default_editing_language)) or self.contains_arabic:
            return EditingLanguage.ArabicSaudiArabia
        elif localeclassifier.is_hebrew(int(self.__default_editing_language)) or self.contains_hebrew:
            return EditingLanguage.Hebrew
        else:
            return EditingLanguage.ArabicSaudiArabia

    @property
    def locale_id_far_east(self) -> EditingLanguage:
        if localeclassifier.is_chinese_or_japanese(int(self.__default_editing_language)):
            return self.locale_id_far_east_by_default_language

        editing_language = self.locale_id_far_east_by_editing_languages_collection
        if editing_language != EditingLanguage.EnglishUS:
            return editing_language

        # If there are no any Chinese or Japanese languages set as default or added into editing languages,
        # then LocaleIdFarEast is the same as LocaleId.
        return self.locale_id

    @property
    def locale_id_far_east_by_default_language(self) -> EditingLanguage:
        if localeclassifier.is_chinese_simplified(int(self.__default_editing_language)):
            return EditingLanguage.ChinesePRC

        if localeclassifier.is_chinese_traditional(int(self.__default_editing_language)):
            return EditingLanguage.ChineseTaiwan

        if self.__default_editing_language == EditingLanguage.Japanese:
            return EditingLanguage.Japanese

        if self.__default_editing_language == EditingLanguage.Korean:
            return EditingLanguage.Korean

        return EditingLanguage.EnglishUS

    @property
    def locale_id_far_east_by_editing_languages_collection(self) -> EditingLanguage:
        if self.contains_chinese_simplified:
            return EditingLanguage.ChinesePRC
        elif self.contains_chinese_traditional:
            return EditingLanguage.ChineseTaiwan
        elif self.contains_japanese:
            return EditingLanguage.Japanese

        return EditingLanguage.EnglishUS

    @staticmethod
    def test_mode() -> bool:
        return LanguagePreferences.__test_mode