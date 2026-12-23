from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode import DmlPathFillMode
    from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
else:
    DmlPathFillMode = _lazy_import(globals(), 'DmlPathFillMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode', 'DmlPathFillMode')


class DmlPath:
    def __init__(self) -> None:
        self.__fill_mode: DmlPathFillMode = DmlPathFillMode(0)
        self.__height: float = -1.0
        self.__path_parts: list[IDmlPathPart] = []
        self.__stroke: bool = True
        self.__width: float = -1.0
        self.__width_defined: bool = False
        self.__height_defined: bool = False
        self.__extrusion_ok: bool = False

    def add_path_part(self, dmlPathPart: IDmlPathPart) -> None:
        if dmlPathPart is None:
            return
        self.__path_parts.append(dmlPathPart)

    def clone(self) -> DmlPath:
        lhs = copy.copy(self)

        if lhs.__path_parts is not None:
            lhs.__path_parts = []
            for part in self.__path_parts:
                lhs.__path_parts.append(part.clone())

        return lhs

    @property
    def extrusion_ok(self) -> bool:
        return self.__extrusion_ok

    @extrusion_ok.setter
    def extrusion_ok(self, value: bool) -> None:
        self.__extrusion_ok = value

    @property
    def fill_mode(self) -> DmlPathFillMode:
        return self.__fill_mode

    @fill_mode.setter
    def fill_mode(self, value: DmlPathFillMode) -> None:
        self.__fill_mode = value

    @property
    def height(self) -> float:
        return self.__height

    @height.setter
    def height(self, value: float) -> None:
        self.__height = value
        self.__height_defined = True

    @property
    def height_defined(self) -> bool:
        return self.__height_defined

    @property
    def path_parts(self) -> list[IDmlPathPart]:
        return self.__path_parts

    @property
    def stroke(self) -> bool:
        return self.__stroke

    @stroke.setter
    def stroke(self, value: bool) -> None:
        self.__stroke = value

    @property
    def width(self) -> float:
        return self.__width

    @width.setter
    def width(self, value: float) -> None:
        self.__width = value
        self.__width_defined = True

    @property
    def width_defined(self) -> bool:
        return self.__width_defined