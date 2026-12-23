from __future__ import annotations
import copy
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
else:
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')


class DmlParagraphTextElementBase:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, runProperties: DmlRunProperties, /) -> None: ...
    def __init__(self, runProperties: DmlRunProperties = ..., /) -> None:
        self.__paragraph: 'DmlParagraph | None' = None
        self.__run_properties: 'DmlRunProperties | None' = None
        if runProperties is not ...:
            self.__run_properties = runProperties

    def clone(self) -> 'DmlParagraphTextElementBase':
        lhs = copy.copy(self)
        if self.__run_properties is not None:
            lhs.__run_properties = self.__run_properties.clone()
        return lhs

    @property
    def paragraph(self) -> 'DmlParagraph':
        return self.__paragraph

    @property
    def run_properties(self) -> DmlRunProperties:
        if self.__run_properties is None:
            self.__run_properties = DmlRunProperties()
        return self.__run_properties

    @run_properties.setter
    def run_properties(self, value: DmlRunProperties) -> None:
        self.__run_properties = value

    def set_paragraph(self, paragraph: 'DmlParagraph') -> None:
        self.__paragraph = paragraph
        self.run_properties.set_parent_properties(paragraph.properties.default_run_properties)