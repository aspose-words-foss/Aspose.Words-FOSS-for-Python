from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.rw.dml.writer.dmlnamespaceutil import get_attr_name
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')
    get_attr_name = _lazy_import(globals(), 'get_attr_name', 'aspose.words_foss.rw.dml.writer.dmlnamespaceutil', 'get_attr_name')


class DmlHue(DmlColorModifier):
    def __init__(self) -> None:
        super().__init__()
        self.__value: DmlAngle = None  # type: ignore[assignment]

    def clone(self) -> IDmlColorModifier:
        result = DmlHue()
        result.value = self.value
        return result

    def equals(self, obj: object) -> bool:
        if not isinstance(obj, DmlHue):
            return False
        if self.__value is None:
            same_value = obj.value is None
        else:
            same_value = obj.value is not None and self.__value.equals(obj.value)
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
        return DmlColorModifierType.Hue

    def modify(self, color: DrColor) -> DrColor:
        hsl = HSLColor(color)
        hsl.hue = self.value.value_in_degrees / 360.0
        return DrColor(color.a, hsl.to_dr_color())

    @property
    def value(self) -> DmlAngle:
        return self.__value

    @value.setter
    def value(self, value: DmlAngle) -> None:
        self.__value = value

    def write(self, prefix: str, writer: IDmlShapeWriterContext) -> None:
        prefix_text = '' if prefix is None else prefix
        writer.builder.write_element_with_attributes(
            f'{prefix_text}:hue',
            get_attr_name(prefix, 'val'),
            self.value.value)