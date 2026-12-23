import typing
from abc import ABC, abstractmethod

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.loading.loadoptions import LoadOptions


class IDocumentReaderPlugin(ABC):
    @abstractmethod
    def read(self, src: typing.IO[bytes], loadOptions: LoadOptions, document: Document) -> None:
        raise NotImplementedError