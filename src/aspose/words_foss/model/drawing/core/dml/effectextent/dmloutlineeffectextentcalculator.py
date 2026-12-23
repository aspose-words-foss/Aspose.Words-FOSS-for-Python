from __future__ import annotations
import math

from aspose.foundation.base import debug
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapemarkuplanguage
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


class DmlOutlineEffectExtentCalculator:

    @staticmethod
    def update_weight_related_effect_extent_part(shape: ShapeBase, curWeight: float, newWeight: float) -> None:
        if shape is None or mathutil.are_equal(curWeight, newWeight):
            return

        # Currently implemented only calculation of effect extent for shapes with "image" shape type.
        if shape.is_image:
            DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.update_weight_related_effect_extent_part_image(shape, curWeight, newWeight)

    class DmlPictureOutlineEffectExtentCalculator:
        __base_weight_effect_extents: list[int] = [19050, 19050, 28575, 19050]
        __zero_weight_effect_extents: list[int] = [0, 0, 0, 0]

        @staticmethod
        def calculate_effect_extents_related_to_weight_part(weight: float) -> list[int]:
            def int32(value: int) -> int:
                return ((value + 2**31) & 0xFFFFFFFF) - 2**31

            if mathutil.is_zero(weight):
                return DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.__zero_weight_effect_extents

            max_weight_with_base_extent = 2.0

            if weight < max_weight_with_base_extent or mathutil.are_equal(weight, max_weight_with_base_extent):
                return DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.__base_weight_effect_extents

            weight_increment_delta = 1.5
            weight_with_additional_extent = weight - max_weight_with_base_extent

            # (int)Math.Truncate(x): truncates toward zero, saturates to the int range, NaN gives 0.
            quotient = weight_with_additional_extent / weight_increment_delta
            extent_increment_count = 0 if math.isnan(quotient) else math.trunc(min(max(quotient, -2147483648.0), 2147483647.0))

            remainder = weight_with_additional_extent % weight_increment_delta
            extent_increment_count = int32(extent_increment_count + (0 if mathutil.is_zero(remainder) else 1))

            extent_increment_delta = 19050
            additional_extent_value = int32(extent_increment_count * extent_increment_delta)

            base = DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.__base_weight_effect_extents
            return [
                int32(base[0] + additional_extent_value),
                int32(base[1] + additional_extent_value),
                int32(base[2] + additional_extent_value),
                int32(base[3] + additional_extent_value),
            ]

        @staticmethod
        def update_weight_related_effect_extent_part_image(shape: ShapeBase, curWeight: float, newWeight: float) -> None:
            def int32(value: int) -> int:
                return ((value + 2**31) & 0xFFFFFFFF) - 2**31


            # This algorithm only for images.
            # Calculate effect extent values for current and new outline weight.
            new_weight_extent_values = DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.calculate_effect_extents_related_to_weight_part(newWeight)
            cur_weight_extent_values = DmlOutlineEffectExtentCalculator.DmlPictureOutlineEffectExtentCalculator.calculate_effect_extents_related_to_weight_part(curWeight)

            for key in range(shapeattr.DmlEffectExtentLeft, shapeattr.DmlEffectExtentBottom + 1):
                extent = int(shape.fetch_shape_attr_internal(key))
                extent_index = key - shapeattr.DmlEffectExtentLeft
                weight_extent_delta = int32(new_weight_extent_values[extent_index] - cur_weight_extent_values[extent_index])

                new_extent_val = int32(extent + weight_extent_delta)
                if new_extent_val < 0 and new_weight_extent_values[extent_index] > 0:
                    new_extent_val = new_weight_extent_values[extent_index]

                # Avoid negative extent values at any case.
                shape.set_shape_attr_internal(key, 0 if new_extent_val < 0 else new_extent_val)