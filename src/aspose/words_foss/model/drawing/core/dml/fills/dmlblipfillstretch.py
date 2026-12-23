from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.idmlblipfillmode import IDmlBlipFillMode
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlwriterutil
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    dmlwriterutil = _lazy_import(globals(), 'dmlwriterutil', 'aspose.words_foss.rw.dml.writer', 'dmlwriterutil')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlPercentageOffsetRectangle = _lazy_import(globals(), 'DmlPercentageOffsetRectangle', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle', 'DmlPercentageOffsetRectangle')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')


class DmlBlipFillStretch(IDmlBlipFillMode):
    def __init__(self) -> None:
        self.__fill_rectangle: DmlPercentageOffsetRectangle = None

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def clone(self) -> IDmlBlipFillMode:
        blip_fill_stretch = DmlBlipFillStretch()
        if self.__fill_rectangle is not None:
            blip_fill_stretch.__fill_rectangle = self.__fill_rectangle.clone()
        return blip_fill_stretch

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        # object.Equals(value.FillRectangle, FillRectangle)
        other_rectangle = value.fill_rectangle
        rectangle = self.fill_rectangle
        if other_rectangle is rectangle:
            return True
        if other_rectangle is None or rectangle is None:
            return False
        return bool(other_rectangle == rectangle)

    @property
    def fill_rectangle(self) -> DmlPercentageOffsetRectangle:
        if self.__fill_rectangle is None:
            self.__fill_rectangle = DmlPercentageOffsetRectangle()
        return self.__fill_rectangle

    @fill_rectangle.setter
    def fill_rectangle(self, value: DmlPercentageOffsetRectangle) -> None:
        self.__fill_rectangle = value

    @property
    def fill_type(self) -> FillTypeCore:
        return FillTypeCore.Picture

    def get_hash_code(self) -> int:
        return self.fill_rectangle.get_hash_code()

    @property
    def has_offsets(self) -> bool:
        return not self.__fill_rectangle.is_empty

    def write(self, writer: IDmlShapeWriterContext) -> None:
        builder = writer.builder
        is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)
        builder.start_element("a:stretch")
        dmlwriterutil.write_percentage_offset_rectangle(
            self.fill_rectangle,
            "a",
            "fillRect",
            True,
            builder,
            is_iso_strict,
        )
        builder.end_element("a:stretch")