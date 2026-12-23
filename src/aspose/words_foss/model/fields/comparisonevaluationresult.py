from typing import overload
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class ComparisonEvaluationResult:
    @overload
    def __init__(self, result: bool, /) -> None: ...
    @overload
    def __init__(self, errorMessage: str, /) -> None: ...
    def __init__(self, result: bool | str, /) -> None:
        if isinstance(result, bool):
            self.__result = result
            self.__error_message = None
        else:
            self.__result = False
            self.__error_message = result

    @property
    def error_message(self) -> str:
        return self.__error_message

    @property
    def result(self) -> bool:
        return self.__result


from inspect import getattr_static as _static

ComparisonEvaluationResult.__init__ = _api.keywords(_static(ComparisonEvaluationResult, '__init__'), False, [['result'], ['errorMessage']])
