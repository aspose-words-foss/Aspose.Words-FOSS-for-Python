from __future__ import annotations
from aspose.words_foss.rw.html.parser.htmlcharacterreferencenameprefix import HtmlCharacterReferenceNamePrefix
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')


def _utf16_units(text: str) -> list[str]:
    """The UTF-16 code units of text, each as a one-character str, as C# indexes a string."""
    units: list[str] = []
    for ch in text:
        code = ord(ch)
        if code >= 0x10000:
            code -= 0x10000
            units.append(chr(0xD800 + (code >> 10)))
            units.append(chr(0xDC00 + (code & 0x3FF)))
        else:
            units.append(ch)
    return units


class HtmlCharacterReferenceNames:
    __unknown_prefix: HtmlCharacterReferenceNamePrefix = HtmlCharacterReferenceNamePrefix()

    def __init__(self) -> None:
        self.__characters: dict[str, dict[HtmlCharacterReferenceNamePrefix, HtmlCharacterReferenceNamePrefix]] = {}
        self.__initial_prefix: HtmlCharacterReferenceNamePrefix = HtmlCharacterReferenceNamePrefix()

    def add(self, name: str, characters: str) -> None:

        prefix = self.__initial_prefix

        for c in _utf16_units(name):
            # Find or create a prefix that starts with the current prefix and is one character longer.
            prefixes = dictionaryextension.get_value_or_null(self.__characters, c)
            if prefixes is None:
                prefixes = {}
                self.__characters[c] = prefixes
            longer_prefix = dictionaryextension.get_value_or_null(prefixes, prefix)
            if longer_prefix is None:
                # There is no known longer prefix, let's create one.
                # The newly created longer prefix is considered final until an even longer prefix is found.
                longer_prefix = HtmlCharacterReferenceNamePrefix()
                prefixes[prefix] = longer_prefix

            # The current prefix is no longer final, because there is a longer prefix.
            prefix.is_final = False

            prefix = longer_prefix


        prefix.characters = characters

    def get_characters(self, name: str) -> str:
        return self.get_prefix(name).characters

    def get_prefix(self, name: str) -> HtmlCharacterReferenceNamePrefix:
        prefix = self.__initial_prefix

        if name is not None:
            for c in _utf16_units(name):
                prefixes = dictionaryextension.get_value_or_null(self.__characters, c)
                if prefixes is None:
                    return HtmlCharacterReferenceNames.__unknown_prefix

                longer_prefix = dictionaryextension.get_value_or_null(prefixes, prefix)
                if longer_prefix is None:
                    return HtmlCharacterReferenceNames.__unknown_prefix

                prefix = longer_prefix

        return prefix

    def longer_name_exists(self, name: str) -> bool:
        return not self.get_prefix(name).is_final