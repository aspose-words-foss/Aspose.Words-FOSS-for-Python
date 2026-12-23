from __future__ import annotations

import threading

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.cmap import Cmap
    from dotnet.encoding import Encoding
else:
    Cmap = _lazy_import(globals(), 'Cmap', 'aspose.foundation.fonts.truetype.cmap', 'Cmap')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class TTEncoding:
    __big_endian_unicode: TTEncoding = None
    __cp_1252: TTEncoding = None
    __prc: TTEncoding = None
    __big_5: TTEncoding = None
    __mac_trad_chinese: TTEncoding = None
    __sync_root: threading.RLock = threading.RLock()

    @staticmethod
    def get_big_5() -> TTEncoding:
        if TTEncoding.__big_5 is None:
            with TTEncoding.__sync_root:
                if TTEncoding.__big_5 is None:
                    from aspose.foundation.fonts.truetype.ttencodinglegacychinese import TTEncodingLegacyChinese

                    TTEncoding.__big_5 = TTEncodingLegacyChinese(
                        Encoding.get_encoding(950)
                    )
        return TTEncoding.__big_5

    @staticmethod
    def get_big_endian_unicode() -> TTEncoding:
        if TTEncoding.__big_endian_unicode is None:
            with TTEncoding.__sync_root:
                if TTEncoding.__big_endian_unicode is None:
                    from aspose.foundation.fonts.truetype.ttencodingregular import TTEncodingRegular

                    TTEncoding.__big_endian_unicode = TTEncodingRegular(
                        Encoding.big_endian_unicode
                    )
        return TTEncoding.__big_endian_unicode

    @staticmethod
    def get_cp_1252() -> TTEncoding:
        if TTEncoding.__cp_1252 is None:
            with TTEncoding.__sync_root:
                if TTEncoding.__cp_1252 is None:
                    from aspose.foundation.fonts.truetype.ttencodingregular import TTEncodingRegular

                    TTEncoding.__cp_1252 = TTEncodingRegular(
                        Encoding.get_encoding(1252)
                    )
        return TTEncoding.__cp_1252

    @staticmethod
    def get_encoding(platformId: int, encodingId: int) -> TTEncoding:
        # The task here is to use a proper encoding to read the string.
        # At the moment we support only a few most common encoding.
        if platformId == Cmap.PlatformIdUnicode:
            return TTEncoding.get_big_endian_unicode()

        if platformId == Cmap.PlatformIdMacintosh and (
            encodingId == Cmap.MacintoshEncodingIdRoman
            or encodingId == Cmap.MacintoshEncodingIdJapanese
            or encodingId == Cmap.MacintoshEncodingIdKorean
            or encodingId == Cmap.MacintoshEncodingIdSimplifiedChinese
        ):
            return TTEncoding.get_cp_1252()

        if (
            platformId == Cmap.PlatformIdMacintosh
            and encodingId == Cmap.MacintoshEncodingIdTraditionalChinese
        ):
            return TTEncoding.get_mac_trad_chinese()

        if platformId == Cmap.PlatformIdMicrosoft and (
            encodingId == Cmap.MicrosoftEncodingIdUnicodeUcs2
            or encodingId == Cmap.MicrosoftEncodingIdUnicodeUcs4
            or encodingId == Cmap.MicrosoftEncodingIdSymbol
        ):
            return TTEncoding.get_big_endian_unicode()

        if (
            platformId == Cmap.PlatformIdMicrosoft
            and encodingId == Cmap.MicrosoftEncodingIdPrc
        ):
            return TTEncoding.get_prc()

        if (
            platformId == Cmap.PlatformIdMicrosoft
            and encodingId == Cmap.MicrosoftEncodingIdBig5
        ):
            return TTEncoding.get_big_5()

        return None

    @staticmethod
    def get_mac_trad_chinese() -> TTEncoding:
        if TTEncoding.__mac_trad_chinese is None:
            with TTEncoding.__sync_root:
                if TTEncoding.__mac_trad_chinese is None:
                    from aspose.foundation.fonts.truetype.ttencodinglegacychinese import TTEncodingLegacyChinese

                    TTEncoding.__mac_trad_chinese = TTEncodingLegacyChinese(
                        Encoding.get_encoding(10002)
                    )
        return TTEncoding.__mac_trad_chinese

    @staticmethod
    def get_prc() -> TTEncoding:
        if TTEncoding.__prc is None:
            with TTEncoding.__sync_root:
                if TTEncoding.__prc is None:
                    from aspose.foundation.fonts.truetype.ttencodinglegacychinese import TTEncodingLegacyChinese

                    TTEncoding.__prc = TTEncodingLegacyChinese(
                        Encoding.get_encoding("gb2312")
                    )
        return TTEncoding.__prc

    def get_string(self, bytes: list[int]) -> str:
        raise NotImplementedError