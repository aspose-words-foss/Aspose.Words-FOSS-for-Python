from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties import DmlParagraphProperties
else:
    DmlParagraphProperties = _lazy_import(globals(), 'DmlParagraphProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties', 'DmlParagraphProperties')


class DmlTextField(DmlParagraphTextElementBase):

    def __init__(self) -> None:
        super().__init__()
        self.__id = "00000000-0000-0000-0000-000000000000"
        self.__paragraph_properties = None
        self.__text = None
        self.__type = None

    def clone(self) -> DmlParagraphTextElementBase:
        lhs = super().clone()

        if self.__paragraph_properties is not None:
            lhs.__paragraph_properties = self.__paragraph_properties.clone()

        return lhs

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def paragraph_properties(self) -> DmlParagraphProperties:
        if self.__paragraph_properties is None:
            self.__paragraph_properties = DmlParagraphProperties()
        return self.__paragraph_properties

    @property
    def text(self) -> str:
        if self.__text is None:
            self.__text = ""
        return self.__text

    @text.setter
    def text(self, value: str) -> None:
        self.__text = value

    @property
    def type_(self) -> str:
        if self.__type is None:
            self.__type = ""
        return self.__type

    @type_.setter
    def type_(self, value: str) -> None:
        self.__type = value