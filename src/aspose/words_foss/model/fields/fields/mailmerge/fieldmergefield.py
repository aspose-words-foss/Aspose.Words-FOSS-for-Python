from __future__ import annotations

import re
from enum import IntEnum
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.transitional import fieldbarcodeutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate import IMergeFieldSurrogate
    from aspose.words_foss.model.fields.fields.mailmerge.mergefieldimagedimension import MergeFieldImageDimension
else:
    fieldbarcodeutil = _lazy_import(globals(), 'fieldbarcodeutil', 'aspose.words_foss.model.fields.fields.transitional', 'fieldbarcodeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldCode = _lazy_import(globals(), 'FieldCode', 'aspose.words_foss.model.fields.fieldcode.fieldcode', 'FieldCode')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    IMergeFieldSurrogate = _lazy_import(globals(), 'IMergeFieldSurrogate', 'aspose.words_foss.model.fields.fields.mailmerge.imergefieldsurrogate', 'IMergeFieldSurrogate')
    MergeFieldImageDimension = _lazy_import(globals(), 'MergeFieldImageDimension', 'aspose.words_foss.model.fields.fields.mailmerge.mergefieldimagedimension', 'MergeFieldImageDimension')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefieldparambag import FieldMergeFieldParamBag
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction


class FieldMergeField(Field, IFieldCodeTokenInfoProvider):
    class MergeFieldType(IntEnum):
        Common = 0
        Image = 1
        Barcode = 2
        RegionStart = 3
        RegionEnd = 4

        @classmethod
        def _missing_(cls, value):
            if isinstance(value, int) and not isinstance(value, bool):
                obj = int.__new__(cls, value)
                obj._name_ = str(value)
                obj._value_ = value
                return obj
            return None

    __image_size_group_index: int = 3
    __image_width_value_group_index: int = 4
    __image_width_unit_group_index: int = 5
    __image_height_value_group_index: int = 6
    __image_height_unit_group_index: int = 7
    __image_size_regex: re.Pattern[str] = re.compile(
        r"\Aimage(\s*\(\s*(((.+?)\s*(pt|%|)\s*;\s*(.+?)\s*(pt|%|))|.*?)\s*\)\s*)??\Z",
        re.IGNORECASE,
    )
    __name_prefix_separators: list[str] = [':', '_']
    __field_name_argument_index: int = 0
    __text_before_switch: str = "\\b"
    __text_after_switch: str = "\\f"
    __is_mapped_switch: str = "\\m"
    __is_vertical_formatting_switch: str = "\\v"

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isSurrogate: bool, /) -> None: ...
    def __init__(self, isSurrogate: bool = ..., /) -> None:
        self.__merge_field_type: FieldMergeField.MergeFieldType = FieldMergeField.MergeFieldType.Common
        self.__image_width: MergeFieldImageDimension = None
        self.__image_height: MergeFieldImageDimension = None
        self.__prefix: str = None
        self.__field_name_no_prefix: str = None
        super().__init__()
        self.__is_surrogate: bool = False if isSurrogate is ... else isSurrogate

    @staticmethod
    def contains_name_prefix_separator(value: str) -> bool:
        for ch in value:
            if ch in FieldMergeField.__name_prefix_separators:
                return True
        return False

    @staticmethod
    def create_from_surrogate(surrogate: IMergeFieldSurrogate) -> FieldMergeField:
        field = FieldMergeField(True)
        field.initialize(surrogate.start, surrogate.separator, surrogate.end)
        field.field_name_no_prefix = surrogate.get_merge_field_name()

        if field.get_field_type_from_code() == FieldType.FieldMergeBarcode:
            field.__merge_field_type = FieldMergeField.MergeFieldType.Barcode

        return field

    def end_update(self) -> None:
        # WORDSNET-11981 Implement MERGEBARCODE
        if self.get_field_type_from_code() == FieldType.FieldMergeBarcode:
            fieldbarcodeutil.replace_merge_barcode(self)

        super().end_update()

    @property
    def field_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldMergeField.__field_name_argument_index)

    @field_name.setter
    def field_name(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldMergeField.__field_name_argument_index, value)

    @property
    def field_name_no_prefix(self) -> str:
        return self.__field_name_no_prefix

    @field_name_no_prefix.setter
    def field_name_no_prefix(self, value: str) -> None:
        self.__field_name_no_prefix = value

    @staticmethod
    def get_image_dimension_copy(source: MergeFieldImageDimension) -> MergeFieldImageDimension:
        return MergeFieldImageDimension() if source is None else source.clone()

    def get_image_height_copy(self) -> MergeFieldImageDimension:
        return FieldMergeField.get_image_dimension_copy(self.__image_height)

    def get_image_width_copy(self) -> MergeFieldImageDimension:
        return FieldMergeField.get_image_dimension_copy(self.__image_width)

    @staticmethod
    def get_merge_field_name(prefix: str, fieldName: str) -> str:
        if prefix is None or prefix == "":
            return fieldName
        return prefix + ":" + ("" if fieldName is None else fieldName)

    @staticmethod
    def get_merge_field_surrogate(field: Field) -> IMergeFieldSurrogate:
        if isinstance(field, IMergeFieldSurrogate) and field.can_work_as_merge_field():
            return field

        return None

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if (switchName == FieldMergeField.__is_mapped_switch
                or switchName == FieldMergeField.__is_vertical_formatting_switch):
            return FieldSwitchType.Flag
        if (switchName == FieldMergeField.__text_before_switch
                or switchName == FieldMergeField.__text_after_switch):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    def initialize(self, start: FieldStart, separator: FieldSeparator, end: FieldEnd) -> None:
        super().initialize(start, separator, end)
        self.parse_field_code()

    @property
    def is_image_field(self) -> bool:
        return self.__merge_field_type == FieldMergeField.MergeFieldType.Image

    @property
    def is_mapped(self) -> bool:
        return self.field_code_cache.has_switch(FieldMergeField.__is_mapped_switch)

    @is_mapped.setter
    def is_mapped(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldMergeField.__is_mapped_switch, value)

    @property
    def is_region_end_mark(self) -> bool:
        return self.__merge_field_type == FieldMergeField.MergeFieldType.RegionEnd

    @property
    def is_region_start_mark(self) -> bool:
        return self.__merge_field_type == FieldMergeField.MergeFieldType.RegionStart

    @property
    def is_vertical_formatting(self) -> bool:
        return self.field_code_cache.has_switch(FieldMergeField.__is_vertical_formatting_switch)

    @is_vertical_formatting.setter
    def is_vertical_formatting(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldMergeField.__is_vertical_formatting_switch, value)

    @overload
    def parse_field_code(self) -> None: ...
    @overload
    def parse_field_code(self, fieldCode: FieldCode, /) -> None: ...
    def parse_field_code(self, fieldCode: FieldCode = ..., /) -> None:
        if fieldCode is ...:
            super().parse_field_code()

            # Only parse the code if the field is a real merge field, not based on a surrogate.
            if not self.__is_surrogate:
                self.parse_field_code(self.field_code_cache)
            return

        result = FieldMergeField.parse_field_code_to_param_bag(fieldCode)
        if result is not None:
            self.prefix = result.prefix
            self.field_name_no_prefix = result.field_name
            self.__merge_field_type = result.merge_field_type
            self.__image_width = result.image_width
            self.__image_height = result.image_height

    @overload
    @staticmethod
    def parse_field_code_to_param_bag(fieldCode: FieldCode, /) -> FieldMergeFieldParamBag: ...
    @overload
    @staticmethod
    def parse_field_code_to_param_bag(fieldCode: str, /) -> FieldMergeFieldParamBag: ...
    @staticmethod
    def parse_field_code_to_param_bag(fieldCode: FieldCode | str, /) -> FieldMergeFieldParamBag:
        if isinstance(fieldCode, str):
            return FieldMergeField.parse_field_code_to_param_bag(FieldCode(fieldCode, FieldMergeField()))

        from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefieldparambag import FieldMergeFieldParamBag

        full_field_name = fieldCode.get_argument_as_string(0)
        if full_field_name is None:
            return None

        # Fill related member variables as for a common MERGEFIELD.
        result = FieldMergeFieldParamBag()
        result.prefix = ""
        result.field_name = full_field_name
        result.merge_field_type = FieldMergeField.MergeFieldType.Common
        result.image_width = None
        result.image_height = None

        # Try to find a prefix separator. If it is not found, the field is surely common, simply return.
        prefix_separator_index = -1
        for i, ch in enumerate(full_field_name):
            if ch in FieldMergeField.__name_prefix_separators:
                prefix_separator_index = i
                break
        if prefix_separator_index == -1:
            return result

        # The field is suspected to have a special meaning, get its prefix for further analysis.
        prefix = full_field_name[:prefix_separator_index]

        if FieldMergeField.process_possible_image_field(prefix, result):
            result.merge_field_type = FieldMergeField.MergeFieldType.Image
        else:
            # The field is common, simply return.
            return result

        # The field is not common, set related member variables.
        result.prefix = prefix
        result.field_name = full_field_name[prefix_separator_index + 1:]
        return result

    @property
    def prefix(self) -> str:
        return self.__prefix

    @prefix.setter
    def prefix(self, value: str) -> None:
        self.__prefix = value

    @staticmethod
    def process_possible_image_field(prefix: str, param: FieldMergeFieldParamBag) -> bool:
        m = FieldMergeField.__image_size_regex.search(prefix)
        if m is None:
            return False

        if not stringutil.has_chars(m.group(FieldMergeField.__image_size_group_index) or ""):
            return True

        image_width = MergeFieldImageDimension.try_parse(
            m.group(FieldMergeField.__image_width_value_group_index) or "",
            m.group(FieldMergeField.__image_width_unit_group_index) or "")
        if image_width is None:
            return True

        image_height = MergeFieldImageDimension.try_parse(
            m.group(FieldMergeField.__image_height_value_group_index) or "",
            m.group(FieldMergeField.__image_height_unit_group_index) or "")
        if image_height is None:
            return True

        # Set image dimensions only if they are both successfully parsed.
        # Otherwise, the original image size is to be used.
        param.image_width = image_width
        param.image_height = image_height

        return True

    @property
    def text_after(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldMergeField.__text_after_switch)

    @text_after.setter
    def text_after(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldMergeField.__text_after_switch, value)

    @property
    def text_before(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldMergeField.__text_before_switch)

    @text_before.setter
    def text_before(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldMergeField.__text_before_switch, value)

    @property
    def type_(self) -> FieldType:
        return FieldType.FieldMergeField

    def update_core(self) -> FieldUpdateAction:
        # The update was launched directly. Simply set the result to the field name enclosed into
        # French double quotes as Word does.
        text_before = self.text_before
        field_name = self.field_code_cache.get_argument_as_string(0)
        text_after = self.text_after
        result = (
            ("" if text_before is None else text_before)
            + "«"
            + ("" if field_name is None else field_name)
            + "»"
            + ("" if text_after is None else text_after)
        )

        return FieldUpdateActionApplyResult(self, result, False)

    type = type_


from inspect import getattr_static as _static

FieldMergeField.__init__ = _api.keywords(_static(FieldMergeField, '__init__'), False, [[], ['isSurrogate']])
