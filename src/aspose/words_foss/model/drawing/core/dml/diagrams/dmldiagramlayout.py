from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformcategory import DmlColorTransformCategory
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnode import DmlDiagramLayoutNode
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring import DmlDiagramString


class DmlDiagramLayout(DmlExtensionListSource):
    def __init__(self, relId: str) -> None:
        super().__init__()
        self.__sample_data: DmlDiagramDataModel = None
        self.__color_transform_sample_data: DmlDiagramDataModel = None
        self.__style_data: DmlDiagramDataModel = None
        self.__titles: list[DmlDiagramString] = None
        self.__descriptions: list[DmlDiagramString] = None
        self.__categories: list[DmlColorTransformCategory] = None
        self.__unique_id: str = None
        self.__min_version: str = None
        self.__default_style: str = None
        self.__layout_node: DmlDiagramLayoutNode = None
        self.__rel_id: str = relId

    @property
    def categories(self) -> list[DmlColorTransformCategory]:
        return self.__categories

    @categories.setter
    def categories(self, value: list[DmlColorTransformCategory]) -> None:
        self.__categories = value

    @property
    def color_transform_sample_data(self) -> DmlDiagramDataModel:
        return self.__color_transform_sample_data

    @color_transform_sample_data.setter
    def color_transform_sample_data(self, value: DmlDiagramDataModel) -> None:
        self.__color_transform_sample_data = value

    @property
    def default_style(self) -> str:
        return self.__default_style

    @default_style.setter
    def default_style(self, value: str) -> None:
        self.__default_style = value

    @property
    def descriptions(self) -> list[DmlDiagramString]:
        return self.__descriptions

    @descriptions.setter
    def descriptions(self, value: list[DmlDiagramString]) -> None:
        self.__descriptions = value

    @property
    def layout_node(self) -> DmlDiagramLayoutNode:
        return self.__layout_node

    @layout_node.setter
    def layout_node(self, value: DmlDiagramLayoutNode) -> None:
        self.__layout_node = value

    @property
    def min_version(self) -> str:
        return self.__min_version

    @min_version.setter
    def min_version(self, value: str) -> None:
        self.__min_version = value

    @property
    def rel_id(self) -> str:
        return self.__rel_id

    @property
    def sample_data(self) -> DmlDiagramDataModel:
        return self.__sample_data

    @sample_data.setter
    def sample_data(self, value: DmlDiagramDataModel) -> None:
        self.__sample_data = value

    @property
    def style_data(self) -> DmlDiagramDataModel:
        return self.__style_data

    @style_data.setter
    def style_data(self, value: DmlDiagramDataModel) -> None:
        self.__style_data = value

    @property
    def titles(self) -> list[DmlDiagramString]:
        return self.__titles

    @titles.setter
    def titles(self, value: list[DmlDiagramString]) -> None:
        self.__titles = value

    @property
    def unique_id(self) -> str:
        return self.__unique_id

    @unique_id.setter
    def unique_id(self, value: str) -> None:
        self.__unique_id = value