from __future__ import annotations

import typing
from typing import TYPE_CHECKING

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.saving.userstreamwrapper import UserStreamWrapper
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    UserStreamWrapper = _lazy_import(globals(), 'UserStreamWrapper', 'aspose.words_foss.model.saving.userstreamwrapper', 'UserStreamWrapper')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class DocumentPartSavingArgs:
    def __init__(self, document: Document, fileName: str) -> None:
        self.__document_part_stream: typing.IO[bytes] = None
        self.__document: Document = document
        self.__document_part_file_name: str = fileName
        self.__keep_document_part_stream_open: bool = False

    def create_user_stream_wrapper(self) -> UserStreamWrapper:
        return UserStreamWrapper(self.__document_part_stream, self.__keep_document_part_stream_open)

    @property
    def document(self) -> Document:
        return self.__document

    @property
    def document_part_file_name(self) -> str:
        return self.__document_part_file_name

    @document_part_file_name.setter
    def document_part_file_name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "DocumentPartFileName")
        if value.rsplit("/", 1)[-1] != value:
            raise ArgumentException("DocumentPartFileName must be a file name without path.")
        self.__document_part_file_name = value

    @property
    def document_part_stream(self) -> typing.IO[bytes]:
        return self.__document_part_stream

    @document_part_stream.setter
    def document_part_stream(self, value: typing.IO[bytes]) -> None:
        self.__document_part_stream = value

    @property
    def has_user_stream(self) -> bool:
        return self.__document_part_stream is not None

    @property
    def keep_document_part_stream_open(self) -> bool:
        return self.__keep_document_part_stream_open

    @keep_document_part_stream_open.setter
    def keep_document_part_stream_open(self, value: bool) -> None:
        self.__keep_document_part_stream_open = value


from inspect import getattr_static as _static

DocumentPartSavingArgs.__init__ = _api.keywords(_static(DocumentPartSavingArgs, '__init__'), False, [['document', 'fileName']])
