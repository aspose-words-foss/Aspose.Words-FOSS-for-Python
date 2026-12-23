from __future__ import annotations

from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')


class ScrollBarControlPr(Forms2Pr):
    __defaults: ScrollBarControlPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = ScrollBarControlPr()
        base_defaults = Forms2Pr()
        base_defaults.expand_to(cls.__defaults, True)
        cls.__defaults[forms2attr.Max] = 32767

    def get_defaults(self) -> AttrCollection:
        return ScrollBarControlPr.__defaults


ScrollBarControlPr._static_init()