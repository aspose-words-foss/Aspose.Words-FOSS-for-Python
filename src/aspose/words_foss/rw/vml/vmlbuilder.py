from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.rw.vml import vmlcolor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')


class VmlBuilder:
    def __init__(self, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder

    def write_vml_attribute(self, attributeName: str, value: object) -> None:
        if isinstance(value, bool):
            self.__builder.write_attribute(attributeName, "t" if value else "f")
        elif isinstance(value, DrColor):
            self.__builder.write_attribute(attributeName, vmlcolor.color_to_vml(value))
        else:
            self.__builder.write_attribute(attributeName, value)

    @overload
    def write_vml_attribute_if_not_default(self, attributeName: str, value: object, defaultValue: object, /) -> None: ...
    @overload
    def write_vml_attribute_if_not_default(self, attributeName: str, value: bool, defaultValue: bool, /) -> None: ...
    def write_vml_attribute_if_not_default(self, attributeName: str, value: object | bool, defaultValue: object | bool, /) -> None:
        if isinstance(value, bool) and isinstance(defaultValue, bool):
            if value != defaultValue:
                self.__builder.write_attribute_string(attributeName, "t" if value else "f")
            return
        if value is not None and not (value == defaultValue):
            self.write_vml_attribute(attributeName, value)