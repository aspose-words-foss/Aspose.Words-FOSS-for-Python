from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.fills.idmlblipfillmode import IDmlBlipFillMode
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode import DmlTileFlipMode
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlTileFlipMode = _lazy_import(globals(), 'DmlTileFlipMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode', 'DmlTileFlipMode')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')


class DmlBlipFillTile(IDmlBlipFillMode):
    def __init__(self) -> None:
        self.__alignment: DmlRectangleAlignment = DmlRectangleAlignment(0)
        self.__horizontal_offset: float = 0.0
        self.__horizontal_ratio: float = 1.0
        self.__tile_flip_mode: DmlTileFlipMode = DmlTileFlipMode(0)
        self.__vertical_offset: float = 0.0
        self.__vertical_ratio: float = 1.0

    @property
    def alignment(self) -> DmlRectangleAlignment:
        return self.__alignment

    @alignment.setter
    def alignment(self, value: DmlRectangleAlignment) -> None:
        self.__alignment = value

    def clone(self) -> IDmlBlipFillMode:
        tile = DmlBlipFillTile()
        tile.alignment = self.alignment
        tile.horizontal_offset = self.horizontal_offset
        tile.horizontal_ratio = self.horizontal_ratio
        tile.vertical_offset = self.vertical_offset
        tile.vertical_ratio = self.vertical_ratio
        tile.tile_flip_mode = self.tile_flip_mode
        return tile

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (
            (value.alignment == self.alignment)
            and (value.tile_flip_mode == self.tile_flip_mode)
            and mathutil.are_equal(value.horizontal_offset, self.horizontal_offset)
            and mathutil.are_equal(value.horizontal_ratio, self.horizontal_ratio)
            and mathutil.are_equal(value.vertical_offset, self.vertical_offset)
            and mathutil.are_equal(value.vertical_ratio, self.vertical_ratio)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill_type(self) -> FillTypeCore:
        return FillTypeCore.Texture

    def get_hash_code(self) -> int:
        hash_value = 0
        hash_value ^= hash(self.alignment)
        hash_value ^= hash(self.horizontal_offset)
        hash_value ^= hash(self.horizontal_ratio)
        hash_value ^= hash(self.vertical_offset)
        hash_value ^= hash(self.vertical_ratio)
        hash_value ^= hash(self.tile_flip_mode)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def has_offsets(self) -> bool:
        return False

    @property
    def horizontal_offset(self) -> float:
        return self.__horizontal_offset

    @horizontal_offset.setter
    def horizontal_offset(self, value: float) -> None:
        self.__horizontal_offset = value

    @property
    def horizontal_ratio(self) -> float:
        return self.__horizontal_ratio

    @horizontal_ratio.setter
    def horizontal_ratio(self, value: float) -> None:
        self.__horizontal_ratio = value

    @property
    def tile_flip_mode(self) -> DmlTileFlipMode:
        return self.__tile_flip_mode

    @tile_flip_mode.setter
    def tile_flip_mode(self, value: DmlTileFlipMode) -> None:
        self.__tile_flip_mode = value

    @property
    def vertical_offset(self) -> float:
        return self.__vertical_offset

    @vertical_offset.setter
    def vertical_offset(self, value: float) -> None:
        self.__vertical_offset = value

    @property
    def vertical_ratio(self) -> float:
        return self.__vertical_ratio

    @vertical_ratio.setter
    def vertical_ratio(self, value: float) -> None:
        self.__vertical_ratio = value

    def write(self, writer: IDmlShapeWriterContext) -> None:
        from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil

        builder = writer.builder
        is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

        builder.start_element("a:tile")
        builder.write_attribute("tx", self.horizontal_offset)
        builder.write_attribute("ty", self.vertical_offset)
        builder.write_attribute(
            "sx",
            dmlpercentageutil.to_percent_or_dml_percent(self.horizontal_ratio, is_iso_strict),
        )
        builder.write_attribute(
            "sy",
            dmlpercentageutil.to_percent_or_dml_percent(self.vertical_ratio, is_iso_strict),
        )
        builder.write_attribute("flip", dmlenum.tile_flip_mode_to_dml(self.tile_flip_mode))
        builder.write_attribute("algn", dmlenum.rectangle_alignment_to_dml(self.alignment))
        builder.end_element("a:tile")