from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.webextensions.enums.webextensionbindingtype import WebExtensionBindingType
else:
    WebExtensionBindingType = _lazy_import(globals(), 'WebExtensionBindingType', 'aspose.words_foss.model.webextensions.enums.webextensionbindingtype', 'WebExtensionBindingType')


class WebExtensionBinding:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, id: str, bindingType: WebExtensionBindingType, appRef: str, /) -> None: ...

    def __init__(self, id: str = ..., bindingType: WebExtensionBindingType = ..., appRef: str = ..., /) -> None:
        if id is ...:
            self.__id = None
            self.__binding_type = WebExtensionBindingType(0)
            self.__app_ref = None
        else:
            self.__id = id
            self.__app_ref = appRef
            self.__binding_type = bindingType

    @property
    def app_ref(self) -> str:
        return self.__app_ref

    @app_ref.setter
    def app_ref(self, value: str) -> None:
        self.__app_ref = value

    @property
    def binding_type(self) -> WebExtensionBindingType:
        return self.__binding_type

    @binding_type.setter
    def binding_type(self, value: WebExtensionBindingType) -> None:
        self.__binding_type = value

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value


from inspect import getattr_static as _static

WebExtensionBinding.__init__ = _api.keywords(_static(WebExtensionBinding, '__init__'), False, [[], ['id', 'bindingType', 'appRef']])
