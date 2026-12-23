from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.themes.defaultshapeproperties import DefaultShapeProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartfontreference import DmlChartFontReference
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylereference import DmlChartStyleReference
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
else:
    DmlChartFontReference = _lazy_import(globals(), 'DmlChartFontReference', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartfontreference', 'DmlChartFontReference')
    DmlChartStyleReference = _lazy_import(globals(), 'DmlChartStyleReference', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylereference', 'DmlChartStyleReference')


class DmlChartStyleEntry(DmlExtensionListSource):
    LineWidthScaleDefault: float = 1.0

    def __init__(self) -> None:
        super().__init__()
        self.__line_reference: DmlChartStyleReference = None
        self.__line_width_scale: float = DmlChartStyleEntry.LineWidthScaleDefault
        self.__fill_reference: DmlChartStyleReference = None
        self.__effect_reference: DmlChartStyleReference = None
        self.__font_reference: DmlChartFontReference = None
        self.__shape_pr: DefaultShapeProperties = None
        self.__default_run_pr: DmlRunProperties = None
        self.__text_body_pr: DmlTextBodyProperties = None
        self.__modifiers: list[str] = None

    def clone(self) -> DmlChartStyleEntry:
        lhs: DmlChartStyleEntry = copy.copy(self)

        lhs.__line_reference = self.clone_reference(self.__line_reference)
        lhs.__fill_reference = self.clone_reference(self.__fill_reference)
        lhs.__effect_reference = self.clone_reference(self.__effect_reference)

        if self.__font_reference is not None:
            lhs.__font_reference = self.__font_reference.clone()
        if self.__shape_pr is not None:
            lhs.__shape_pr = self.__shape_pr.clone()
        if self.__default_run_pr is not None:
            lhs.__default_run_pr = self.__default_run_pr.clone()
        if self.__text_body_pr is not None:
            lhs.__text_body_pr = self.__text_body_pr.clone()

        if self.__modifiers is not None:
            lhs.__modifiers = list(self.__modifiers)

        lhs.extensions = self.clone_extensions()

        return lhs

    @staticmethod
    def clone_reference(reference: DmlChartStyleReference) -> DmlChartStyleReference:
        return reference.clone() if reference is not None else None

    @property
    def default_run_pr(self) -> DmlRunProperties:
        return self.__default_run_pr

    @default_run_pr.setter
    def default_run_pr(self, value: DmlRunProperties) -> None:
        self.__default_run_pr = value

    @property
    def effect_reference(self) -> DmlChartStyleReference:
        if self.__effect_reference is None:
            self.__effect_reference = DmlChartStyleReference()
        return self.__effect_reference

    @effect_reference.setter
    def effect_reference(self, value: DmlChartStyleReference) -> None:
        self.__effect_reference = value

    @property
    def fill_reference(self) -> DmlChartStyleReference:
        if self.__fill_reference is None:
            self.__fill_reference = DmlChartStyleReference()
        return self.__fill_reference

    @fill_reference.setter
    def fill_reference(self, value: DmlChartStyleReference) -> None:
        self.__fill_reference = value

    @property
    def font_reference(self) -> DmlChartFontReference:
        if self.__font_reference is None:
            self.__font_reference = DmlChartFontReference()
        return self.__font_reference

    @font_reference.setter
    def font_reference(self, value: DmlChartFontReference) -> None:
        self.__font_reference = value

    @property
    def line_reference(self) -> DmlChartStyleReference:
        if self.__line_reference is None:
            self.__line_reference = DmlChartStyleReference()
        return self.__line_reference

    @line_reference.setter
    def line_reference(self, value: DmlChartStyleReference) -> None:
        self.__line_reference = value

    @property
    def line_width_scale(self) -> float:
        return self.__line_width_scale

    @line_width_scale.setter
    def line_width_scale(self, value: float) -> None:
        self.__line_width_scale = value

    @property
    def modifiers(self) -> list[str]:
        return self.__modifiers

    @modifiers.setter
    def modifiers(self, value: list[str]) -> None:
        self.__modifiers = value

    @property
    def shape_pr(self) -> DefaultShapeProperties:
        return self.__shape_pr

    @shape_pr.setter
    def shape_pr(self, value: DefaultShapeProperties) -> None:
        self.__shape_pr = value

    @property
    def text_body_pr(self) -> DmlTextBodyProperties:
        return self.__text_body_pr

    @text_body_pr.setter
    def text_body_pr(self, value: DmlTextBodyProperties) -> None:
        self.__text_body_pr = value