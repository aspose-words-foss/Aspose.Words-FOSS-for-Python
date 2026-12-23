from typing import overload
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class WebExtensionProperty:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, name: str, value: str, /) -> None: ...
    def __init__(self, name: str = ..., value: str = ..., /) -> None:
        self.__name = None
        self.__value = None
        if name is not ...:
            self.__name = name
        if value is not ...:
            self.__value = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value


from inspect import getattr_static as _static

WebExtensionProperty.__init__ = _api.keywords(_static(WebExtensionProperty, '__init__'), False, [[], ['name', 'value']])
