from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeadjust import DmlShapeAdjust
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')


class DmlDiagramShape(DmlDiagramLayoutNodeContentItem):
    def __init__(self) -> None:
        super().__init__()
        self.__rotation: DmlAngle = None
        self.__type: str = None
        self.__z_order: int = 0
        self.__hide_geometry: bool = False
        self.__prevent_text_editing: bool = False
        self.__image_placeholder: bool = False
        self.__adjust_list: list[DmlShapeAdjust] = None
        self.__blip_reference: str = None
        self.__blip_data: list[int] = None

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_shape(self)

    @property
    def adjust_list(self) -> list[DmlShapeAdjust]:
        return self.__adjust_list

    @adjust_list.setter
    def adjust_list(self, value: list[DmlShapeAdjust]) -> None:
        self.__adjust_list = value

    @property
    def blip_data(self) -> list[int]:
        return self.__blip_data

    @blip_data.setter
    def blip_data(self, value: list[int]) -> None:
        self.__blip_data = value

    @property
    def blip_reference(self) -> str:
        return self.__blip_reference

    @blip_reference.setter
    def blip_reference(self, value: str) -> None:
        self.__blip_reference = value

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.Shape

    @property
    def hide_geometry(self) -> bool:
        return self.__hide_geometry

    @hide_geometry.setter
    def hide_geometry(self, value: bool) -> None:
        self.__hide_geometry = value

    @property
    def image_placeholder(self) -> bool:
        return self.__image_placeholder

    @image_placeholder.setter
    def image_placeholder(self, value: bool) -> None:
        self.__image_placeholder = value

    @property
    def prevent_text_editing(self) -> bool:
        return self.__prevent_text_editing

    @prevent_text_editing.setter
    def prevent_text_editing(self, value: bool) -> None:
        self.__prevent_text_editing = value

    @property
    def rotation(self) -> DmlAngle:
        return self.__rotation

    @rotation.setter
    def rotation(self, value: DmlAngle) -> None:
        self.__rotation = value

    @property
    def type_(self) -> str:
        return self.__type

    @type_.setter
    def type_(self, value: str) -> None:
        self.__type = value

    @property
    def z_order(self) -> int:
        return self.__z_order

    @z_order.setter
    def z_order(self, value: int) -> None:
        self.__z_order = value