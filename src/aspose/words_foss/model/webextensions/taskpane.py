from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.webextensions.enums.taskpanedockstate import TaskPaneDockState
    from aspose.words_foss.model.webextensions.webextension import WebExtension
else:
    TaskPaneDockState = _lazy_import(globals(), 'TaskPaneDockState', 'aspose.words_foss.model.webextensions.enums.taskpanedockstate', 'TaskPaneDockState')
    WebExtension = _lazy_import(globals(), 'WebExtension', 'aspose.words_foss.model.webextensions.webextension', 'WebExtension')


class TaskPane:
    def __init__(self) -> None:
        self.__extension: WebExtension = WebExtension()
        self.__dock_state: TaskPaneDockState = TaskPaneDockState(0)
        self.__is_locked: bool = False
        self.__is_visible: bool = False
        self.__row: int = 0
        self.__width: float = 0.0

    @property
    def dock_state(self) -> TaskPaneDockState:
        return self.__dock_state

    @dock_state.setter
    def dock_state(self, value: TaskPaneDockState) -> None:
        self.__dock_state = value

    @property
    def is_locked(self) -> bool:
        return self.__is_locked

    @is_locked.setter
    def is_locked(self, value: bool) -> None:
        self.__is_locked = value

    @property
    def is_visible(self) -> bool:
        return self.__is_visible

    @is_visible.setter
    def is_visible(self, value: bool) -> None:
        self.__is_visible = value

    @property
    def row(self) -> int:
        return self.__row

    @row.setter
    def row(self, value: int) -> None:
        self.__row = value

    @property
    def web_extension(self) -> WebExtension:
        return self.__extension

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value