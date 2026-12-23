from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguides import DmlGuides
    from aspose.words_foss.model.drawing.core.dml.path.dmlpath import DmlPath
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype import DmlTextShapeType
else:
    DmlGuides = _lazy_import(globals(), 'DmlGuides', 'aspose.words_foss.model.drawing.core.dml.guides.dmlguides', 'DmlGuides')
    DmlTextShapeType = _lazy_import(globals(), 'DmlTextShapeType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype', 'DmlTextShapeType')


class DmlPresetTextWarp:
    def __init__(self) -> None:
        self.__paths: list[DmlPath] = []
        self.__text_shape_type: DmlTextShapeType = DmlTextShapeType.None_
        self.__guides: DmlGuides = DmlGuides()

    def add_path(self, path: DmlPath) -> None:
        if path is None:
            return
        self.__paths.append(path)

    def clone(self) -> DmlPresetTextWarp:
        lhs = copy.copy(self)

        lhs.__guides = self.__guides.clone()

        if lhs.__paths is not None:
            lhs.__paths = []
            for path in self.__paths:
                lhs.__paths.append(path.clone())

        return lhs

    @property
    def guides(self) -> DmlGuides:
        return self.__guides

    @property
    def paths(self) -> list[DmlPath]:
        return self.__paths

    @property
    def text_shape_type(self) -> DmlTextShapeType:
        return self.__text_shape_type

    @text_shape_type.setter
    def text_shape_type(self, value: DmlTextShapeType) -> None:
        self.__text_shape_type = value