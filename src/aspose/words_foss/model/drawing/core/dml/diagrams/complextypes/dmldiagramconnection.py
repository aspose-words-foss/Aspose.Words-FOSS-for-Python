from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconnectiontype import DmlConnectionType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
else:
    DmlConnectionType = _lazy_import(globals(), 'DmlConnectionType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconnectiontype', 'DmlConnectionType')


class DmlDiagramConnection:
    def __init__(self) -> None:
        self.__model_id: DmlModelId = None
        self.__type: DmlConnectionType = DmlConnectionType.ParentOf
        self.__destination_id: DmlModelId = None
        self.__destination_order: int = 0
        self.__source_id: DmlModelId = None
        self.__source_order: int = 0
        self.__parent_transition_id: DmlModelId = None
        self.__sibling_transition_id: DmlModelId = None
        self.__presentation_id: str = None

    @property
    def destination_id(self) -> DmlModelId:
        return self.__destination_id

    @destination_id.setter
    def destination_id(self, value: DmlModelId) -> None:
        self.__destination_id = value

    @property
    def destination_order(self) -> int:
        return self.__destination_order

    @destination_order.setter
    def destination_order(self, value: int) -> None:
        self.__destination_order = value

    @property
    def model_id(self) -> DmlModelId:
        return self.__model_id

    @model_id.setter
    def model_id(self, value: DmlModelId) -> None:
        self.__model_id = value

    @property
    def parent_transition_id(self) -> DmlModelId:
        return self.__parent_transition_id

    @parent_transition_id.setter
    def parent_transition_id(self, value: DmlModelId) -> None:
        self.__parent_transition_id = value

    @property
    def presentation_id(self) -> str:
        return self.__presentation_id

    @presentation_id.setter
    def presentation_id(self, value: str) -> None:
        self.__presentation_id = value

    @property
    def sibling_transition_id(self) -> DmlModelId:
        return self.__sibling_transition_id

    @sibling_transition_id.setter
    def sibling_transition_id(self, value: DmlModelId) -> None:
        self.__sibling_transition_id = value

    @property
    def source_id(self) -> DmlModelId:
        return self.__source_id

    @source_id.setter
    def source_id(self, value: DmlModelId) -> None:
        self.__source_id = value

    @property
    def source_order(self) -> int:
        return self.__source_order

    @source_order.setter
    def source_order(self, value: int) -> None:
        self.__source_order = value

    @property
    def type_(self) -> DmlConnectionType:
        return self.__type

    @type_.setter
    def type_(self, value: DmlConnectionType) -> None:
        self.__type = value