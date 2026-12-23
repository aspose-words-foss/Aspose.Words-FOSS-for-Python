from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlaxistype import DmlAxisType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlelementtype import DmlElementType


class DmlIteratorAttributes:
    def __init__(self) -> None:
        self.__axis_type: list[DmlAxisType] = []
        self.__point_type: list[DmlElementType] = []
        self.__hide_last_transition: list[bool] = []
        self.__start: list[int] = []
        self.__count: list[int] = []
        self.__step: list[int] = []

    @property
    def axis_type(self) -> list[DmlAxisType]:
        return self.__axis_type

    @axis_type.setter
    def axis_type(self, value: list[DmlAxisType]) -> None:
        self.__axis_type = value

    @property
    def count(self) -> list[int]:
        return self.__count

    @count.setter
    def count(self, value: list[int]) -> None:
        self.__count = value

    @property
    def hide_last_transition(self) -> list[bool]:
        return self.__hide_last_transition

    @hide_last_transition.setter
    def hide_last_transition(self, value: list[bool]) -> None:
        self.__hide_last_transition = value

    @property
    def point_type(self) -> list[DmlElementType]:
        return self.__point_type

    @point_type.setter
    def point_type(self, value: list[DmlElementType]) -> None:
        self.__point_type = value

    @property
    def start(self) -> list[int]:
        return self.__start

    @start.setter
    def start(self, value: list[int]) -> None:
        self.__start = value

    @property
    def step(self) -> list[int]:
        return self.__step

    @step.setter
    def step(self, value: list[int]) -> None:
        self.__step = value