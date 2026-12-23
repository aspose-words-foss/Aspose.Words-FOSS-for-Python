from typing import Any, overload

from dotnet.exceptions import Exception
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class IncorrectPasswordException(Exception):
    dotnet_name = "Aspose.Words.IncorrectPasswordException"
    @overload
    def __init__(self, message: str, /) -> None: ...

    @overload
    def __init__(self, info: Any, context: Any, /) -> None: ...

    def __init__(self, message: str | Any, context: Any = ..., /) -> None:
        if context is ...:
            super().__init__(message)
        else:
            super().__init__()


from inspect import getattr_static as _static

IncorrectPasswordException.__init__ = _api.keywords(_static(IncorrectPasswordException, '__init__'), False, [['message'], ['info', 'context']])
