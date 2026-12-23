from __future__ import annotations

from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')


class FormControlPr(Forms2Pr):
    __defaults: FormControlPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = FormControlPr()
        base_defaults = Forms2Pr()
        base_defaults.expand_to(cls.__defaults, True)

        cls.__defaults[forms2attr.Size] = OleSize(4000, 3000)

    def get_defaults(self) -> AttrCollection:
        return FormControlPr.__defaults


FormControlPr._static_init()