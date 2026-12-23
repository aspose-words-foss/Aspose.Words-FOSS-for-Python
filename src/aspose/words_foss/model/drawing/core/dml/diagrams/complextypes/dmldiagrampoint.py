from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlpointtype import DmlPointType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertyset import DmlPropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlshapeproperties import DmlShapeProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
else:
    DmlPointType = _lazy_import(globals(), 'DmlPointType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlpointtype', 'DmlPointType')


class DmlDiagramPoint(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__model_id: DmlModelId = None
        self.__type: DmlPointType = DmlPointType.Node
        self.__connection_id: DmlModelId = None
        self.__text_body: DmlTextBody = None
        self.__shape_properties: DmlShapeProperties = None
        self.__property_set: DmlPropertySet = None
        self.__fallback_point: DmlDiagramPoint = None
        self.__choice_attributes: dict[str, str] = None
        self.__alternate_content_attributes: dict[str, str] = None

    @property
    def alternate_content_attributes(self) -> dict[str, str]:
        if self.__alternate_content_attributes is None:
            self.__alternate_content_attributes = {}
        return self.__alternate_content_attributes

    @property
    def alternate_content_choice_attributes(self) -> dict[str, str]:
        if self.__choice_attributes is None:
            self.__choice_attributes = {}
        return self.__choice_attributes

    @property
    def alternate_content_fallback_point(self) -> DmlDiagramPoint:
        return self.__fallback_point

    @alternate_content_fallback_point.setter
    def alternate_content_fallback_point(self, value: DmlDiagramPoint) -> None:
        self.__fallback_point = value

    @property
    def connection_id(self) -> DmlModelId:
        return self.__connection_id

    @connection_id.setter
    def connection_id(self, value: DmlModelId) -> None:
        self.__connection_id = value

    @property
    def model_id(self) -> DmlModelId:
        return self.__model_id

    @model_id.setter
    def model_id(self, value: DmlModelId) -> None:
        self.__model_id = value

    @property
    def property_set(self) -> DmlPropertySet:
        return self.__property_set

    @property_set.setter
    def property_set(self, value: DmlPropertySet) -> None:
        self.__property_set = value

    @property
    def shape_properties(self) -> DmlShapeProperties:
        return self.__shape_properties

    @shape_properties.setter
    def shape_properties(self, value: DmlShapeProperties) -> None:
        self.__shape_properties = value

    @property
    def text_body(self) -> DmlTextBody:
        return self.__text_body

    @text_body.setter
    def text_body(self, value: DmlTextBody) -> None:
        self.__text_body = value

    @property
    def type_(self) -> DmlPointType:
        return self.__type

    @type_.setter
    def type_(self, value: DmlPointType) -> None:
        self.__type = value