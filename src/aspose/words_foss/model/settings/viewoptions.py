from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.viewtype import ViewType
    from aspose.words_foss.model.settings.zoomtype import ZoomType
else:
    ViewType = _lazy_import(globals(), 'ViewType', 'aspose.words_foss.model.settings.viewtype', 'ViewType')
    ZoomType = _lazy_import(globals(), 'ZoomType', 'aspose.words_foss.model.settings.zoomtype', 'ZoomType')


class ViewOptions:
    def __init__(self) -> None:
        self.__view_type: ViewType = ViewType.Normal
        self.__zoom_percent: int = 100
        self.__zoom_type: ZoomType = ZoomType.None_
        self.__do_not_display_page_boundaries: bool = False
        self.__display_background_shape: bool = False
        self.__forms_design: bool = False

    def clone(self) -> ViewOptions:
        return copy.copy(self)

    @property
    def display_background_shape(self) -> bool:
        return self.__display_background_shape

    @display_background_shape.setter
    def display_background_shape(self, value: bool) -> None:
        self.__display_background_shape = value

    @property
    def do_not_display_page_boundaries(self) -> bool:
        return self.__do_not_display_page_boundaries

    @do_not_display_page_boundaries.setter
    def do_not_display_page_boundaries(self, value: bool) -> None:
        self.__do_not_display_page_boundaries = value

    @property
    def forms_design(self) -> bool:
        return self.__forms_design

    @forms_design.setter
    def forms_design(self, value: bool) -> None:
        self.__forms_design = value

    @property
    def view_type(self) -> ViewType:
        return self.__view_type

    @view_type.setter
    def view_type(self, value: ViewType) -> None:
        self.__view_type = value

    @property
    def zoom_percent(self) -> int:
        return self.__zoom_percent

    @zoom_percent.setter
    def zoom_percent(self, value: int) -> None:
        self.__zoom_percent = value

    @property
    def zoom_type(self) -> ZoomType:
        return self.__zoom_type

    @zoom_type.setter
    def zoom_type(self, value: ZoomType) -> None:
        self.__zoom_type = value