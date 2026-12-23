from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.linksandreferences.ifieldincludepicturecode import IFieldIncludePictureCode
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldincludepictureupdater import FieldIncludePictureUpdater
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
else:
    FieldIncludePictureUpdater = _lazy_import(globals(), 'FieldIncludePictureUpdater', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldincludepictureupdater', 'FieldIncludePictureUpdater')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldIncludePicture(Field, IFieldCodeTokenInfoProvider, IFieldIncludePictureCode):
    __source_full_name_argument_index: int = 0
    __graphic_filter_switch: str = "\\c"
    __is_linked_switch: str = "\\d"
    __resize_horizontally_switch: str = "\\x"
    __resize_vertically_switch: str = "\\y"

    def before_unlink(self) -> None:
        node_range = self.get_field_result_range()
        for node in node_range:
            if isinstance(node, Shape):
                node.image_data.source_full_name = ""

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__graphic_filter_switch:
            return FieldSwitchType.HasArgument
        if switchName in (
            self.__is_linked_switch,
            self.__resize_horizontally_switch,
            self.__resize_vertically_switch,
        ):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def graphic_filter(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__graphic_filter_switch)

    @graphic_filter.setter
    def graphic_filter(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__graphic_filter_switch, value)

    @property
    def is_linked(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_linked_switch)

    @is_linked.setter
    def is_linked(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_linked_switch, value)

    @property
    def resize_horizontally(self) -> bool:
        return self.field_code_cache.has_switch(self.__resize_horizontally_switch)

    @resize_horizontally.setter
    def resize_horizontally(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__resize_horizontally_switch, value)

    @property
    def resize_vertically(self) -> bool:
        return self.field_code_cache.has_switch(self.__resize_vertically_switch)

    @resize_vertically.setter
    def resize_vertically(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__resize_vertically_switch, value)

    @property
    def source_full_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__source_full_name_argument_index)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__source_full_name_argument_index, value)

    def update_core(self) -> FieldUpdateAction:
        return FieldIncludePictureUpdater.update(self)