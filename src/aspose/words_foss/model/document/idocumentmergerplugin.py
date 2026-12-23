import typing
from abc import ABC, abstractmethod

from aspose.words_foss.model.loading.loadoptions import LoadOptions


class IDocumentMergerPlugin(ABC):

    @abstractmethod
    def merge(self, outputStream: typing.IO[bytes], inputStreams: list[typing.IO[bytes]], loadOptions: list[LoadOptions]) -> None:
        raise NotImplementedError