from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2.types.tabflag import TabFlag
else:
    TabFlag = _lazy_import(globals(), 'TabFlag', 'aspose.words_foss.rw.ole.activex.forms2.types.tabflag', 'TabFlag')


class TabStripTab:
    def __init__(self, caption: str) -> None:
        self.__visible: bool = True
        self.__enabled: bool = True
        self.__caption: str = caption
        self.__tip: str = ""
        self.__name: str = ""
        self.__tag: str = ""
        self.__accelerator: str = "\0"

    @property
    def accelerator(self) -> str:
        return self.__accelerator

    @accelerator.setter
    def accelerator(self, value: str) -> None:
        self.__accelerator = value

    @property
    def caption(self) -> str:
        return self.__caption

    @caption.setter
    def caption(self, value: str) -> None:
        self.__caption = value

    @property
    def enabled(self) -> bool:
        return self.__enabled

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self.__enabled = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def tab_flag(self) -> TabFlag:
        tab_flag = TabFlag.None_

        if self.visible:
            tab_flag |= TabFlag.Visible
        if self.enabled:
            tab_flag |= TabFlag.Enabled

        return tab_flag

    @tab_flag.setter
    def tab_flag(self, value: TabFlag) -> None:
        self.visible = (value & TabFlag.Visible) != 0
        self.enabled = (value & TabFlag.Enabled) != 0

    @property
    def tag(self) -> str:
        return self.__tag

    @tag.setter
    def tag(self, value: str) -> None:
        self.__tag = value

    @property
    def tip(self) -> str:
        return self.__tip

    @tip.setter
    def tip(self, value: str) -> None:
        self.__tip = value

    @property
    def visible(self) -> bool:
        return self.__visible

    @visible.setter
    def visible(self, value: bool) -> None:
        self.__visible = value