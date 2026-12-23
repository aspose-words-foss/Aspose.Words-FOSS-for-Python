from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulatefixedeffect import DmlAlphaModulateFixedEffect
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblip import DmlBlip
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch import DmlBlipFillStretch
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.dml.fills.idmlblipfillmode import IDmlBlipFillMode
    from dotnet.drawing import RectangleF
else:
    DmlAlphaModulateFixedEffect = _lazy_import(globals(), 'DmlAlphaModulateFixedEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlalphamodulatefixedeffect', 'DmlAlphaModulateFixedEffect')
    DmlBlip = _lazy_import(globals(), 'DmlBlip', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblip', 'DmlBlip')
    DmlBlipFillStretch = _lazy_import(globals(), 'DmlBlipFillStretch', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch', 'DmlBlipFillStretch')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlPercentageOffsetRectangle = _lazy_import(globals(), 'DmlPercentageOffsetRectangle', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle', 'DmlPercentageOffsetRectangle')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')


class DmlBlipFill(DmlFill):
    def __init__(self) -> None:
        super().__init__()
        self.__blip: DmlBlip = None
        self.__blip_fill_mode: IDmlBlipFillMode = None
        self.__dots_per_inch: int = 0
        self.__image_size: ImageSizeCore = None
        self.__rotate_with_shape: bool = True
        self.__source_rectangle: DmlPercentageOffsetRectangle = DmlPercentageOffsetRectangle()

    @property
    def blip(self) -> DmlBlip:
        if self.__blip is None:
            self.__blip = DmlBlip()
        return self.__blip

    @blip.setter
    def blip(self, value: DmlBlip) -> None:
        self.__blip = value

    @property
    def blip_fill_mode(self) -> IDmlBlipFillMode:
        if self.__blip_fill_mode is None:
            # Use stretch mode by default.
            self.__blip_fill_mode = DmlBlipFillStretch()
        return self.__blip_fill_mode

    @blip_fill_mode.setter
    def blip_fill_mode(self, value: IDmlBlipFillMode) -> None:
        self.__blip_fill_mode = value

    def calculate_image_area(self) -> RectangleF:
        original_rect = RectangleF(0, 0, self.__image_size.width, self.__image_size.height)
        rect = self.source_rectangle.adjust(original_rect)
        return rect

    def clone(self) -> DmlFill:
        result = DmlBlipFill()
        result.dots_per_inch = self.dots_per_inch
        result.rotate_with_shape = self.rotate_with_shape
        if self.__source_rectangle is not None:
            result.__source_rectangle = self.__source_rectangle.clone()
        if self.__blip_fill_mode is not None:
            result.__blip_fill_mode = self.__blip_fill_mode.clone()
        if self.__blip is not None:
            result.__blip = self.__blip.clone()
        return result

    @property
    def dml_fill_type(self) -> DmlFillType:
        return DmlFillType.BlipFill

    @property
    def dots_per_inch(self) -> int:
        return self.__dots_per_inch

    @dots_per_inch.setter
    def dots_per_inch(self, value: int) -> None:
        self.__dots_per_inch = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj
        return (
            (value.dots_per_inch == self.dots_per_inch)
            and (value.rotate_with_shape == self.rotate_with_shape)
            and (value.source_rectangle == self.source_rectangle)
            and (value.blip_fill_mode == self.blip_fill_mode)
            and (value.blip == self.blip)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill_type(self) -> FillTypeCore:
        if (self.__blip_fill_mode is None) or (self.__blip_fill_mode.fill_type == FillTypeCore.Picture):
            return FillTypeCore.Picture
        return FillTypeCore.Texture

    def get_alpha_fixed_effect(self) -> DmlAlphaModulateFixedEffect:
        alpha_fixed: DmlAlphaModulateFixedEffect = None

        # AW removes existing effect to replace with new one to prepare arranged collection of DrawingML effects.
        # So, retrieve last alpha fixed effect, which contains actual value.
        effects = self.blip.effects
        for i in range(len(effects) - 1, -1, -1):
            if effects[i].type_ == DmlEffectType.AlphaModulateFixed:
                alpha_fixed = effects[i]
                break

        return alpha_fixed

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= hash(self.dots_per_inch)
        result ^= hash(self.rotate_with_shape)

        if self.source_rectangle is not None:
            result ^= self.source_rectangle.get_hash_code()
        if self.blip_fill_mode is not None:
            result ^= hash(self.blip_fill_mode)
        if self.blip is not None:
            result ^= self.blip.get_hash_code()

        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def image_bytes(self) -> list[int]:
        return self.blip.get_image_bytes()

    @property
    def image_size(self) -> ImageSizeCore:
        return self.__image_size

    @property
    def opacity(self) -> float:
        alpha_fixed_effect = self.get_alpha_fixed_effect()
        return 1.0 if alpha_fixed_effect is None else alpha_fixed_effect.amount

    @opacity.setter
    def opacity(self, value: float) -> None:
        # WORDSNET-16359 Set opacity for appropriate blip instead of fill color.
        alpha_fixed_effect = self.get_alpha_fixed_effect()

        if alpha_fixed_effect is None:
            alpha_fixed_effect = DmlAlphaModulateFixedEffect()
            self.blip.effects.append(alpha_fixed_effect)

        alpha_fixed_effect.amount = value

    @property
    def rotate_with_shape(self) -> bool:
        return self.__rotate_with_shape

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        self.__rotate_with_shape = value

    @property
    def source_rectangle(self) -> DmlPercentageOffsetRectangle:
        if self.__source_rectangle is None:
            self.__source_rectangle = DmlPercentageOffsetRectangle()
        return self.__source_rectangle

    @source_rectangle.setter
    def source_rectangle(self, value: DmlPercentageOffsetRectangle) -> None:
        self.__source_rectangle = value