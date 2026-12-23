from __future__ import annotations
from aspose.words_foss.model.borders.border import Border
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters import cssborderstyleconverter
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.borders.linestyle import LineStyle
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    cssborderstyleconverter = _lazy_import(globals(), 'cssborderstyleconverter', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters', 'cssborderstyleconverter')


class BorderInfo:
    def __init__(self, containerDeclarations: CssDeclarationCollection, borderType: BorderType, paddingPropertyName: str) -> None:

        self.__border: Border = Border()
        cssborderstyleconverter.to_model_border(containerDeclarations, borderType, self.__border)

        self.__padding: float = containerDeclarations.get_length(paddingPropertyName)

    def apply_border_properties_to(self, border: Border) -> None:
        if self.__border.is_visible:
            border.line_style = self.__border.line_style
            border.line_width = self.__border.line_width
            border.color_internal = self.__border.color_internal

    def apply_padding_to(self, border: Border) -> None:
        if self.has_padding:
            border.set_distance_from_text_safe(self.__padding)

    @property
    def has_padding(self) -> bool:
        return not mathutil.is_min_value(self.__padding)

    @property
    def is_visible(self) -> bool:
        return self.__border.is_visible

    @property
    def line_style(self) -> LineStyle:
        return self.__border.line_style

    @property
    def padding(self) -> float:
        return self.__padding if self.has_padding else 0.0