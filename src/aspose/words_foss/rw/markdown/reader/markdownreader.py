from __future__ import annotations
import typing

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.idocumentreader import IDocumentReader
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StreamReader
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo
    from aspose.words_foss.model.progress.loadingprogressprocessor import LoadingProgressProcessor
    from aspose.words_foss.rw.markdown.markdowndocument import MarkdownDocument
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext
    from aspose.words_foss.rw.txt.reader.txtreader import TxtReader
else:
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    LoadingProgressProcessor = _lazy_import(globals(), 'LoadingProgressProcessor', 'aspose.words_foss.model.progress.loadingprogressprocessor', 'LoadingProgressProcessor')
    MarkdownDocument = _lazy_import(globals(), 'MarkdownDocument', 'aspose.words_foss.rw.markdown.markdowndocument', 'MarkdownDocument')
    MarkdownLoadOptions = _lazy_import(globals(), 'MarkdownLoadOptions', 'aspose.words_foss.model.loading.markdownloadoptions', 'MarkdownLoadOptions')
    MarkdownReaderContext = _lazy_import(globals(), 'MarkdownReaderContext', 'aspose.words_foss.rw.markdown.reader.markdownreadercontext', 'MarkdownReaderContext')
    TxtReader = _lazy_import(globals(), 'TxtReader', 'aspose.words_foss.rw.txt.reader.txtreader', 'TxtReader')


class MarkdownReader(IDocumentReader):
    def __init__(self, stream: typing.IO[bytes], loadOptions: LoadOptions, fileFormatInfo: FileFormatInfo, document: Document) -> None:

        encoding = TxtReader.get_encoding(loadOptions, fileFormatInfo)
        self.__stream_reader: StreamReader = StreamReader(stream, encoding)

        load_options = loadOptions if isinstance(loadOptions, MarkdownLoadOptions) else None
        if load_options is None:
            load_options = MarkdownLoadOptions(loadOptions)
        self.__load_options: MarkdownLoadOptions = load_options

        self.__context: MarkdownReaderContext = MarkdownReaderContext(document)
        self.__document: Document = document

    def decrypt(self) -> typing.IO[bytes]:
        return None

    @property
    def is_encrypted(self) -> bool:
        return False

    def read(self) -> None:
        markdown_document = MarkdownDocument(self.__load_options)
        progress_processor = LoadingProgressProcessor(self.__document, self.__load_options)

        markdown_document.read(self.__stream_reader, progress_processor)
        markdown_document.write(self.__context)