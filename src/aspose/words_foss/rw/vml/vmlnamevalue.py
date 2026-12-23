from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class VmlNameValue:
    def __init__(self, name: str, value: str) -> None:
        self.__name = name
        self.__value = value

    @staticmethod
    def from_string(s: str) -> VmlNameValue:
        name_value = s.split(":")

        if len(name_value) < 2:
            return None

        # WORDSNET-25533 Property names are case-insensitive and we convert them all to lower case for convenience.
        # Property values are case-insensitive too, except for ID values (used by "mso-next-textbox") and the "font-family"
        # property value (font family name).
        # Another property with a case sensitive value is "font" but MS Word doesn't load font family from that property
        # and our code doesn't support it either. As a result, it doesn't matter if we convert that property's value
        # to lower case.
        name = name_value[0].strip().lower()
        value = name_value[1].strip()
        if name != "font-family" and not value.startswith("#"):
            value = value.lower()

        if stringutil.has_chars(name) and stringutil.has_chars(value):
            return VmlNameValue(name, value)
        return None

    @property
    def name(self) -> str:
        return self.__name

    @property
    def value(self) -> str:
        return self.__value