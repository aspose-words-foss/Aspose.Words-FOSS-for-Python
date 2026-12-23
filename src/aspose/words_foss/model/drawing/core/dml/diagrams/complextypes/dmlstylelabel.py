from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramtextpr import DmlDiagramTextPr
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle


class DmlStyleLabel(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None
        self.__scene_3_d: DmlScene3DProperties = None
        self.__shape_3_d: DmlShape3DProperties = None
        self.__text_properties: DmlDiagramTextPr = None
        self.__style: DmlShapeStyle = None

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def scene_3_d(self) -> DmlScene3DProperties:
        return self.__scene_3_d

    @scene_3_d.setter
    def scene_3_d(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d = value

    @property
    def shape_3_d(self) -> DmlShape3DProperties:
        return self.__shape_3_d

    @shape_3_d.setter
    def shape_3_d(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value

    @property
    def text_properties(self) -> DmlDiagramTextPr:
        return self.__text_properties

    @text_properties.setter
    def text_properties(self, value: DmlDiagramTextPr) -> None:
        self.__text_properties = value