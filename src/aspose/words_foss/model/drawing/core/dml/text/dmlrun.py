from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties


class DmlRun(DmlParagraphTextElementBase):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, runProperties: DmlRunProperties, /) -> None: ...
    def __init__(self, runProperties: DmlRunProperties = ..., /) -> None:
        if runProperties is ...:
            super().__init__()
        else:
            super().__init__(runProperties)
        self.__text: str = ""

    @property
    def text(self) -> str:
        if self.__text is None:
            self.__text = ""
        return self.__text

    @text.setter
    def text(self, value: str) -> None:
        self.__text = value