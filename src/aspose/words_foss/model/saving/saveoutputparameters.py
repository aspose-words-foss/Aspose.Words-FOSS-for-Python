from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class SaveOutputParameters:
    def __init__(self, contentType: str) -> None:
        self.__content_type: str
        self.set_content_type(contentType)

    @property
    def content_type(self) -> str:
        return self.__content_type

    def set_content_type(self, contentType: str) -> None:
        argumentutil.check_has_chars(contentType, "contentType")
        self.__content_type = contentType


from inspect import getattr_static as _static

SaveOutputParameters.__init__ = _api.keywords(_static(SaveOutputParameters, '__init__'), False, [['contentType']])
