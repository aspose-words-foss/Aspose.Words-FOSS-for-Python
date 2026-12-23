from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.userstreamwrapper import UserStreamWrapper
else:
    UserStreamWrapper = _lazy_import(globals(), 'UserStreamWrapper', 'aspose.words_foss.model.saving.userstreamwrapper', 'UserStreamWrapper')


class PageSavingArgs:
    def __init__(self) -> None:
        self.__page_stream: typing.IO[bytes] = None
        self.__page_file_name: str = None
        self.__page_index: int = 0
        self.__keep_page_stream_open: bool = False

    def create_user_stream_wrapper(self) -> UserStreamWrapper:
        return UserStreamWrapper(self.__page_stream, self.__keep_page_stream_open)

    @property
    def has_user_stream(self) -> bool:
        return self.__page_stream is not None

    @property
    def keep_page_stream_open(self) -> bool:
        return self.__keep_page_stream_open

    @keep_page_stream_open.setter
    def keep_page_stream_open(self, value: bool) -> None:
        self.__keep_page_stream_open = value

    @property
    def page_file_name(self) -> str:
        return self.__page_file_name

    @page_file_name.setter
    def page_file_name(self, value: str) -> None:
        self.__page_file_name = value

    @property
    def page_index(self) -> int:
        return self.__page_index

    @property
    def page_stream(self) -> typing.IO[bytes]:
        return self.__page_stream

    @page_stream.setter
    def page_stream(self, value: typing.IO[bytes]) -> None:
        self.__page_stream = value

    def set_page_index(self, pageIndex: int) -> None:
        self.__page_index = pageIndex