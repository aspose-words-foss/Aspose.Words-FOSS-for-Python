from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.reader.htmllistreader import HtmlListReader
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
else:
    HtmlListReader = _lazy_import(globals(), 'HtmlListReader', 'aspose.words_foss.rw.html.reader.htmllistreader', 'HtmlListReader')


class HtmlListReaderManager:
    def __init__(self) -> None:
        self.__list_readers: list[HtmlListReader] = []
        self.open_new_context()

    def close_context(self) -> None:

        self.__list_readers.pop()

    def create_list_reader(self, builder: DocumentBuilder, documentFormatter: DocumentFormatter, htmlResourceLoader: HtmlResourceLoader, baseUri: str, defaultWholeListLeftIndent: float, adjustMarkerPositions: bool) -> None:

        new_list_reader = HtmlListReader(
            builder,
            documentFormatter,
            htmlResourceLoader,
            baseUri,
            defaultWholeListLeftIndent,
            adjustMarkerPositions,
        )

        self.__list_readers.pop()
        self.__list_readers.append(new_list_reader)

    @property
    def current_list_reader(self) -> HtmlListReader:

        return self.__list_readers[-1]

    def open_new_context(self) -> None:
        # A new context starts with no list reader.
        # We'll create one just before we start processing a list.
        self.__list_readers.append(None)