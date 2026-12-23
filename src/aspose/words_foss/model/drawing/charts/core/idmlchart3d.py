from abc import abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.charts.core.idmlchart2d import IDmlChart2D

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis


class IDmlChart3D(IDmlChart2D):
    @property
    @abstractmethod
    def ax_id_z(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def ax_z(self) -> "ChartAxis":
        raise NotImplementedError