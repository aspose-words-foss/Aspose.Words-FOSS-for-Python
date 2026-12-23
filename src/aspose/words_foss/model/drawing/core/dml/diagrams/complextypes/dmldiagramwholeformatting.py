from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
else:
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')


class DmlDiagramWholeFormatting:
    def __init__(self) -> None:
        self.__outline: DmlOutline = None
        self.__effects: DmlShapeEffectsCollection = None

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    @property
    def outline(self) -> DmlOutline:
        if self.__outline is None:
            self.__outline = DmlOutline()
        return self.__outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.__outline = value