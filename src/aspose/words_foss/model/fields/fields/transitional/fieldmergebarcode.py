from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.transitional import fieldbarcodeutil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    fieldbarcodeutil = _lazy_import(globals(), 'fieldbarcodeutil', 'aspose.words_foss.model.fields.fields.transitional', 'fieldbarcodeutil')


class FieldMergeBarcode(Field, IFieldCodeTokenInfoProvider, IMergeFieldSurrogate):
    @property
    def add_start_stop_char(self) -> bool:
        return self.field_code_cache.has_switch(fieldbarcodeutil.AddStartStopCharSwitch)

    @add_start_stop_char.setter
    def add_start_stop_char(self, value: bool) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.AddStartStopCharSwitch, value)

    @property
    def background_color(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.BackgroundColorSwitch)

    @background_color.setter
    def background_color(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.BackgroundColorSwitch, value)

    @property
    def barcode_type(self) -> str:
        return self.field_code_cache.get_argument_as_string(fieldbarcodeutil.BarcodeTypeArgumentIndex)

    @barcode_type.setter
    def barcode_type(self, value: str) -> None:
        self.field_code_cache.set_argument(fieldbarcodeutil.BarcodeTypeArgumentIndex, value)

    @property
    def barcode_value(self) -> str:
        return self.field_code_cache.get_argument_as_string(fieldbarcodeutil.BarcodeValueArgumentIndex)

    @barcode_value.setter
    def barcode_value(self, value: str) -> None:
        self.field_code_cache.set_argument(fieldbarcodeutil.BarcodeValueArgumentIndex, value)

    def can_work_as_merge_field(self) -> bool:
        return True

    @property
    def case_code_style(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.CaseCodeStyleSwitch)

    @case_code_style.setter
    def case_code_style(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.CaseCodeStyleSwitch, value)

    @property
    def display_text(self) -> bool:
        return self.field_code_cache.has_switch(fieldbarcodeutil.DisplayTextSwitch)

    @display_text.setter
    def display_text(self, value: bool) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.DisplayTextSwitch, value)

    @property
    def error_correction_level(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.ErrorCorrectionLevelSwitch)

    @error_correction_level.setter
    def error_correction_level(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.ErrorCorrectionLevelSwitch, value)

    @property
    def fix_check_digit(self) -> bool:
        return self.field_code_cache.has_switch(fieldbarcodeutil.FixCheckDigitSwitch)

    @fix_check_digit.setter
    def fix_check_digit(self, value: bool) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.FixCheckDigitSwitch, value)

    @property
    def foreground_color(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.ForegroundColorSwitch)

    @foreground_color.setter
    def foreground_color(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.ForegroundColorSwitch, value)

    def get_merge_field_name(self) -> str:
        return self.barcode_value

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        return fieldbarcodeutil.get_switch_type(switchName)

    def is_merge_value_required(self) -> bool:
        return True

    @property
    def pos_code_style(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.PosCodeStyleSwitch)

    @pos_code_style.setter
    def pos_code_style(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.PosCodeStyleSwitch, value)

    @property
    def scaling_factor(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.ScalingFactorSwitch)

    @scaling_factor.setter
    def scaling_factor(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.ScalingFactorSwitch, value)

    @property
    def symbol_height(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.SymbolHeightSwitch)

    @symbol_height.setter
    def symbol_height(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.SymbolHeightSwitch, value)

    @property
    def symbol_rotation(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(fieldbarcodeutil.SymbolRotationSwitch)

    @symbol_rotation.setter
    def symbol_rotation(self, value: str) -> None:
        self.field_code_cache.set_switch(fieldbarcodeutil.SymbolRotationSwitch, value)