from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.geometries.dmladjusthandle import DmlAdjustHandle
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlconnectionsite import DmlConnectionSite
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguides import DmlGuides
    from aspose.words_foss.model.drawing.core.dml.path.dmlpath import DmlPath
    from aspose.words_foss.model.drawing.core.dml.geometries.dmltextboxrect import DmlTextBoxRect
    from dotnet.drawing import RectangleF
else:
    DmlGuides = _lazy_import(globals(), 'DmlGuides', 'aspose.words_foss.model.drawing.core.dml.guides.dmlguides', 'DmlGuides')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')


class DmlGeometry:
    def __init__(self) -> None:
        self.__paths: list[DmlPath] = []
        self.__guides: DmlGuides = DmlGuides()
        self.__connection_sites: list[DmlConnectionSite] = []
        self.__name: str = None
        self.__txbx_rect: DmlTextBoxRect = None
        self.__adjust_handles: list[DmlAdjustHandle] = []

    def add_path(self, path: DmlPath) -> None:
        if path is None:
            return
        self.__paths.append(path)

    @property
    def adjust_handles(self) -> list[DmlAdjustHandle]:
        return self.__adjust_handles

    def clone(self) -> DmlGeometry:
        lhs = copy.copy(self)
        lhs.__guides = self.__guides.clone()
        if lhs.__paths is not None:
            lhs.__paths = [path.clone() for path in self.__paths]
        if self.__connection_sites is not None:
            lhs.__connection_sites = [site.clone() for site in self.__connection_sites]
        if self.__adjust_handles is not None:
            lhs.__adjust_handles = [adjust_handle.clone() for adjust_handle in self.__adjust_handles]
        if self.__txbx_rect is not None:
            lhs.__txbx_rect = self.__txbx_rect.clone()
        return lhs

    @property
    def connection_sites(self) -> list[DmlConnectionSite]:
        return self.__connection_sites

    @connection_sites.setter
    def connection_sites(self, value: list[DmlConnectionSite]) -> None:
        self.__connection_sites = value

    @property
    def dml_textbox_rect(self) -> DmlTextBoxRect:
        return self.__txbx_rect

    @dml_textbox_rect.setter
    def dml_textbox_rect(self, value: DmlTextBoxRect) -> None:
        self.__txbx_rect = value

    @property
    def guides(self) -> DmlGuides:
        return self.__guides

    @property
    def paths(self) -> list[DmlPath]:
        return self.__paths

    @property
    def preset_name(self) -> str:
        if self.__name is None:
            return ""
        return self.__name

    @preset_name.setter
    def preset_name(self, value: str) -> None:
        self.__name = value

    @property
    def textbox_rect(self) -> RectangleF:
        if self.__txbx_rect is None:
            return RectangleF.empty
        return self.__txbx_rect.get_rectangle(
            self.__guides,
            self.preset_name.upper() == "UPARROW")