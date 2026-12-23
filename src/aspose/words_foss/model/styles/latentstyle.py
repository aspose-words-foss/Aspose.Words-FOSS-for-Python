from __future__ import annotations

import copy

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class LatentStyle:
    def __init__(self, styleIdentifier: StyleIdentifier, locked: bool, quickStyle: bool, semiHidden: bool, uiPriority: int, unhideWhenUsed: bool) -> None:
        if styleIdentifier == StyleIdentifier.User:
            raise ArgumentOutOfRangeException("styleIdentifier")

        self.__style_identifier: StyleIdentifier = styleIdentifier
        self.__ui_priority: int = uiPriority
        self.__locked: bool = locked
        self.__semi_hidden: bool = semiHidden
        self.__unhide_when_used: bool = unhideWhenUsed
        self.__quick_style: bool = quickStyle

    def clone(self) -> LatentStyle:
        # RK Memberwise clone is enough.
        return copy.copy(self)

    def equals(self, lsd: LatentStyle) -> bool:
        return (
            (lsd.__locked == self.__locked)
            and (lsd.__quick_style == self.__quick_style)
            and (lsd.__semi_hidden == self.__semi_hidden)
            and (lsd.__ui_priority == self.__ui_priority)
            and (lsd.__unhide_when_used == self.__unhide_when_used)
        )


    @property
    def locked(self) -> bool:
        return self.__locked

    @locked.setter
    def locked(self, value: bool) -> None:
        self.__locked = value

    @property
    def quick_style(self) -> bool:
        return self.__quick_style

    @quick_style.setter
    def quick_style(self, value: bool) -> None:
        self.__quick_style = value

    @property
    def semi_hidden(self) -> bool:
        return self.__semi_hidden

    @semi_hidden.setter
    def semi_hidden(self, value: bool) -> None:
        self.__semi_hidden = value

    @property
    def style_identifier(self) -> StyleIdentifier:
        return self.__style_identifier

    @property
    def ui_priority(self) -> int:
        return self.__ui_priority

    @ui_priority.setter
    def ui_priority(self, value: int) -> None:
        self.__ui_priority = value

    @property
    def unhide_when_used(self) -> bool:
        return self.__unhide_when_used

    @unhide_when_used.setter
    def unhide_when_used(self, value: bool) -> None:
        self.__unhide_when_used = value