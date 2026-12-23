from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill import DmlStyleFill
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    DmlStyleFill = _lazy_import(globals(), 'DmlStyleFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill', 'DmlStyleFill')


class DmlChartSpPr(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__fill = None
        self.__outline = None
        self.__scene_3_d_prop = None
        self.__shape_3_d_prop = None
        self.__effects = None

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def clear(self) -> None:
        self.__fill = None
        self.__outline = None
        self.__effects = None

    def clone(self) -> DmlChartSpPr:
        lhs = copy.copy(self)

        if self.__fill is not None:
            lhs.__fill = self.__fill.clone()

        if self.__outline is not None:
            lhs.__outline = self.__outline.clone()

        if self.__effects is not None:
            lhs.__effects = self.__effects.clone()

        if self.__scene_3_d_prop is not None:
            lhs.scene_3_d_prop = self.__scene_3_d_prop.clone()

        if self.__shape_3_d_prop is not None:
            lhs.shape_3_d_prop = self.__shape_3_d_prop.clone()

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def direct_fill(self) -> DmlFill:
        return self.__fill

    @property
    def direct_outline(self) -> DmlOutline:
        return self.__outline

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlChartSpPr = obj

        return (
            self.fill.equals(value.fill)
            and self.outline.equals(value.outline)
            and (
                argumentutil.both_are_null(self.__scene_3_d_prop, value.scene_3_d_prop)
                or (
                    self.__scene_3_d_prop is not None
                    and self.__scene_3_d_prop.equals(value.scene_3_d_prop)
                )
            )
            and (
                argumentutil.both_are_null(self.__shape_3_d_prop, value.shape_3_d_prop)
                or (
                    self.__shape_3_d_prop is not None
                    and self.__shape_3_d_prop.equals(value.shape_3_d_prop)
                )
            )
            and (
                argumentutil.both_are_null(self.__effects, value.effects)
                or (
                    self.__effects is not None
                    and self.__effects is value.effects
                )
            )
        )

    @property
    def fill(self) -> DmlFill:
        if self.__fill is not None:
            return self.__fill

        self.__fill = DmlStyleFill()
        return self.__fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill = value

    def get_hash_code(self) -> int:
        hash_code = 0
        hash_code ^= self.fill.get_hash_code()
        hash_code ^= self.outline.get_hash_code()
        if self.__scene_3_d_prop is not None:
            hash_code ^= self.__scene_3_d_prop.get_hash_code()
        if self.__shape_3_d_prop is not None:
            hash_code ^= self.__shape_3_d_prop.get_hash_code()
        if self.__effects is not None:
            hash_code ^= hash(self.__effects)

        return hash_code

    @property
    def is_empty(self) -> bool:
        # WORDSNET-12517 FillType.StyleFill means direct fill is not specified, so SpPr is empty.
        return (
            (self.__fill is None or self.__fill.dml_fill_type == DmlFillType.StyleFill)
            and (self.__outline is None or self.__outline.direct_properties_count == 0)
            and (self.__effects is None or self.__effects.count == 0)
        )

    @property
    def is_outline_empty(self) -> bool:
        from aspose.words_foss.model.drawing.charts.core import dmlchartrenderingutil

        return dmlchartrenderingutil.is_outline_empty(self.__outline)

    @property
    def outline(self) -> DmlOutline:
        if self.__outline is not None:
            return self.__outline

        self.__outline = DmlOutline()
        return self.__outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.__outline = value

    @property
    def scene_3_d_prop(self) -> DmlScene3DProperties:
        return self.__scene_3_d_prop

    @scene_3_d_prop.setter
    def scene_3_d_prop(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d_prop = value

    @property
    def shape_3_d_prop(self) -> DmlShape3DProperties:
        return self.__shape_3_d_prop

    @shape_3_d_prop.setter
    def shape_3_d_prop(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d_prop = value