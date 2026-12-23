from __future__ import annotations
import typing

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.userstreamwrapper import UserStreamWrapper
else:
    UserStreamWrapper = _lazy_import(globals(), 'UserStreamWrapper', 'aspose.words_foss.model.saving.userstreamwrapper', 'UserStreamWrapper')


class CssSavingArgs:
    def __init__(self, document: Document) -> None:
        self.__css_stream: typing.IO[bytes] = None
        self.__document: Document = None
        self.__keep_css_stream_open: bool = False
        self.__is_export_needed: bool = True
        self.__document = document

    def create_user_stream_wrapper(self) -> UserStreamWrapper:
        return UserStreamWrapper(self.__css_stream, self.__keep_css_stream_open)

    @property
    def css_stream(self) -> typing.IO[bytes]:
        return self.__css_stream

    @css_stream.setter
    def css_stream(self, value: typing.IO[bytes]) -> None:
        self.__css_stream = value

    @property
    def document(self) -> Document:
        return self.__document

    @property
    def has_user_stream(self) -> bool:
        return self.__css_stream is not None

    @property
    def is_export_needed(self) -> bool:
        return self.__is_export_needed

    @is_export_needed.setter
    def is_export_needed(self, value: bool) -> None:
        self.__is_export_needed = value

    @property
    def keep_css_stream_open(self) -> bool:
        return self.__keep_css_stream_open

    @keep_css_stream_open.setter
    def keep_css_stream_open(self, value: bool) -> None:
        self.__keep_css_stream_open = value