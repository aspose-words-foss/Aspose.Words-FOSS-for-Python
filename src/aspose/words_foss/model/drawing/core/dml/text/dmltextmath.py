from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.math.mathobject import MathObject
else:
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph


class DmlTextMath(DmlParagraphTextElementBase):

    @overload
    def __init__(self, mathObject: MathObject, /) -> None: ...

    @overload
    def __init__(self, mathObject: MathObject, runPr: DmlRunProperties, /) -> None: ...

    def __init__(self, mathObject: MathObject, runPr: DmlRunProperties = ..., /) -> None:
        if runPr is ...:
            runPr = DmlRunProperties()
        super().__init__()
        self.__elements: list[DmlParagraphTextElementBase] = []
        self.__is_root_element: bool = False
        self.run_properties = runPr
        self.__math_object: MathObject = mathObject

    def add_element(self, element: DmlParagraphTextElementBase) -> None:
        self.__elements.append(element)

    def clone(self) -> DmlParagraphTextElementBase:
        lhs = super().clone()
        if self.__elements is not None:
            lhs.__elements = []
            for element in self.__elements:
                lhs.add_element(element.clone())
        return lhs

    @property
    def elements(self) -> list[DmlParagraphTextElementBase]:
        return self.__elements

    @property
    def is_root_element(self) -> bool:
        return self.__is_root_element

    @is_root_element.setter
    def is_root_element(self, value: bool) -> None:
        self.__is_root_element = value

    @property
    def math_object(self) -> MathObject:
        return self.__math_object

    def set_paragraph(self, paragraph: DmlParagraph) -> None:
        super().set_paragraph(paragraph)
        for element in self.__elements:
            element.set_paragraph(paragraph)