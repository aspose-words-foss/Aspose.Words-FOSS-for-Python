from __future__ import annotations

from enum import IntEnum

from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeclassifier
else:
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')


class EastAsianWidthResolver:

    class EastAsianWidth(IntEnum):
        Wide = 0
        Narrow = 1

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    @staticmethod
    def get_east_asian_width(c: int, localeIdFarEast: int) -> EastAsianWidthResolver.EastAsianWidth:
        width = EastAsianWidthResolver.EastAsianWidth.Wide

        # Latin-1 Supplement Unicode block U+00A0 - U+00FF.
        if 0x00A0 <= c <= 0x00FF:
            # Most of the characters in this block have narrow width.
            width = EastAsianWidthResolver.EastAsianWidth.Narrow

            # Resolve width to wide for characters with ambiguous width.
            if EastAsianWidthResolver.is_wide_east_asian_width(c):
                width = EastAsianWidthResolver.EastAsianWidth.Wide
            # However, some characters have narrow width when locale is not Chinese or Japanese.
            if (not localeclassifier.is_chinese_or_japanese(localeIdFarEast)
                    and localeIdFarEast != int(Language.NoProof)
                    and EastAsianWidthResolver.is_narrow_east_asian_width_non_asian_locale(c)):
                width = EastAsianWidthResolver.EastAsianWidth.Narrow

        return width

    @staticmethod
    def is_narrow_east_asian_width_non_asian_locale(c: int) -> bool:
        # Latin-1 Supplement Unicode block
        return c in (
            0x00E0,
            0x00E1,
            0x00E8,
            0x00E9,
            0x00EA,
            0x00EC,
            0x00ED,
            0x00F2,
            0x00F3,
            0x00F9,
            0x00FA,
            0x00FC,
        )

    @staticmethod
    def is_wide_character(c: int, localeIdFarEast: int) -> bool:
        return (EastAsianWidthResolver.get_east_asian_width(c, localeIdFarEast)
                == EastAsianWidthResolver.EastAsianWidth.Wide)

    @staticmethod
    def is_wide_east_asian_width(c: int) -> bool:
        # Latin-1 Supplement Unicode block
        return c in (
            0x00A1,
            0x00A4,
            0x00A7,
            0x00A8,
            0x00AA,
            0x00AD,
            0x00AF,
            0x00B0,
            0x00B1,
            0x00B2,
            0x00B3,
            0x00B4,
            0x00B6,
            0x00B7,
            0x00B8,
            0x00B9,
            0x00BA,
            0x00BC,
            0x00BD,
            0x00BE,
            0x00BF,
            0x00D7,
            0x00E0,
            0x00E1,
            0x00E8,
            0x00E9,
            0x00EA,
            0x00EC,
            0x00ED,
            0x00F2,
            0x00F3,
            0x00F7,
            0x00F9,
            0x00FA,
            0x00FC,
        )
