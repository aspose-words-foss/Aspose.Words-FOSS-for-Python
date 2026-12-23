from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    BookmarkEnd = _lazy_import(globals(), 'BookmarkEnd', 'aspose.words_foss.model.bookmarks.bookmarkend', 'BookmarkEnd')
    BookmarkStart = _lazy_import(globals(), 'BookmarkStart', 'aspose.words_foss.model.bookmarks.bookmarkstart', 'BookmarkStart')
    NrxAnnotation = _lazy_import(globals(), 'NrxAnnotation', 'aspose.words_foss.rw.nrx.reader.nrxannotation', 'NrxAnnotation')


def read_end(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader

    annotation = NrxAnnotation(xml_reader)
    if not annotation.has_id:
        return

    name = dictionaryextension.get_value_or_null(reader.id_to_bookmark_name, annotation.id)
    # If name is None then the BookmarkStart node for this BookmarkEnd node is missing.
    if name is not None:
        bookmark_end = BookmarkEnd(reader.document, name)
        bookmark_end.displaced_by = annotation.displaced_by
        reader.add_cross_structure_annotation(bookmark_end)

        # WORDSNET-4063 RK There are two bookmarks with the same id in this file.
        # MS Word reads it okay so should we. We now remove the id-to-name mapping once
        # bookmark end was found, it will allow the second bookmark to be processed okay.
        reader.id_to_bookmark_name.pop(annotation.id, None)


def read_start(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader

    annotation = NrxAnnotation(xml_reader)
    if not annotation.has_id:
        return

    # RK Changed this to set instead of add so bookmarks with duplicate IDs do not cause exceptions.
    reader.id_to_bookmark_name[annotation.id] = annotation.name
    bookmark_start = BookmarkStart(reader.document, annotation.name)
    bookmark_start.displaced_by = annotation.displaced_by

    if annotation.col_first >= 0 and annotation.col_last >= 0:
        bookmark_start.first_column = annotation.col_first
        bookmark_start.last_column = annotation.col_last

    reader.add_cross_structure_annotation(bookmark_start)