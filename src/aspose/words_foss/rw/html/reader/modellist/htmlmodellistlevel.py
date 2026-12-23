from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    HtmlModelListLevelType = _lazy_import(globals(), 'HtmlModelListLevelType', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype', 'HtmlModelListLevelType')


class HtmlModelListLevel:
    def __init__(self, listLevel: ListLevel) -> None:
        self.__list_level_type: HtmlModelListLevelType = HtmlModelListLevelType(0)
        self.__list_item_count: int = 0
        self.__list_level = None
        self.__is_list_level_type_set = False
        self.__is_number_format_set = False
        self.__is_number_style_set = False
        self.__is_number_value_set = False
        self.__is_picture_bullet_id_set = False
        self.list_level = listLevel

    def add_list_item(self) -> None:
        self.__list_item_count += 1

    def delete_all_list_items(self) -> None:
        self.__list_item_count = 0

    @property
    def has_list_items(self) -> bool:
        return self.__list_item_count > 0

    @property
    def is_list_level_type_set(self) -> bool:
        return self.__is_list_level_type_set

    @is_list_level_type_set.setter
    def is_list_level_type_set(self, value: bool) -> None:
        self.__is_list_level_type_set = value

    @property
    def is_number_format_set(self) -> bool:
        return self.__is_number_format_set

    @is_number_format_set.setter
    def is_number_format_set(self, value: bool) -> None:
        self.__is_number_format_set = value

    @property
    def is_number_style_set(self) -> bool:
        return self.__is_number_style_set

    @is_number_style_set.setter
    def is_number_style_set(self, value: bool) -> None:
        self.__is_number_style_set = value

    @property
    def is_number_value_set(self) -> bool:
        return self.__is_number_value_set

    @is_number_value_set.setter
    def is_number_value_set(self, value: bool) -> None:
        self.__is_number_value_set = value

    @property
    def is_picture_bullet_id_set(self) -> bool:
        return self.__is_picture_bullet_id_set

    @is_picture_bullet_id_set.setter
    def is_picture_bullet_id_set(self, value: bool) -> None:
        self.__is_picture_bullet_id_set = value

    @property
    def list_level(self) -> ListLevel:
        return self.__list_level

    @list_level.setter
    def list_level(self, value: ListLevel) -> None:
        self.__list_level = value

    @property
    def list_level_type(self) -> HtmlModelListLevelType:
        return self.__list_level_type

    @list_level_type.setter
    def list_level_type(self, value: HtmlModelListLevelType) -> None:
        self.__list_level_type = value
        self.is_list_level_type_set = True

    @property
    def number_format(self) -> str:
        return self.list_level.number_format

    @number_format.setter
    def number_format(self, value: str) -> None:
        self.list_level.set_number_format_safe(value)
        self.is_number_format_set = True

    @property
    def number_style(self) -> NumberStyle:
        return self.list_level.number_style

    @number_style.setter
    def number_style(self, value: NumberStyle) -> None:
        self.list_level.number_style = value
        self.is_number_style_set = True

    @property
    def number_value(self) -> int:
        return self.list_level.start_at + self.__list_item_count - 1

    @number_value.setter
    def number_value(self, value: int) -> None:
        # WORDSNET-20444 Ignore "start at" values that are not accepted by MS Word. This is what MS Word does when
        # it loads HTML.
        start_at_value = value - self.__list_item_count + 1
        if self.list_level.is_start_at_valid(start_at_value):
            self.list_level.start_at = start_at_value
            self.is_number_value_set = True

    @property
    def picture_bullet_id(self) -> int:
        return self.list_level.picture_bullet_id

    @picture_bullet_id.setter
    def picture_bullet_id(self, value: int) -> None:
        self.list_level.picture_bullet_id = value
        self.is_picture_bullet_id_set = True