from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlflattext import DmlFlatText
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties


class DmlDiagramTextPr:
    def __init__(self) -> None:
        self.__flat_text: DmlFlatText = None
        self.__shape_3_d_properties: DmlShape3DProperties = None

    @property
    def flat_text(self) -> DmlFlatText:
        return self.__flat_text

    @flat_text.setter
    def flat_text(self, value: DmlFlatText) -> None:
        self.__flat_text = value

    @property
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        return self.__shape_3_d_properties

    @shape_3_d_properties.setter
    def shape_3_d_properties(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d_properties = value