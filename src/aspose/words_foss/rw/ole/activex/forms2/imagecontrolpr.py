from __future__ import annotations

from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.rw.ole.activex.forms2.types.borderstyle import BorderStyle
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
else:
    BorderStyle = _lazy_import(globals(), 'BorderStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.borderstyle', 'BorderStyle')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')


class ImageControlPr(Forms2Pr):
    __defaults: ImageControlPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = ImageControlPr()
        base_defaults = Forms2Pr()
        base_defaults.expand_to(cls.__defaults, True)
        cls.__defaults[forms2attr.BorderStyle] = BorderStyle.Single

    def get_defaults(self) -> AttrCollection:
        return ImageControlPr.__defaults


ImageControlPr._static_init()