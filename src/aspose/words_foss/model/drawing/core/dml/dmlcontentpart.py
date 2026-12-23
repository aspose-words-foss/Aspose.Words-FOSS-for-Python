from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill import DmlStyleFill
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
else:
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    DmlStyleFill = _lazy_import(globals(), 'DmlStyleFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill', 'DmlStyleFill')


class DmlContentPart(DmlNode, IDmlCommonShapePrSource):
    def __init__(self) -> None:
        super().__init__()
        self.__bw_mode: BWMode = BWMode(0)
        self.__content_part: OpcPackagePart = None
        self.__related_parts: dict[str, OpcPackagePart] = {}

    @property
    def bw_mode(self) -> BWMode:
        return self.__bw_mode

    @bw_mode.setter
    def bw_mode(self, value: BWMode) -> None:
        self.__bw_mode = value

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)
        lhs.content_part = self.content_part.clone()
        return lhs

    @property
    def content_part(self) -> OpcPackagePart:
        return self.__content_part

    @content_part.setter
    def content_part(self, value: OpcPackagePart) -> None:
        self.__content_part = value

    @property
    def dml_node_type(self) -> DmlNodeType:
        return DmlNodeType.ContentPart

    @property
    def fill(self) -> DmlFill:
        return DmlStyleFill()

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        # Do nothing.
        pass

    @property
    def outline(self) -> DmlOutline:
        return DmlOutline()

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        # Do nothing.
        pass

    @property
    def related_parts(self) -> dict[str, OpcPackagePart]:
        return self.__related_parts

    @property
    def style(self) -> DmlShapeStyle:
        return None

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        # Do nothing.
        pass