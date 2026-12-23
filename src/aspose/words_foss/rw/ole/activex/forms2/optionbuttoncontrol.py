from __future__ import annotations
from aspose.words_foss.rw.ole.activex.forms2.morphdatacontrol import MorphDataControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from aspose.words_foss.rw.ole.activex.forms2.types.displaystyle import DisplayStyle
    from aspose.words_foss.rw.ole.activex.forms2.types.fonteffects import FontEffects
    from aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign import ParagraphAlign
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole import oleutil
else:
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    DisplayStyle = _lazy_import(globals(), 'DisplayStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.displaystyle', 'DisplayStyle')
    FontEffects = _lazy_import(globals(), 'FontEffects', 'aspose.words_foss.rw.ole.activex.forms2.types.fonteffects', 'FontEffects')
    ParagraphAlign = _lazy_import(globals(), 'ParagraphAlign', 'aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign', 'ParagraphAlign')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')


class OptionButtonControl(MorphDataControl):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(108, 18)
        self.display_style = DisplayStyle.OptionButton
        self.size = self.__default_size

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.OptionButton

    @property
    def clsid_virtual(self) -> str:
        return OleControl._option_button_control_clsid

    @property
    def font_effects(self) -> FontEffects:
        return FontEffects(self.Pr.fetch_attr(forms2attr.FontEffects))

    @font_effects.setter
    def font_effects(self, value: FontEffects) -> None:
        self.Pr.set_attr(forms2attr.FontEffects, value)

    @property
    def font_height(self) -> int:
        return self.Pr.fetch_attr(forms2attr.FontHeight)

    @font_height.setter
    def font_height(self, value: int) -> None:
        self.Pr.set_attr(forms2attr.FontHeight, value)

    @property
    def font_name(self) -> str:
        return self.Pr.fetch_attr(forms2attr.FontName)

    @font_name.setter
    def font_name(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.FontName, value)

    @property
    def paragraph_align(self) -> ParagraphAlign:
        return ParagraphAlign(self.Pr.fetch_attr(forms2attr.ParagraphAlign))

    @paragraph_align.setter
    def paragraph_align(self, value: ParagraphAlign) -> None:
        self.Pr.set_attr(forms2attr.ParagraphAlign, value)

    @property
    def selected(self) -> bool:
        return oleutil.to_nullable_bool(self.value) == NullableBool.True_

    @selected.setter
    def selected(self, value: bool) -> None:
        self.value = oleutil.to_string(
            NullableBool.True_ if value else NullableBool.False_
        )

    @property
    def selected_internal(self) -> NullableBool:
        return oleutil.to_nullable_bool(self.value)

    @selected_internal.setter
    def selected_internal(self, value: NullableBool) -> None:
        self.value = oleutil.to_string(value)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.OptionButton

    type = type_
