from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class SuspendMappedCustomXmlUpdateDocument:
    def __init__(self, document: DocumentBase) -> None:
        self.__document: DocumentBase = document
        self.__document.suspend_mapped_custom_xml_update()

    def close(self) -> None:
        self.dispose()

    def dispose(self) -> None:
        self.__document.resume_mapped_custom_xml_update()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
