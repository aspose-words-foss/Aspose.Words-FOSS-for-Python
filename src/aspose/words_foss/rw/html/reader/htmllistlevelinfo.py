from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.rw.html.htmllist.htmllistitemmarker import HtmlListItemMarker
else:
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')


class HtmlListLevelInfo:
    def __init__(self, listLevelNumber: int, isImplicit: bool) -> None:
        self.__current_list_level = None
        self.__default_list_item_marker = None
        self.__is_implicit = False
        self.__is_none_list_style = False
        self.__list_item_count = 0
        self.__list_item_marker = None
        self.__list_level_number = 0
        self.__list_template = None
        self.__start_value = 0

        self.__list_level_number = listLevelNumber
        self.__is_implicit = isImplicit

        self.__start_value = 1
        self.__list_template = ListTemplate.BulletDefault

    @property
    def current_list_level(self) -> ListLevel:
        return self.__current_list_level

    @current_list_level.setter
    def current_list_level(self, value: ListLevel) -> None:
        self.__current_list_level = value

    @property
    def default_list_item_marker(self) -> HtmlListItemMarker:
        return self.__default_list_item_marker

    @default_list_item_marker.setter
    def default_list_item_marker(self, value: HtmlListItemMarker) -> None:
        self.__default_list_item_marker = value

    @property
    def is_implicit(self) -> bool:
        return self.__is_implicit

    @property
    def is_none_list_style(self) -> bool:
        return self.__is_none_list_style

    @is_none_list_style.setter
    def is_none_list_style(self, value: bool) -> None:
        self.__is_none_list_style = value

    @property
    def list_item_count(self) -> int:
        return self.__list_item_count

    @list_item_count.setter
    def list_item_count(self, value: int) -> None:
        self.__list_item_count = value

    @property
    def list_item_marker(self) -> HtmlListItemMarker:
        return self.__list_item_marker

    @list_item_marker.setter
    def list_item_marker(self, value: HtmlListItemMarker) -> None:
        self.__list_item_marker = value

    @property
    def list_level_number(self) -> int:
        return self.__list_level_number

    @list_level_number.setter
    def list_level_number(self, value: int) -> None:
        self.__list_level_number = value

    @property
    def list_level_number_value(self) -> int:
        return self.__start_value + self.__list_item_count - 1

    @property
    def list_template(self) -> ListTemplate:
        return self.__list_template

    @list_template.setter
    def list_template(self, value: ListTemplate) -> None:
        self.__list_template = value

    @property
    def start_value(self) -> int:
        return self.__start_value

    @start_value.setter
    def start_value(self, value: int) -> None:
        self.__start_value = value