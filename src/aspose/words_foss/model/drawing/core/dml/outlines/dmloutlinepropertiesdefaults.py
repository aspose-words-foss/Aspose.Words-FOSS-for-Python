from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.outlines.dmlheadlineendstyle import DmlHeadLineEndStyle
from aspose.words_foss.model.drawing.core.dml.outlines.dmltaillineendstyle import DmlTailLineEndStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids import DmlOutlinePropertiesIds
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash import DmlPresetDash
else:
    DmlOutlinePropertiesIds = _lazy_import(globals(), 'DmlOutlinePropertiesIds', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids', 'DmlOutlinePropertiesIds')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    DmlPresetDash = _lazy_import(globals(), 'DmlPresetDash', 'aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash', 'DmlPresetDash')


class DmlOutlinePropertiesDefaults(DmlHierarchicalPropertyBag):
    __instance: DmlOutlinePropertiesDefaults

    def __init__(self) -> None:
        super().__init__()
        self.set_property(int(DmlOutlinePropertiesIds.LineEndingCapType), EndCap.Flat)
        self.set_property(int(DmlOutlinePropertiesIds.LineJoinStyle), JoinStyle.Round)
        self.set_property(int(DmlOutlinePropertiesIds.WidthInEmus), 0.0)
        self.set_property(int(DmlOutlinePropertiesIds.CompoundLineType), ShapeLineStyle.Single)
        self.set_property(int(DmlOutlinePropertiesIds.StrokeAlignment), False)
        self.set_property(int(DmlOutlinePropertiesIds.Dash), DmlPresetDash())
        self.set_property(int(DmlOutlinePropertiesIds.LineMiterLimit), 0.0)
        self.set_property(int(DmlOutlinePropertiesIds.Fill), DmlNoFill())
        self.set_property(int(DmlOutlinePropertiesIds.HeadLineEndStyle), DmlHeadLineEndStyle())
        self.set_property(int(DmlOutlinePropertiesIds.TailLineEndStyle), DmlTailLineEndStyle())

    @classmethod
    def _static_init(cls) -> None:
        cls.__instance = cls()

    @staticmethod
    def instance() -> DmlOutlinePropertiesDefaults:
        return DmlOutlinePropertiesDefaults.__instance


DmlOutlinePropertiesDefaults._static_init()