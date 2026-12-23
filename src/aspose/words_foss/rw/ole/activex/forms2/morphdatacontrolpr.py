from __future__ import annotations

from aspose.words_foss.rw.ole.activex.forms2.forms2pr import Forms2Pr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.rw.ole.activex.forms2.types.olecolor import OleColor
    from aspose.words_foss.rw.ole.activex.forms2.types.specialeffect import SpecialEffect
    from aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits import VariousPropertiesBits
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
else:
    OleColor = _lazy_import(globals(), 'OleColor', 'aspose.words_foss.rw.ole.activex.forms2.types.olecolor', 'OleColor')
    SpecialEffect = _lazy_import(globals(), 'SpecialEffect', 'aspose.words_foss.rw.ole.activex.forms2.types.specialeffect', 'SpecialEffect')
    VariousPropertiesBits = _lazy_import(globals(), 'VariousPropertiesBits', 'aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits', 'VariousPropertiesBits')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')


class MorphDataControlPr(Forms2Pr):
    __defaults: MorphDataControlPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = cls()
        base_defaults = Forms2Pr()
        base_defaults.expand_to(cls.__defaults, True)

        cls.__defaults[forms2attr.BackgroundColor] = OleColor.from_raw(0x80000005)
        cls.__defaults[forms2attr.ForegroundColor] = OleColor.from_raw(0x80000008)
        cls.__defaults[forms2attr.SpecialEffect] = SpecialEffect.Sunken
        cls.__defaults[forms2attr.VariousPropertyBits] = (
            VariousPropertiesBits.Reserved1
            | VariousPropertiesBits.Enabled
            | VariousPropertiesBits.BackStyle
            | VariousPropertiesBits.Reserved2
            | VariousPropertiesBits.IntegralHeight
            | VariousPropertiesBits.WordWrap
            | VariousPropertiesBits.SelectionMargin
            | VariousPropertiesBits.AutoWordSelect
            | VariousPropertiesBits.HideSelection
        )

    def get_defaults(self) -> AttrCollection:
        return MorphDataControlPr.__defaults


MorphDataControlPr._static_init()