from __future__ import annotations

import builtins
import traceback


class Exception(builtins.Exception):

    dotnet_name = "System.Exception"
    _HRESULT = -2146233088

    def __init__(self, message: str | None = None, innerException: Exception | None = None) -> None:
        if message is None:
            message = self._default_message()
        self._message = message
        self._inner_exception = innerException
        self._data: dict = {}
        self._hresult = self._HRESULT
        self._help_link: str | None = None
        self._source: str | None = None
        super().__init__(message)
        if innerException is not None:
            self.__cause__ = innerException

    def _full_type_name(self) -> str:
        name = type(self).__dict__.get("dotnet_name")
        if name is not None:
            return name
        return f"{type(self).__module__}.{type(self).__qualname__}"

    def _default_message(self) -> str:
        return f"Exception of type '{self._full_type_name()}' was thrown."

    @property
    def data(self) -> IDictionary:
        return self._data

    @property
    def h_result(self) -> int:
        return self._hresult

    @h_result.setter
    def h_result(self, value: int) -> None:
        self._hresult = value

    @property
    def help_link(self) -> str:
        return self._help_link

    @help_link.setter
    def help_link(self, value: str) -> None:
        self._help_link = value

    @property
    def inner_exception(self) -> Exception:
        return self._inner_exception

    @property
    def message(self) -> str:
        return self._message

    @property
    def source(self) -> str:
        return self._source

    @source.setter
    def source(self, value: str) -> None:
        self._source = value

    @property
    def stack_trace(self) -> str:
        if self.__traceback__ is None:
            return None
        return "".join(traceback.format_tb(self.__traceback__))

    @property
    def target_site(self) -> MethodBase:
        raise NotImplementedError(
            "System.Exception.TargetSite needs a CLR MethodBase from reflection; "
            "Python has no equivalent, inspect __traceback__ frames instead"
        )

    def get_base_exception(self) -> Exception:
        back = self
        inner = self._inner_exception
        while inner is not None:
            back = inner
            inner = inner.inner_exception
        return back

    def to_string(self) -> str:
        full_name = self._full_type_name()
        message = self._message
        text = f"{full_name}: {message}" if message else full_name
        if self._inner_exception is not None:
            inner = self._inner_exception
            inner_text = inner.to_string() if hasattr(inner, "to_string") else str(inner)
            text = text + "\n ---> " + inner_text + "\n   --- End of inner exception stack trace ---"
        return text
