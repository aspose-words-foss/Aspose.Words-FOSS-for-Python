from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield import FieldMergeField
    from aspose.words_foss.model.fields.fields.mailmerge.mergefieldimagedimension import MergeFieldImageDimension
else:
    FieldMergeField = _lazy_import(globals(), 'FieldMergeField', 'aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield', 'FieldMergeField')


class FieldMergeFieldParamBag:
    def __init__(self) -> None:
        self.__prefix = None
        self.__field_name = None
        self.__merge_field_type = FieldMergeField.MergeFieldType(0)
        self.__image_width = None
        self.__image_height = None

    @property
    def field_name(self) -> str:
        return self.__field_name

    @field_name.setter
    def field_name(self, value: str) -> None:
        self.__field_name = value

    @property
    def field_name_with_prefix(self) -> str:
        return FieldMergeField.get_merge_field_name(self.prefix, self.field_name)

    @property
    def image_height(self) -> MergeFieldImageDimension:
        return self.__image_height

    @image_height.setter
    def image_height(self, value: MergeFieldImageDimension) -> None:
        self.__image_height = value

    @property
    def image_width(self) -> MergeFieldImageDimension:
        return self.__image_width

    @image_width.setter
    def image_width(self, value: MergeFieldImageDimension) -> None:
        self.__image_width = value

    @property
    def merge_field_type(self) -> FieldMergeField.MergeFieldType:
        return self.__merge_field_type

    @merge_field_type.setter
    def merge_field_type(self, value: FieldMergeField.MergeFieldType) -> None:
        self.__merge_field_type = value

    @property
    def prefix(self) -> str:
        return self.__prefix

    @prefix.setter
    def prefix(self, value: str) -> None:
        self.__prefix = value