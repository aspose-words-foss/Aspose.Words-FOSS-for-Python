from __future__ import annotations
import typing

from aspose.foundation.base import debug
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.saving.userstreamwrapper import UserStreamWrapper
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    UserStreamWrapper = _lazy_import(globals(), 'UserStreamWrapper', 'aspose.words_foss.model.saving.userstreamwrapper', 'UserStreamWrapper')

if typing.TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class ResourceSavingArgs:
    def __init__(self, doc: "Document", resourceFileName: str, resourceFileUri: str) -> None:
        self.__resource_stream: typing.IO[bytes] = None
        self.__resource_file_name: str = None
        self.__resource_file_uri: str = None
        self.__has_user_resource_file_uri: bool = False
        self.__keep_resource_stream_open: bool = False
        self.__doc: "Document" = None
        self.__doc = doc
        self.__resource_file_name = resourceFileName
        self.__resource_file_uri = resourceFileUri

    def create_user_stream_wrapper(self) -> UserStreamWrapper:
        return UserStreamWrapper(self.__resource_stream, self.__keep_resource_stream_open)

    @property
    def document(self) -> "Document":
        return self.__doc

    @property
    def has_user_resource_file_uri(self) -> bool:
        return self.__has_user_resource_file_uri

    @property
    def has_user_stream(self) -> bool:
        return self.__resource_stream is not None

    @property
    def keep_resource_stream_open(self) -> bool:
        return self.__keep_resource_stream_open

    @keep_resource_stream_open.setter
    def keep_resource_stream_open(self, value: bool) -> None:
        self.__keep_resource_stream_open = value

    @property
    def resource_file_name(self) -> str:
        return self.__resource_file_name

    @resource_file_name.setter
    def resource_file_name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "ResourceFileName")
        if value[value.rfind("/") + 1:] != value:
            raise ArgumentException("ResourceFileName must be a file name without path.")
        self.__resource_file_name = value

    @property
    def resource_file_uri(self) -> str:
        return self.__resource_file_uri

    @resource_file_uri.setter
    def resource_file_uri(self, value: str) -> None:
        argumentutil.check_has_chars(value, "ResourceFileUri")
        self.__resource_file_uri = value
        self.__has_user_resource_file_uri = True

    @property
    def resource_stream(self) -> typing.IO[bytes]:
        return self.__resource_stream

    @resource_stream.setter
    def resource_stream(self, value: typing.IO[bytes]) -> None:
        self.__resource_stream = value


from inspect import getattr_static as _static

ResourceSavingArgs.__init__ = _api.keywords(_static(ResourceSavingArgs, '__init__'), False, [['doc', 'resourceFileName', 'resourceFileUri']])
