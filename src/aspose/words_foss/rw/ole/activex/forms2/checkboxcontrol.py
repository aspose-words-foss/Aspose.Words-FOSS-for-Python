from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.ole.activex.forms2.morphdatacontrol import MorphDataControl
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.model.drawing.ole import olecontrol
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex import ClsidCacheIndex
    from aspose.words_foss.rw.ole.activex.forms2.types.displaystyle import DisplayStyle
    from aspose.words_foss.rw.ole.activex.forms2.types.fonteffects import FontEffects
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign import ParagraphAlign
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    olecontrol = _lazy_import(globals(), 'olecontrol', 'aspose.words_foss.model.drawing.ole', 'olecontrol')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    ClsidCacheIndex = _lazy_import(globals(), 'ClsidCacheIndex', 'aspose.words_foss.rw.ole.activex.forms2.types.clsidcacheindex', 'ClsidCacheIndex')
    DisplayStyle = _lazy_import(globals(), 'DisplayStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.displaystyle', 'DisplayStyle')
    FontEffects = _lazy_import(globals(), 'FontEffects', 'aspose.words_foss.rw.ole.activex.forms2.types.fonteffects', 'FontEffects')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    ParagraphAlign = _lazy_import(globals(), 'ParagraphAlign', 'aspose.words_foss.rw.ole.activex.forms2.types.paragraphalign', 'ParagraphAlign')


class CheckBoxControl(MorphDataControl):
    @overload
    def __init__(self, name: str, /) -> None: ...
    @overload
    def __init__(self, name: str, caption: str, checkedState: NullableBool, /) -> None: ...
    def __init__(self, name: str, caption: str = ..., checkedState: NullableBool = ..., /) -> None:
        super().__init__(name)
        self.__default_size: OleSize = OleSize.from_points(108, 18)
        self.display_style = DisplayStyle.CheckBox
        self.size = self.__default_size
        if caption is not ...:
            self.caption = caption
            self.checked_internal = checkedState

    @property
    def checked(self) -> bool:
        return oleutil.to_nullable_bool(self.value) == NullableBool.True_

    @checked.setter
    def checked(self, value: bool) -> None:
        self.value = oleutil.to_string(NullableBool.True_ if value else NullableBool.False_)

    @property
    def checked_internal(self) -> NullableBool:
        return oleutil.to_nullable_bool(self.value)

    @checked_internal.setter
    def checked_internal(self, value: NullableBool) -> None:
        self.value = oleutil.to_string(value)

    @property
    def clsid_cache_index(self) -> ClsidCacheIndex:
        return ClsidCacheIndex.CheckBox

    @property
    def clsid_virtual(self) -> str:
        return olecontrol.OleControl._check_box_control_clsid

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
    def type_(self) -> Forms2OleControlType:
        return Forms2OleControlType.CheckBox

    type = type_


from inspect import getattr_static as _static

CheckBoxControl.__init__ = _api.keywords(_static(CheckBoxControl, '__init__'), False, [['name'], ['name', 'caption', 'checkedState']])
