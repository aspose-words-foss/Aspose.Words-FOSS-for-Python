from __future__ import annotations

import threading

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts import fontutil
    from aspose.foundation.fonts.truetype.ttfont import TTFont
else:
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')


class FontSettings:
    __default_instance: FontSettings

    def __init__(self) -> None:
        self.__sync_root = threading.RLock()
        self.__last_resort_font = None

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_instance = cls()

    @staticmethod
    def default_instance() -> FontSettings:
        return FontSettings.__default_instance

    def get_any_font(self) -> TTFont:
        with self.__sync_root:
            # WORDSNET-26980 Use font embedded into assembly resource as the last-resort font.
            if self.__last_resort_font is None:
                self.__last_resort_font = fontutil.load_last_resort_font_from_resources()
            return self.__last_resort_font

    def preload_fonts_in_background(self) -> None:
        pass

    default_instance = _api.static_property(default_instance)


FontSettings._static_init()
