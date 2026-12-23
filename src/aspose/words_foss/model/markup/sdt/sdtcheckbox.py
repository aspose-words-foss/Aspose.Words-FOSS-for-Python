from __future__ import annotations
import copy

from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo import SdtCheckBoxStateInfo
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    SdtCheckBoxStateInfo = _lazy_import(globals(), 'SdtCheckBoxStateInfo', 'aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo', 'SdtCheckBoxStateInfo')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class SdtCheckBox(SdtControlProperties):
    def __init__(self) -> None:
        super().__init__()
        self.__checked: bool = False
        self.__checked_state_info: SdtCheckBoxStateInfo = SdtCheckBoxStateInfo.DefaultCheckedStateInfo
        self.__unchecked_state_info: SdtCheckBoxStateInfo = SdtCheckBoxStateInfo.DefaultUncheckedStateInfo

    @property
    def checked(self) -> bool:
        return self.__checked

    @checked.setter
    def checked(self, value: bool) -> None:
        self.__checked = value

    @property
    def checked_state_info(self) -> SdtCheckBoxStateInfo:
        return self.__checked_state_info

    @checked_state_info.setter
    def checked_state_info(self, value: SdtCheckBoxStateInfo) -> None:
        self.__checked_state_info = value

    def clone(self) -> SdtControlProperties:
        lhs = copy.copy(self)
        lhs.__checked_state_info = self.__checked_state_info.clone()
        lhs.__unchecked_state_info = self.__unchecked_state_info.clone()
        return lhs

    @property
    def type_(self) -> SdtType:
        return SdtType.Checkbox

    @property
    def unchecked_state_info(self) -> SdtCheckBoxStateInfo:
        return self.__unchecked_state_info

    @unchecked_state_info.setter
    def unchecked_state_info(self, value: SdtCheckBoxStateInfo) -> None:
        self.__unchecked_state_info = value