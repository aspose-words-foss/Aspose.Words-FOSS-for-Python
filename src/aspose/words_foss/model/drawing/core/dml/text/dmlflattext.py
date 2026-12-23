from __future__ import annotations

import copy


class DmlFlatText:
    def __init__(self) -> None:
        self.__z_coordinate: float = 0.0

    def clone(self) -> DmlFlatText:
        return copy.copy(self)

    @property
    def z_coordinate(self) -> float:
        return self.__z_coordinate

    @z_coordinate.setter
    def z_coordinate(self, value: float) -> None:
        self.__z_coordinate = value