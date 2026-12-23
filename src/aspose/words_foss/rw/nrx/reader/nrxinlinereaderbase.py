from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.text.runpr import RunPr


class NrxInlineReaderBase:
    @overload
    def read_child(self, reader: "NrxDocumentReaderBase", /) -> None: ...
    @overload
    def read_child(self, reader: "NrxDocumentReaderBase", runPr: "RunPr", /) -> None: ...
    def read_child(self, reader: "NrxDocumentReaderBase", runPr: "RunPr" = ..., /) -> None:
        if runPr is ...:
            self.read_child(reader, None)
            return
        raise NotImplementedError

    @overload
    def read_children(self, reader: "NrxDocumentReaderBase", runPr: "RunPr", /) -> None: ...
    @overload
    def read_children(self, reader: "NrxDocumentReaderBase", /) -> None: ...
    def read_children(self, reader: "NrxDocumentReaderBase", runPr: "RunPr" = ..., /) -> None:
        if runPr is ...:
            self.read_children(reader, None)
            return
        raise NotImplementedError