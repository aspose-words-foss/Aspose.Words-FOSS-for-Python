from __future__ import annotations
import typing
from abc import ABC, abstractmethod

from aspose.words_foss.model.loading.loadoptions import LoadOptions
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.saveoptions import SaveOptions


class IDocumentConverterPlugin(ABC):
    @abstractmethod
    def convert(self, inputStream: typing.IO[bytes], loadOptions: LoadOptions, outputStream: typing.IO[bytes], saveOptions: SaveOptions) -> None:
        raise NotImplementedError

    @abstractmethod
    def convert_to_images(self, inputStream: typing.IO[bytes], loadOptions: LoadOptions, saveOptions: SaveOptions) -> list[typing.IO[bytes]]:
        raise NotImplementedError