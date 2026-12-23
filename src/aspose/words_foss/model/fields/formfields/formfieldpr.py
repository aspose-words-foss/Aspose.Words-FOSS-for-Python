from __future__ import annotations

from aspose.words_foss.model.formatting.attrcollection import AttrCollection
from aspose.words_foss.model.fields.formfields.formfieldattr import CalcOnExit, CheckBoxChecked, CheckBoxDefault, CheckBoxSizeAuto, CheckBoxSizeHalfPoints, DropDownDefault, DropDownItems, DropDownResult, Enabled, EntryMacro, ExitMacro, HelpText, Name, OwnHelpText, OwnStatusText, StatusText, TextInputDefault, TextInputFormat, TextInputMaxLength, TextInputType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.fields.formfields.dropdownitemcollection import DropDownItemCollection
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DropDownItemCollection = _lazy_import(globals(), 'DropDownItemCollection', 'aspose.words_foss.model.fields.formfields.dropdownitemcollection', 'DropDownItemCollection')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')


class FormFieldPr(AttrCollection):
    MaxNameLength: int = 20
    MaxTextInputDefaultLength: int = 255
    MaxTextInputFormatLength: int = 64
    MaxStatusTextLength: int = 138
    MaxHelpTextLength: int = 255
    MaxMacroNameLength: int = 32
    __defaults: FormFieldPr = None

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = cls.build_defaults()

    @staticmethod
    def build_defaults() -> FormFieldPr:
        defaults = FormFieldPr()

        defaults.add(CalcOnExit, False)
        defaults.add(CheckBoxChecked, False)
        defaults.add(CheckBoxDefault, False)
        defaults.add(CheckBoxSizeHalfPoints, 20)
        defaults.add(CheckBoxSizeAuto, True)
        defaults.add(DropDownDefault, 0)
        defaults.add(DropDownItems, None)
        defaults.add(DropDownResult, 0)
        defaults.add(Enabled, True)
        defaults.add(EntryMacro, "")
        defaults.add(ExitMacro, "")
        defaults.add(HelpText, "")
        defaults.add(OwnHelpText, False)
        defaults.add(Name, "")
        defaults.add(StatusText, "")
        defaults.add(OwnStatusText, False)
        defaults.add(TextInputDefault, "")
        defaults.add(TextInputFormat, "")
        defaults.add(TextInputMaxLength, 0)
        defaults.add(TextInputType, TextFormFieldType.Regular)

        return defaults

    @property
    def calc_on_exit(self) -> bool:
        return self.fetch_attr(CalcOnExit)

    @calc_on_exit.setter
    def calc_on_exit(self, value: bool) -> None:
        self.set_attr(CalcOnExit, value)

    @property
    def check_box_checked(self) -> bool:
        return self.fetch_attr(CheckBoxChecked)

    @check_box_checked.setter
    def check_box_checked(self, value: bool) -> None:
        self.set_attr(CheckBoxChecked, value)

    @property
    def check_box_default(self) -> bool:
        return self.fetch_attr(CheckBoxDefault)

    @check_box_default.setter
    def check_box_default(self, value: bool) -> None:
        self.set_attr(CheckBoxDefault, value)

    @property
    def check_box_size_auto(self) -> bool:
        return self.fetch_attr(CheckBoxSizeAuto)

    @check_box_size_auto.setter
    def check_box_size_auto(self, value: bool) -> None:
        self.set_attr(CheckBoxSizeAuto, value)

    @property
    def check_box_size_half_points(self) -> int:
        return self.fetch_attr(CheckBoxSizeHalfPoints)

    @check_box_size_half_points.setter
    def check_box_size_half_points(self, value: int) -> None:
        self.set_attr(CheckBoxSizeHalfPoints, value)

    @property
    def drop_down_default(self) -> int:
        return self.fetch_attr(DropDownDefault)

    @drop_down_default.setter
    def drop_down_default(self, value: int) -> None:
        self.set_attr(DropDownDefault, value)

    @property
    def drop_down_items(self) -> DropDownItemCollection:
        items = self.fetch_attr(DropDownItems)
        if items is None:
            items = DropDownItemCollection()
            self.set_attr(DropDownItems, items)
        return items

    @property
    def drop_down_result(self) -> int:
        return self.fetch_attr(DropDownResult)

    @drop_down_result.setter
    def drop_down_result(self, value: int) -> None:
        self.set_attr(DropDownResult, value)

    @property
    def enabled(self) -> bool:
        return self.fetch_attr(Enabled)

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self.set_attr(Enabled, value)

    @property
    def entry_macro(self) -> str:
        return self.fetch_attr(EntryMacro)

    @entry_macro.setter
    def entry_macro(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(EntryMacro, FormFieldPr.truncate(value, FormFieldPr.MaxMacroNameLength))

    @property
    def exit_macro(self) -> str:
        return self.fetch_attr(ExitMacro)

    @exit_macro.setter
    def exit_macro(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(ExitMacro, FormFieldPr.truncate(value, FormFieldPr.MaxMacroNameLength))

    def get_defaults(self) -> AttrCollection:
        return FormFieldPr.__defaults

    @property
    def has_check_box_checked(self) -> bool:
        return self.contains(CheckBoxChecked)

    @property
    def has_drop_down_result(self) -> bool:
        return self.contains(DropDownResult)

    @property
    def help_text(self) -> str:
        return self.fetch_attr(HelpText)

    @help_text.setter
    def help_text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(HelpText, FormFieldPr.truncate(value, FormFieldPr.MaxHelpTextLength))

    @property
    def name(self) -> str:
        return self.fetch_attr(Name)

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(Name, FormFieldPr.truncate(value, FormFieldPr.MaxNameLength))

    @property
    def own_help_text(self) -> bool:
        return self.fetch_attr(OwnHelpText)

    @own_help_text.setter
    def own_help_text(self, value: bool) -> None:
        self.set_attr(OwnHelpText, value)

    @property
    def own_status_text(self) -> bool:
        return self.fetch_attr(OwnStatusText)

    @own_status_text.setter
    def own_status_text(self, value: bool) -> None:
        self.set_attr(OwnStatusText, value)

    @property
    def status_text(self) -> str:
        return self.fetch_attr(StatusText)

    @status_text.setter
    def status_text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(StatusText, FormFieldPr.truncate(value, FormFieldPr.MaxStatusTextLength))

    @property
    def text_input_default(self) -> str:
        return self.fetch_attr(TextInputDefault)

    @text_input_default.setter
    def text_input_default(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(TextInputDefault, FormFieldPr.truncate(value, FormFieldPr.MaxTextInputDefaultLength))

    @property
    def text_input_format(self) -> str:
        return self.fetch_attr(TextInputFormat)

    @text_input_format.setter
    def text_input_format(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(TextInputFormat, FormFieldPr.truncate(value, FormFieldPr.MaxTextInputFormatLength))

    @property
    def text_input_max_length(self) -> int:
        return self.fetch_attr(TextInputMaxLength)

    @text_input_max_length.setter
    def text_input_max_length(self, value: int) -> None:
        self.set_attr(TextInputMaxLength, value)

    @property
    def text_input_type(self) -> TextFormFieldType:
        return self.fetch_attr(TextInputType)

    @text_input_type.setter
    def text_input_type(self, value: TextFormFieldType) -> None:
        self.set_attr(TextInputType, value)

    @staticmethod
    def truncate(value: str, maxLength: int) -> str:
        units = value.encode("utf-16-le", "surrogatepass")
        if len(units) // 2 > maxLength:
            return units[: 2 * maxLength].decode("utf-16-le", "surrogatepass")
        return value


FormFieldPr._static_init()