from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformationstylelabel import DmlColorTransformationStyleLabel
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformcategory import DmlColorTransformCategory
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring import DmlDiagramString
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class DmlDiagramColorTransform(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__titles: list[DmlDiagramString] = None
        self.__descriptions: list[DmlDiagramString] = None
        self.__unique_id: str = None
        self.__min_version: str = None
        self.__style_labels: list[DmlColorTransformationStyleLabel] = None
        self.__categories: list[DmlColorTransformCategory] = None

    @property
    def categories(self) -> list[DmlColorTransformCategory]:
        return self.__categories

    @categories.setter
    def categories(self, value: list[DmlColorTransformCategory]) -> None:
        self.__categories = value

    @property
    def descriptions(self) -> list[DmlDiagramString]:
        return self.__descriptions

    @descriptions.setter
    def descriptions(self, value: list[DmlDiagramString]) -> None:
        self.__descriptions = value

    def get_style_label(self, labelName: str) -> DmlColorTransformationStyleLabel:
        if not stringutil.has_chars(labelName):
            return None

        for label in self.__style_labels:
            if label.name == labelName:
                return label

        return None

    @property
    def min_version(self) -> str:
        return self.__min_version

    @min_version.setter
    def min_version(self, value: str) -> None:
        self.__min_version = value

    @property
    def style_labels(self) -> list[DmlColorTransformationStyleLabel]:
        return self.__style_labels

    @style_labels.setter
    def style_labels(self, value: list[DmlColorTransformationStyleLabel]) -> None:
        self.__style_labels = value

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