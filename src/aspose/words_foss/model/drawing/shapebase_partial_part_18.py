from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import fillutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.presettexture import PresetTexture
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    fillutil = _lazy_import(globals(), 'fillutil', 'aspose.words_foss.model.drawing.core', 'fillutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class ShapeBase_partial_part_18:
    @property
    def fillable_image_bytes(self) -> list[int]:
        return self.fill_core.image_bytes

    def get_pattern_type(self) -> PatternType:
        if self.fill_core.fill_type != FillTypeCore.Pattern:
            return PatternType.None_

        if self.markup_language == ShapeMarkupLanguage.Vml:
            pattern = fillutil.get_pattern_type(self.fill_core.image_bytes)
            # MS Word returns PatternType.LargeGrid for PatternType.Cross.
            if pattern == PatternType.Cross:
                return PatternType.LargeGrid
            return pattern
        else:
            if isinstance(self.fill_core, DmlPatternFill):
                return self.fill_core.fill_preset_pattern
            return PatternType.None_

    def get_preset_texture(self) -> PresetTexture:
        texture_hash = hashutil.get_sha_512_hash(self.fill_core.image_bytes).get_hash_code()
        return fillutil.get_texture_by_hash(texture_hash)

    def patterned(self, patternType: PatternType) -> None:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            self.fill_core.fill_type = FillTypeCore.Pattern
            self.shape_pr[shapeattr.Filled] = True
            if self.shape_pr[shapeattr.FillColor] is None:
                self.fill_core.color_internal = DrColor.Black
            if self.shape_pr[shapeattr.FillBackColor] is None:
                self.fill_core.color_2_internal = DrColor.White
            pattern_name = fillutil.get_pattern_name(patternType)
            self.shape_pr[shapeattr.FillImageBytes] = fillutil.get_pattern_bytes(pattern_name)
        else:
            pattern_fill = DmlPatternFill()
            pattern_fill.fill_preset_pattern = patternType

            cur_fill = self.fill_core

            if cur_fill.dml_color_internal is not None:
                dml_color = cur_fill.dml_color_internal.clone().update_alpha(1.0)
            else:
                dml_color = DmlColor.create_from_dr_color(
                    DrColor.from_native_color(self.document_theme.colors.accent_1)
                )
            pattern_fill.foreground_color = dml_color

            if cur_fill.dml_color_2_internal is not None:
                dml_color = cur_fill.dml_color_2_internal.clone().update_alpha(1.0)
            else:
                dml_color = DmlColor.create_from_dr_color(DrColor.White)
            pattern_fill.background_color = dml_color

            self.set_fill(pattern_fill)