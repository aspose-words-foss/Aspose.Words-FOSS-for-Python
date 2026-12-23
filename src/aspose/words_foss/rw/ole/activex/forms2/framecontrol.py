from __future__ import annotations
from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
else:
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')


class FrameControl(FormControl):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(216, 144)
        self.size = self.__default_size

    @property
    def clsid_virtual(self) -> str:
        return OleControl._frame_control_clsid

    @property
    def is_composite(self) -> bool:
        return True

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.Frame