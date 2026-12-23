from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.rw.ole.activex.forms2.types.backstyle import BackStyle
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole.forms2olecontroltype import Forms2OleControlType
    from aspose.words_foss.rw.ole.activex.forms2.types.oleposition import OlePosition
    from aspose.words_foss.rw.ole.activex.forms2.types.olesize import OleSize
    from aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits import VariousPropertiesBits
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    BackStyle = _lazy_import(globals(), 'BackStyle', 'aspose.words_foss.rw.ole.activex.forms2.types.backstyle', 'BackStyle')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Forms2OleControlType = _lazy_import(globals(), 'Forms2OleControlType', 'aspose.words_foss.model.drawing.ole.forms2olecontroltype', 'Forms2OleControlType')
    OlePosition = _lazy_import(globals(), 'OlePosition', 'aspose.words_foss.rw.ole.activex.forms2.types.oleposition', 'OlePosition')
    OleSize = _lazy_import(globals(), 'OleSize', 'aspose.words_foss.rw.ole.activex.forms2.types.olesize', 'OleSize')
    VariousPropertiesBits = _lazy_import(globals(), 'VariousPropertiesBits', 'aspose.words_foss.rw.ole.activex.forms2.types.variouspropertiesbits', 'VariousPropertiesBits')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl


class Forms2OleControl_partial_part_1:
    @property
    def back_style(self) -> BackStyle:
        if self.get_variable_properties_bits_field(VariousPropertiesBits.BackStyle):
            return BackStyle.Opaque
        return BackStyle.Transparent

    @back_style.setter
    def back_style(self, value: BackStyle) -> None:
        self.set_variable_properties_bits_field(
            VariousPropertiesBits.BackStyle, value == BackStyle.Opaque
        )

    @property
    def caption_alignment_left(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.Alignment)

    @caption_alignment_left.setter
    def caption_alignment_left(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.Alignment, value)

    @staticmethod
    def clsid_to_type(clsid: str) -> Forms2OleControlType:
        from aspose.words_foss.model.drawing.ole.olecontrol import OleControl

        key = clsid.lower()
        if key == OleControl._option_button_control_clsid:
            return Forms2OleControlType.OptionButton
        if key == OleControl._label_control_clsid:
            return Forms2OleControlType.Label
        if key == OleControl._text_box_control_clsid:
            return Forms2OleControlType.Textbox
        if key == OleControl._check_box_control_clsid:
            return Forms2OleControlType.CheckBox
        if key == OleControl._toggle_button_control_clsid:
            return Forms2OleControlType.ToggleButton
        if key == OleControl._spin_button_control_clsid:
            return Forms2OleControlType.SpinButton
        if key == OleControl._combo_box_control_clsid:
            return Forms2OleControlType.ComboBox
        if key == OleControl._frame_control_clsid:
            return Forms2OleControlType.Frame
        if key == OleControl._multi_page_control_clsid:
            return Forms2OleControlType.MultiPage
        if key == OleControl._command_button_control_clsid:
            return Forms2OleControlType.CommandButton
        if key == OleControl._image_control_clsid:
            return Forms2OleControlType.Image
        if key == OleControl._scroll_bar_control_clsid:
            return Forms2OleControlType.ScrollBar
        if key == OleControl._tab_strip_control_clsid:
            return Forms2OleControlType.TabStrip
        if key == OleControl._list_box_control_clsid:
            return Forms2OleControlType.ListBox
        if key == OleControl._form_control_clsid:
            return Forms2OleControlType.Form
        raise InvalidOperationException(f"Unexpected CLSID: {clsid}")

    @staticmethod
    def create(type: Forms2OleControlType, name: str) -> Forms2OleControl:
        if type == Forms2OleControlType.OptionButton:
            from aspose.words_foss.rw.ole.activex.forms2.optionbuttoncontrol import OptionButtonControl

            return OptionButtonControl(name)
        if type == Forms2OleControlType.Label:
            from aspose.words_foss.rw.ole.activex.forms2.labelcontrol import LabelControl

            return LabelControl(name)
        if type == Forms2OleControlType.Textbox:
            from aspose.words_foss.rw.ole.activex.forms2.textboxcontrol import TextBoxControl

            return TextBoxControl(name)
        if type == Forms2OleControlType.CheckBox:
            from aspose.words_foss.rw.ole.activex.forms2.checkboxcontrol import CheckBoxControl

            return CheckBoxControl(name)
        if type == Forms2OleControlType.ToggleButton:
            from aspose.words_foss.rw.ole.activex.forms2.togglebuttoncontrol import ToggleButtonControl

            return ToggleButtonControl(name)
        if type == Forms2OleControlType.SpinButton:
            from aspose.words_foss.rw.ole.activex.forms2.spinbuttoncontrol import SpinButtonControl

            return SpinButtonControl(name)
        if type == Forms2OleControlType.ComboBox:
            from aspose.words_foss.rw.ole.activex.forms2.comboboxcontrol import ComboBoxControl

            return ComboBoxControl(name)
        if type == Forms2OleControlType.Frame:
            from aspose.words_foss.rw.ole.activex.forms2.framecontrol import FrameControl

            return FrameControl(name)
        if type == Forms2OleControlType.MultiPage:
            from aspose.words_foss.rw.ole.activex.forms2.multipagecontrol import MultiPageControl

            return MultiPageControl(name)
        if type == Forms2OleControlType.CommandButton:
            from aspose.words_foss.rw.ole.activex.forms2.commandbuttoncontrol import CommandButtonControl

            return CommandButtonControl(name)
        if type == Forms2OleControlType.Image:
            from aspose.words_foss.rw.ole.activex.forms2.imagecontrol import ImageControl

            return ImageControl(name)
        if type == Forms2OleControlType.ScrollBar:
            from aspose.words_foss.rw.ole.activex.forms2.scrollbarcontrol import ScrollBarControl

            return ScrollBarControl(name)
        if type == Forms2OleControlType.TabStrip:
            from aspose.words_foss.rw.ole.activex.forms2.tabstripcontrol import TabStripControl

            return TabStripControl(name)
        if type == Forms2OleControlType.ListBox:
            from aspose.words_foss.rw.ole.activex.forms2.listboxcontrol import ListBoxControl

            return ListBoxControl(name)
        if type == Forms2OleControlType.Form:
            from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl

            return FormControl(name)
        raise InvalidOperationException(f"Unexpected Forms2OleControl type: {type.name}")

    @property
    def enabled(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.Enabled)

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.Enabled, value)

    @overload
    @staticmethod
    def get_prog_id(clsid: str, /) -> str: ...

    @overload
    @staticmethod
    def get_prog_id(type: Forms2OleControlType, /) -> str: ...

    @staticmethod
    def get_prog_id(clsid: str | Forms2OleControlType, /) -> str:
        if isinstance(clsid, str):
            clsid = Forms2OleControl_partial_part_1.clsid_to_type(clsid)
        return f"Forms.{oleutil.to_string(clsid)}.1"

    def get_variable_properties_bits_field(self, bits: VariousPropertiesBits) -> bool:
        return (self.various_properties_bits & bits) != 0

    @property
    def height(self) -> float:
        return round(convertutilcore.himetric_to_point(self.size.height), 2)

    @height.setter
    def height(self, value: float) -> None:
        self.size = OleSize(self.size.width, convertutilcore.point_to_himetric_int(value))

    @property
    def left(self) -> float:
        return round(convertutilcore.himetric_to_point(self.site_position.left), 2)

    @left.setter
    def left(self, value: float) -> None:
        self.site_position = OlePosition(
            self.site_position.top, convertutilcore.point_to_himetric_int(value)
        )

    @property
    def locked(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.Locked)

    @locked.setter
    def locked(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.Locked, value)

    @property
    def multiline(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.MultiLine)

    @multiline.setter
    def multiline(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.MultiLine, value)

    @property
    def prog_id(self) -> str:
        return self.get_prog_id(self.type_)

    @property
    def selection_margin(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.SelectionMargin)

    @selection_margin.setter
    def selection_margin(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.SelectionMargin, value)

    def set_variable_properties_bits_field(self, bits: VariousPropertiesBits, value: bool) -> None:
        if value:
            self.various_properties_bits = self.various_properties_bits | bits
        else:
            self.various_properties_bits = self.various_properties_bits & ~bits

    @property
    def top(self) -> float:
        return round(convertutilcore.himetric_to_point(self.site_position.top), 2)

    @top.setter
    def top(self, value: float) -> None:
        self.site_position = OlePosition(
            convertutilcore.point_to_himetric_int(value), self.site_position.left
        )

    @property
    def type_(self) -> Forms2OleControlType:
        raise NotImplementedError

    @property
    def user_type(self) -> str:
        return f"Microsoft Forms 2.0 {oleutil.to_string(self.type_)}"

    @property
    def width(self) -> float:
        return round(convertutilcore.himetric_to_point(self.size.width), 2)

    @width.setter
    def width(self, value: float) -> None:
        self.size = OleSize(convertutilcore.point_to_himetric_int(value), self.size.height)

    @property
    def word_wrap(self) -> bool:
        return self.get_variable_properties_bits_field(VariousPropertiesBits.WordWrap)

    @word_wrap.setter
    def word_wrap(self, value: bool) -> None:
        self.set_variable_properties_bits_field(VariousPropertiesBits.WordWrap, value)