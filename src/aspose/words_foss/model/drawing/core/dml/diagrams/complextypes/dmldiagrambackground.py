from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill import DmlStyleFill
else:
    DmlStyleFill = _lazy_import(globals(), 'DmlStyleFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill', 'DmlStyleFill')


class DmlDiagramBackground:
    def __init__(self) -> None:
        self.__fill: DmlFill = None
        self.__effects: DmlShapeEffectsCollection = None

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    @property
    def fill(self) -> DmlFill:
        # If fill isn't specified then use new DmlStyleFill.
        if self.__fill is None:
            self.__fill = DmlStyleFill()

        return self.__fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill = value