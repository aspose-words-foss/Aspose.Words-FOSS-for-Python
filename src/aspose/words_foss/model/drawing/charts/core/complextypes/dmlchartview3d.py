from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource


class DmlChartView3D(DmlExtensionListSource):
    DefaultDepthPercent: int = 100
    DefaultHPercent: int = 100
    DefaultPerspective: int = 30
    DefaultRotX: int = 15
    DefaultRotY: int = 20

    def __init__(self) -> None:
        super().__init__()
        self.__depth_percent: int = DmlChartView3D.DefaultDepthPercent
        self.__h_percent: int = DmlChartView3D.DefaultHPercent
        self.__perspective: int = DmlChartView3D.DefaultPerspective
        self.__rot_x: int = DmlChartView3D.DefaultRotX
        self.__rot_y: int = DmlChartView3D.DefaultRotY
        self.__r_ang_ax: bool = False
        self.__has_rot_y: bool = False

    def clone(self) -> DmlChartView3D:
        lhs = copy.copy(self)
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def depth_percent(self) -> int:
        return self.__depth_percent

    @depth_percent.setter
    def depth_percent(self, value: int) -> None:
        if 20 <= value <= 2000:
            self.__depth_percent = value

    @property
    def h_percent(self) -> int:
        return self.__h_percent

    @h_percent.setter
    def h_percent(self, value: int) -> None:
        if 5 <= value <= 500:
            self.__h_percent = value

    @property
    def has_rot_y(self) -> bool:
        return self.__has_rot_y

    @property
    def perspective(self) -> int:
        return self.__perspective

    @perspective.setter
    def perspective(self, value: int) -> None:
        if 0 <= value <= 100:
            self.__perspective = value

    @property
    def r_ang_ax(self) -> bool:
        return self.__r_ang_ax

    @r_ang_ax.setter
    def r_ang_ax(self, value: bool) -> None:
        self.__r_ang_ax = value

    @property
    def rot_x(self) -> int:
        return self.__rot_x

    @rot_x.setter
    def rot_x(self, value: int) -> None:
        if -90 <= value <= 90:
            self.__rot_x = value

    @property
    def rot_y(self) -> int:
        return self.__rot_y

    @rot_y.setter
    def rot_y(self, value: int) -> None:
        self.__has_rot_y = True
        if 0 <= value <= 360:
            self.__rot_y = value