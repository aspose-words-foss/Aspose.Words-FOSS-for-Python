from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
from aspose.words_foss.model.drawing.core.dml.idmlfillprovider import IDmlFillProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgroupfill import DmlGroupFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill import DmlStyleFill
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
else:
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlGroupFill = _lazy_import(globals(), 'DmlGroupFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgroupfill', 'DmlGroupFill')
    DmlStyleFill = _lazy_import(globals(), 'DmlStyleFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill', 'DmlStyleFill')


class DmlFillableNode(DmlNode, IDmlFillProvider):

    def __init__(self) -> None:
        super().__init__()
        self.__fill = None
        self._effects = None

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)

        if self.__fill is not None:
            lhs.__fill = self.__fill.clone()

        if self._effects is not None:
            lhs._effects = self._effects.clone()

        return lhs

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self._effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self._effects = value

    @property
    def fill(self) -> DmlFill:
        # If fill isn't specified then use the fill provided by the shape's style.
        if self.__fill is None:
            self.__fill = DmlStyleFill()
        return self.__fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill = value

    def find_drawable_fill_in_parents(self) -> DmlFill:
        if not isinstance(self.fill, DmlGroupFill):
            return self.fill

        from aspose.words_foss.model.drawing.shapebase import ShapeBase

        parent = self.parent
        dml = parent if isinstance(parent, ShapeBase) else None
        if dml is not None and isinstance(dml.dml_node, IDmlFillProvider):
            return dml.dml_node.find_drawable_fill_in_parents()
        return None

    @property
    def has_transparency(self) -> bool:
        # If fill has transparency we also should build shadow in a special way.
        fill = self.fill
        if fill is None or fill.dml_fill_type == DmlFillType.NoFill:
            return False

        return fill.opacity < 1 or fill.opacity_2 < 1