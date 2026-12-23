from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions import Exception


class ProcessExecutionResult:
    def __init__(self, output: str, successful: bool, errors: str, exception: Exception) -> None:
        self.__output: str = output
        self.__successful: bool = successful
        self.__errors: str = errors
        self.__exception: Exception = exception

    @property
    def errors(self) -> str:
        return self.__errors

    @property
    def exception(self) -> Exception:
        return self.__exception

    @property
    def output(self) -> str:
        return self.__output

    @property
    def successful(self) -> bool:
        return self.__successful