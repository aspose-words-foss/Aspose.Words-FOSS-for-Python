from __future__ import annotations
import os
import typing

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.saving.userstreamwrapper import UserStreamWrapper
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    UserStreamWrapper = _lazy_import(globals(), 'UserStreamWrapper', 'aspose.words_foss.model.saving.userstreamwrapper', 'UserStreamWrapper')


class ImageSavingArgs:
    def __init__(self, shape: 'ShapeBase', isImageAvailable: bool, dstFileName: str) -> None:
        self.__image_stream: typing.IO[bytes] = None
        self.__shape: 'ShapeBase' = shape
        self.__is_image_available: bool = isImageAvailable
        self.__image_file_name: str = dstFileName
        self.__keep_image_stream_open: bool = False

    def create_user_stream_wrapper(self) -> UserStreamWrapper:
        return UserStreamWrapper(self.__image_stream, self.__keep_image_stream_open)

    @property
    def current_shape(self) -> 'ShapeBase':
        return self.__shape

    @property
    def document(self) -> 'Document':
        return self.__shape.fetch_document()

    @property
    def has_user_stream(self) -> bool:
        return self.__image_stream is not None

    @property
    def image_file_name(self) -> str:
        return self.__image_file_name

    @image_file_name.setter
    def image_file_name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "ImageFileName")
        if os.path.basename(value) != value:
            raise ArgumentException("ImageFileName must be a file name without path.")
        self.__image_file_name = value

    @property
    def image_stream(self) -> typing.IO[bytes]:
        return self.__image_stream

    @image_stream.setter
    def image_stream(self, value: typing.IO[bytes]) -> None:
        self.__image_stream = value

    @property
    def is_image_available(self) -> bool:
        return self.__is_image_available

    @property
    def keep_image_stream_open(self) -> bool:
        return self.__keep_image_stream_open

    @keep_image_stream_open.setter
    def keep_image_stream_open(self, value: bool) -> None:
        self.__keep_image_stream_open = value


from inspect import getattr_static as _static

ImageSavingArgs.__init__ = _api.keywords(_static(ImageSavingArgs, '__init__'), False, [['shape', 'isImageAvailable', 'dstFileName']])
