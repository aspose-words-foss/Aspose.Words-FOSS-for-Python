from __future__ import annotations
import copy

from aspose.words_foss.rw.ole.activex.forms2.morphdatacontrol import MorphDataControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from aspose.words_foss.rw.ole.activex.forms2.types.displaystyle import DisplayStyle
    from aspose.words_foss.rw.ole.activex.forms2.types.dropbuttonstyle import DropButtonStyle
    from aspose.words_foss.rw.ole.activex.forms2.types.fonteffects import FontEffects
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign import ParagraphAlign
    from aspose.words_foss.rw.ole.activex.forms2.types.showdropbuttonwhen import ShowDropButtonWhen
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    DisplayStyle = _lazy_import(globals(), 'DisplayStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.displaystyle', 'DisplayStyle')
    DropButtonStyle = _lazy_import(globals(), 'DropButtonStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.dropbuttonstyle', 'DropButtonStyle')
    FontEffects = _lazy_import(globals(), 'FontEffects', 'aspose.words_foss.rw.ole.activex.forms2.types.fonteffects', 'FontEffects')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    ParagraphAlign = _lazy_import(globals(), 'ParagraphAlign', 'aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign', 'ParagraphAlign')
    ShowDropButtonWhen = _lazy_import(globals(), 'ShowDropButtonWhen', 'aspose.words_foss.rw.ole.activex.forms2.types.showdropbuttonwhen', 'ShowDropButtonWhen')


class ComboBoxControl(MorphDataControl):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(72, 18)
        self.display_style = DisplayStyle.Combo
        self.size = copy.copy(self.__default_size)

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.ComboBox

    @property
    def clsid_virtual(self) -> str:
        return OleControl._combo_box_control_clsid

    @property
    def drop_button_style(self) -> DropButtonStyle:
        return DropButtonStyle(self.Pr.fetch_attr(forms2attr.DropButtonStyle))

    @drop_button_style.setter
    def drop_button_style(self, value: DropButtonStyle) -> None:
        self.Pr.set_attr(forms2attr.DropButtonStyle, value)

    @property
    def font_effects(self) -> FontEffects:
        return FontEffects(self.Pr.fetch_attr(forms2attr.FontEffects))

    @font_effects.setter
    def font_effects(self, value: FontEffects) -> None:
        self.Pr.set_attr(forms2attr.FontEffects, value)

    @property
    def font_height(self) -> int:
        return int(self.Pr.fetch_attr(forms2attr.FontHeight))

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
    def selected_value(self) -> str:
        return self.Pr.fetch_attr(forms2attr.Value)

    @selected_value.setter
    def selected_value(self, value: str) -> None:
        self.Pr.set_attr(forms2attr.Value, value)

    @property
    def show_drop_button_when(self) -> ShowDropButtonWhen:
        return ShowDropButtonWhen(self.Pr.fetch_attr(forms2attr.ShowDropButtonWhen))

    @show_drop_button_when.setter
    def show_drop_button_when(self, value: ShowDropButtonWhen) -> None:
        self.Pr.set_attr(forms2attr.ShowDropButtonWhen, value)

    @property
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.ComboBox