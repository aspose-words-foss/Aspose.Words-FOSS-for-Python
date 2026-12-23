# generated from process group svgtextoutputmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SvgTextOutputMode(IntEnum):

    USE_SVG_FONTS = 0
    UseSvgFonts = USE_SVG_FONTS
    USE_TARGET_MACHINE_FONTS = 1
    UseTargetMachineFonts = USE_TARGET_MACHINE_FONTS
    USE_PLACED_GLYPHS = 2
    UsePlacedGlyphs = USE_PLACED_GLYPHS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SvgTextOutputMode.name = _api.names({'USE_PLACED_GLYPHS': 'UsePlacedGlyphs', 'USE_SVG_FONTS': 'UseSvgFonts', 'USE_TARGET_MACHINE_FONTS': 'UseTargetMachineFonts'})
