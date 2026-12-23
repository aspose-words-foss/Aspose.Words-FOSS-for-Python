from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlfillablenode import DmlFillableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
else:
    DmlGroupTransform = _lazy_import(globals(), 'DmlGroupTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform', 'DmlGroupTransform')


class DmlCompositeNode(DmlFillableNode):
    def __init__(self) -> None:
        super().__init__()
        self.__scene_3_d_properties: DmlScene3DProperties = None

    @property
    def has_transparency(self) -> bool:
        if super().has_transparency:
            return True

        for child_node in self.dml.get_child_nodes(NodeType.Any, False):
            fillable = child_node.dml_node
            if isinstance(fillable, DmlFillableNode) and fillable.has_transparency:
                return True

        return False

    def initialize_transform(self) -> None:
        self._transform = DmlGroupTransform()

    @property
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        return self.__scene_3_d_properties

    @scene_3_d_properties.setter
    def scene_3_d_properties(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d_properties = value

    @property
    def transform_internal(self) -> DmlTransform:
        return self._transform