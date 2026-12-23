from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifier import DmlColorModifier
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')


class DmlPercentageBasedColorModifier(DmlColorModifier):
    def __init__(self) -> None:
        super().__init__()
        self.__value: float = 0.0

    def clone(self) -> IDmlColorModifier:
        new_color_modifier = self.create_empty_object()
        new_color_modifier.value = self.value
        return new_color_modifier

    def create_empty_object(self) -> DmlPercentageBasedColorModifier:
        raise NotImplementedError

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj
        return mathutil.are_equal(value.value, self.value)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = hash(self.modifier_type)
        hash_value ^= hash(self.value)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value

    @staticmethod
    def write_core(tagName: str, prefix: str, value: float, writer: IDmlShapeWriterContext) -> None:
        from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil

        builder = writer.builder
        is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)
        tag_name_with_prefix = f"{prefix}:{tagName}"
        builder.start_element(tag_name_with_prefix)
        builder.write_attribute(
            dmlnamespaceutil.get_attr_name(prefix, "val"),
            dmlpercentageutil.to_percent_or_dml_percent(value, is_iso_strict))
        builder.end_element(tag_name_with_prefix)