from typing import overload

from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class RtfLoadOptions(LoadOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, loadOptions: LoadOptions = ..., /) -> None:
        if loadOptions is ...:
            super().__init__()
        else:
            super().__init__(loadOptions)
        self.__recognize_utf_8_text: bool = False

    def clone(self) -> LoadOptions:
        return RtfLoadOptions(self)

    @property
    def recognize_utf_8_text(self) -> bool:
        return self.__recognize_utf_8_text

    @recognize_utf_8_text.setter
    def recognize_utf_8_text(self, value: bool) -> None:
        self.__recognize_utf_8_text = value

    recognize_utf8_text = recognize_utf_8_text


from inspect import getattr_static as _static

RtfLoadOptions.__init__ = _api.keywords(_static(RtfLoadOptions, '__init__'), False, [[], ['loadOptions']])
