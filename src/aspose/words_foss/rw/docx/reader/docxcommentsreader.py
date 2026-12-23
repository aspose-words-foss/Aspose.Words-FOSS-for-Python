from __future__ import annotations
import datetime

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nrx import docxdopenum
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CommentRangeEnd = _lazy_import(globals(), 'CommentRangeEnd', 'aspose.words_foss.model.text.commentrangeend', 'CommentRangeEnd')
    CommentRangeStart = _lazy_import(globals(), 'CommentRangeStart', 'aspose.words_foss.model.text.commentrangestart', 'CommentRangeStart')
    NrxAnnotation = _lazy_import(globals(), 'NrxAnnotation', 'aspose.words_foss.rw.nrx.reader.nrxannotation', 'NrxAnnotation')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


def read(reader: "DocxDocumentReaderBase") -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.comments)
    if xml_reader is None:
        return

    while xml_reader.read_child("comments"):
        if xml_reader.local_name == "comment":
            annotation = NrxAnnotation(xml_reader)

            comment = Comment(reader.document, RunPr())
            # When reading, we use the annotation id from the document for the model.
            comment.id_internal = annotation.id
            comment.author = annotation.author
            comment.initial = annotation.initials

            if annotation.date != datetime.datetime.min:
                # WORDSNET-21481 MS Word (and AW) writes comment local time without conversion to UTC
                # on saving a document. So, on reading, we need to set Local kind of the date.
                comment.local_date_time = annotation.date

            from aspose.words_foss.rw.docx.reader import docxreaderfactory

            docxreaderfactory.story_reader().read(reader, comment)

            reader.add_comment(comment)
        else:
            xml_reader.ignore_element()

    reader.restore_part_reader()


def read_comment_range_end(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader
    id_ = xml_reader.read_id()
    if not stringutil.has_chars(id_):
        return

    comment_range_end = CommentRangeEnd(reader.document, formatterpal.xml_to_int(id_))
    comment_range_end.displaced_by = read_displaced_by_custom_xml_attribute(xml_reader)

    reader.add_cross_structure_annotation(comment_range_end)


def read_comment_range_start(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader
    # We use the annotation id from the document as a comment id for the model.
    id_ = xml_reader.read_id()
    if not stringutil.has_chars(id_):
        return

    comment_range_start = CommentRangeStart(reader.document, formatterpal.xml_to_int(id_))
    comment_range_start.displaced_by = read_displaced_by_custom_xml_attribute(xml_reader)

    reader.add_cross_structure_annotation(comment_range_start)


def read_displaced_by_custom_xml_attribute(xmlReader: NrxXmlReader) -> DisplacedByType:
    value = xmlReader.read_attribute("displacedByCustomXml", None)
    return docxdopenum.docx_to_displaced_by_type(value)