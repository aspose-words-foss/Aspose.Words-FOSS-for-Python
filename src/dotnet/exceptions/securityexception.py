from __future__ import annotations

from dotnet.exceptions.systemexception import SystemException
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.exceptions.exception import Exception

_DEFAULT_MESSAGE = "Security error."


class SecurityException(SystemException, PermissionError):

    dotnet_name = "System.Security.SecurityException"
    _HRESULT = -2146233078

    def __init__(
        self,
        message: str | None = None,
        innerOrType: Exception | Type | None = None,
        state: str | None = None,
    ) -> None:
        inner_exception: Exception | None = None
        permission_type: Type | None = None
        if isinstance(innerOrType, BaseException):
            inner_exception = innerOrType
        elif innerOrType is not None:
            permission_type = innerOrType
        text = _DEFAULT_MESSAGE if message is None else message
        super().__init__(text, inner_exception)
        self._demanded = None
        self._deny_set_instance = None
        self._failed_assembly_info = None
        self._granted_set = None
        self._method = None
        self._permission_state = state
        self._permission_type = permission_type
        self._permit_only_set_instance = None
        self._refused_set = None
        self._url = None

    @property
    def demanded(self) -> object:
        return self._demanded

    @property
    def deny_set_instance(self) -> object:
        return self._deny_set_instance

    @property
    def failed_assembly_info(self) -> AssemblyName:
        return self._failed_assembly_info

    @property
    def granted_set(self) -> str:
        return self._granted_set

    @property
    def method(self) -> MethodInfo:
        return self._method

    @property
    def permission_state(self) -> str:
        return self._permission_state

    @property
    def permission_type(self) -> Type:
        return self._permission_type

    @property
    def permit_only_set_instance(self) -> object:
        return self._permit_only_set_instance

    @property
    def refused_set(self) -> str:
        return self._refused_set

    @property
    def url(self) -> str:
        return self._url

    def to_string(self) -> str:
        full_name = self._full_type_name()
        text = f"{full_name}: {self.message}"
        if self.inner_exception is not None:
            inner = self.inner_exception
            inner_text = inner.to_string() if hasattr(inner, "to_string") else str(inner)
            text = f"{text}\n ---> {inner_text}\n   --- End of inner exception stack trace ---"
        return text
