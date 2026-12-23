from __future__ import annotations

import copy

from aspose.words_foss.model.themes.effectstyle import EffectStyle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference import DmlEffectReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfillreference import DmlFillReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference import DmlFontReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmllinereference import DmlLineReference
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    DmlEffectReference = _lazy_import(globals(), 'DmlEffectReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference', 'DmlEffectReference')
    DmlFillReference = _lazy_import(globals(), 'DmlFillReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfillreference', 'DmlFillReference')
    DmlFontReference = _lazy_import(globals(), 'DmlFontReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference', 'DmlFontReference')
    DmlLineReference = _lazy_import(globals(), 'DmlLineReference', 'aspose.words_foss.model.drawing.core.dml.styles.dmllinereference', 'DmlLineReference')


class DmlShapeStyle:
    def __init__(self) -> None:
        self.__effect_reference: DmlEffectReference | None = None
        self.__fill_reference: DmlFillReference | None = None
        self.__font_reference: DmlFontReference | None = None
        self.__line_reference: DmlLineReference | None = None

    def clone(self) -> DmlShapeStyle:
        if self.is_empty:
            return DmlShapeStyle()

        lhs = copy.copy(self)
        if self.__effect_reference is not None:
            lhs.effect_reference = self.__effect_reference.clone()
        if self.__fill_reference is not None:
            lhs.fill_reference = self.__fill_reference.clone()
        if self.__font_reference is not None:
            lhs.__font_reference = self.__font_reference.clone()
        if self.__line_reference is not None:
            lhs.line_reference = self.__line_reference.clone()
        return lhs

    @property
    def effect_reference(self) -> DmlEffectReference:
        if self.__effect_reference is None:
            self.__effect_reference = DmlEffectReference()
        return self.__effect_reference

    @effect_reference.setter
    def effect_reference(self, value: DmlEffectReference) -> None:
        self.__effect_reference = value

    @property
    def fill_reference(self) -> DmlFillReference:
        if self.__fill_reference is None:
            self.__fill_reference = DmlFillReference()
        return self.__fill_reference

    @fill_reference.setter
    def fill_reference(self, value: DmlFillReference) -> None:
        self.__fill_reference = value

    @property
    def font_reference(self) -> DmlFontReference:
        if self.__font_reference is None:
            self.__font_reference = DmlFontReference()
        return self.__font_reference

    @font_reference.setter
    def font_reference(self, value: DmlFontReference) -> None:
        self.__font_reference = value

    def get_effect_style(self, theme: IThemeProvider) -> EffectStyle:
        return self.effect_reference.get_effect_style(theme)

    @property
    def is_empty(self) -> bool:
        return (
            (self.__effect_reference is None or self.__effect_reference.is_empty)
            and (self.__fill_reference is None or self.__fill_reference.is_empty)
            and (self.__font_reference is None or self.__font_reference.is_empty)
            and (self.__line_reference is None or self.__line_reference.is_empty)
        )

    @property
    def line_reference(self) -> DmlLineReference:
        if self.__line_reference is None:
            self.__line_reference = DmlLineReference()
        return self.__line_reference

    @line_reference.setter
    def line_reference(self, value: DmlLineReference) -> None:
        self.__line_reference = value