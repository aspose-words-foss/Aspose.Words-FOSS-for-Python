from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')


class DmlHueOffset(DmlColorModifier):
    def __init__(self) -> None:
        super().__init__()
        self.__value: DmlAngle = DmlAngle()

    def clone(self) -> IDmlColorModifier:
        result = DmlHueOffset()
        result.value = self.value
        return result

    def equals(self, obj: object) -> bool:
        hue_offset = obj if isinstance(obj, DmlHueOffset) else None
        if hue_offset is None:
            return False
        if self.__value is None:
            same_value = hue_offset.value is None
        else:
            same_value = self.__value.equals(hue_offset.value)
        return same_value and super().equals(obj)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = int(self.modifier_type)
        if self.value is not None:
            hash_value ^= hash(self.value.value)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def modifier_type(self) -> DmlColorModifierType:
        return DmlColorModifierType.HueOffset

    def modify(self, color: DrColor) -> DrColor:
        hsl = HSLColor(color)
        hsl.hue += self.value.value_in_degrees / 360.0
        return DrColor(color.a, hsl.to_dr_color())

    @property
    def value(self) -> DmlAngle:
        return self.__value

    @value.setter
    def value(self, value: DmlAngle) -> None:
        self.__value = value

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        writer.builder.write_element_with_attributes(
            f"{prefix}:hueOff",
            dmlnamespaceutil.get_attr_name(prefix, "val"),
            self.value.value,
        )