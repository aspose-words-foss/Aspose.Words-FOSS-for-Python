from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.document.idocumentfragmentwriter import IDocumentFragmentWriter
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.rw.txt.writer.txtdocumentfragmentwriter import TxtDocumentFragmentWriter
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    SaveOptions = _lazy_import(globals(), 'SaveOptions', 'aspose.words_foss.model.saving.saveoptions', 'SaveOptions')
    TxtDocumentFragmentWriter = _lazy_import(globals(), 'TxtDocumentFragmentWriter', 'aspose.words_foss.rw.txt.writer.txtdocumentfragmentwriter', 'TxtDocumentFragmentWriter')


@overload
def create_fragment_writer(saveFormat: SaveFormat, /) -> IDocumentFragmentWriter: ...
@overload
def create_fragment_writer(saveOptions: SaveOptions, /) -> IDocumentFragmentWriter: ...
def create_fragment_writer(saveFormat: SaveFormat | SaveOptions, /) -> IDocumentFragmentWriter:
    if isinstance(saveFormat, SaveOptions):
        save_format = saveFormat.save_format
        if save_format == SaveFormat.Html:
            raise NotSupportedException("FOSS: saving to the HTML file format is not supported in the Aspose.Words FOSS version.")
        if save_format == SaveFormat.Text:
            return TxtDocumentFragmentWriter(saveFormat)
        raise InvalidOperationException(
            "Exporting fragments of a document in this format is not supported.")
    if saveFormat == SaveFormat.Html:
        raise NotSupportedException("FOSS: saving to the HTML file format is not supported in the Aspose.Words FOSS version.")
    if saveFormat == SaveFormat.Text:
        return TxtDocumentFragmentWriter()
    raise InvalidOperationException(
        "Exporting fragments of a document in this format is not supported.")
