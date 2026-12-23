from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class DocxDocumentWriterBase_partial_part_5:
    def get_next_annotation_id(self) -> int:
        annotation_id = self._DocxDocumentWriterBase__annotation_id
        self._DocxDocumentWriterBase__annotation_id = annotation_id + 1
        return annotation_id

    def id_to_annotation_id(self, objectId: int) -> int:
        annotation_id = self._DocxDocumentWriterBase__id_to_annotation_id[objectId]
        if not IntToIntDictionary.is_null_substitute(annotation_id):
            return annotation_id

        annotation_id = self.get_next_annotation_id()
        self._DocxDocumentWriterBase__id_to_annotation_id[objectId] = annotation_id
        return annotation_id

    @property
    def is_inside_field_code(self) -> bool:
        return self._DocxDocumentWriterBase__fields_writer.is_inside_field_code

    @property
    def need_reset_field_start_context(self) -> bool:
        content_type = self._DocxDocumentWriterBase__builder.part.content_type
        return (content_type == docxcontenttype.Comments
                or content_type == docxcontenttype.Header
                or content_type == docxcontenttype.Footer)

    def pop_builder(self) -> None:
        if self.need_reset_field_start_context:
            self._DocxDocumentWriterBase__fields_writer.pop_field_start_counter()

        builder_stack = self._DocxDocumentWriterBase__builder_stack
        if len(builder_stack) == 0:
            raise InvalidOperationException("Stack empty.")
        self._DocxDocumentWriterBase__builder = builder_stack.pop()

    def push_builder(self, builder: DocxBuilder) -> None:
        self._DocxDocumentWriterBase__builder_stack.append(self._DocxDocumentWriterBase__builder)
        self._DocxDocumentWriterBase__builder = builder

        # WORDSNET-21997, 21998. Remember current count of field beginnings and start new counting.
        if self.need_reset_field_start_context:
            self._DocxDocumentWriterBase__fields_writer.push_field_start_counter()