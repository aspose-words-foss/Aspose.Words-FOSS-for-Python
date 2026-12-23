from __future__ import annotations

from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits import VariousPropertiesBits
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    VariousPropertiesBits = _lazy_import(globals(), 'VariousPropertiesBits', 'aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits', 'VariousPropertiesBits')


class LabelControlPr(Forms2Pr):
    __defaults: LabelControlPr

    @classmethod
    def _static_init(cls) -> None:
        LabelControlPr.__defaults = LabelControlPr()
        base_defaults = Forms2Pr()
        base_defaults.expand_to(LabelControlPr.__defaults, True)

        LabelControlPr.__defaults[forms2attr.VariousPropertyBits] = (
            VariousPropertiesBits.Reserved1
            | VariousPropertiesBits.Enabled
            | VariousPropertiesBits.BackStyle
            | VariousPropertiesBits.Reserved2
            | VariousPropertiesBits.WordWrap
        )

    def get_defaults(self) -> AttrCollection:
        return LabelControlPr.__defaults


LabelControlPr._static_init()