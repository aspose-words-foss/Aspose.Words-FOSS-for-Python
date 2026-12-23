from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlfunctionoperator import DmlFunctionOperator
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlfunctiontype import DmlFunctionType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes import DmlIteratorAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlvariabletype import DmlVariableType
else:
    DmlFunctionOperator = _lazy_import(globals(), 'DmlFunctionOperator', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlfunctionoperator', 'DmlFunctionOperator')
    DmlFunctionType = _lazy_import(globals(), 'DmlFunctionType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlfunctiontype', 'DmlFunctionType')
    DmlIteratorAttributes = _lazy_import(globals(), 'DmlIteratorAttributes', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes', 'DmlIteratorAttributes')
    DmlVariableType = _lazy_import(globals(), 'DmlVariableType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlvariabletype', 'DmlVariableType')


class DmlWhen(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__name = None
        self.__iterator_attributes = DmlIteratorAttributes()
        self.__function = DmlFunctionType(0)
        self.__operator = DmlFunctionOperator(0)
        self.__argument = DmlVariableType.None_
        self.__value = None
        self.__content = None

    @property
    def argument(self) -> DmlVariableType:
        return self.__argument

    @argument.setter
    def argument(self, value: DmlVariableType) -> None:
        self.__argument = value

    @property
    def content(self) -> list[DmlDiagramLayoutNodeContentItem]:
        return self.__content

    @content.setter
    def content(self, value: list[DmlDiagramLayoutNodeContentItem]) -> None:
        self.__content = value

    def deep_copy(self) -> DmlWhen:
        result = copy.copy(self)
        result.content = [item.deep_copy() for item in self.__content]
        return result

    @property
    def function(self) -> DmlFunctionType:
        return self.__function

    @function.setter
    def function(self, value: DmlFunctionType) -> None:
        self.__function = value

    @property
    def iterator_attributes(self) -> DmlIteratorAttributes:
        return self.__iterator_attributes

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def operator(self) -> DmlFunctionOperator:
        return self.__operator

    @operator.setter
    def operator(self, value: DmlFunctionOperator) -> None:
        self.__operator = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value