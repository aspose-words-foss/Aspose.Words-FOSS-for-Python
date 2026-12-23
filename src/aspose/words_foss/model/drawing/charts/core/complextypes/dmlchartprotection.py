from __future__ import annotations

import copy


class DmlChartProtection:
    def __init__(self) -> None:
        self.__chart_object: bool = False
        self.__data: bool = False
        self.__formatting: bool = False
        self.__selection: bool = False
        self.__user_interface: bool = False

    @property
    def chart_object(self) -> bool:
        return self.__chart_object

    @chart_object.setter
    def chart_object(self, value: bool) -> None:
        self.__chart_object = value

    def clone(self) -> DmlChartProtection:
        return copy.copy(self)

    @property
    def data(self) -> bool:
        return self.__data

    @data.setter
    def data(self, value: bool) -> None:
        self.__data = value

    @property
    def formatting(self) -> bool:
        return self.__formatting

    @formatting.setter
    def formatting(self, value: bool) -> None:
        self.__formatting = value

    @property
    def has_protection(self) -> bool:
        return self.chart_object or self.data or self.formatting or self.selection or self.user_interface

    @property
    def selection(self) -> bool:
        return self.__selection

    @selection.setter
    def selection(self, value: bool) -> None:
        self.__selection = value

    @property
    def user_interface(self) -> bool:
        return self.__user_interface

    @user_interface.setter
    def user_interface(self, value: bool) -> None:
        self.__user_interface = value