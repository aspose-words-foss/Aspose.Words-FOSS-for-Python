from __future__ import annotations
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.text.comment import Comment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    OleObject = _lazy_import(globals(), 'OleObject', 'aspose.words_foss.model.drawing.ole.core.oleobject', 'OleObject')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


class DocxDocumentReaderBase_partial_part_3:
    def add_comment(self, comment: Comment) -> None:
        # WORDSNET-12268 Mimic MS Word behavior and ignore next comment with the same ID.
        if not self._DocxDocumentReaderBase__id_to_comment.contains_key(comment.id):
            # We add comments to a dictionary, not to the document tree straight away.
            self._DocxDocumentReaderBase__id_to_comment.add(comment.id, comment)

    def create_and_push_part_reader(self, xml: str, namespaceMap: dict[str, str]) -> DocxXmlReader:
        # Expected that current reader can not be "null".

        reader = DocxXmlReader(self._DocxDocumentReaderBase__xml_reader.part, self.compliance_info, xml, namespaceMap)
        return self.push_part_reader(reader)

    def fetch_part_by_name(self, name: str) -> OpcPackagePart:
        return self._DocxDocumentReaderBase__package.fetch_part_by_name(name)

    def get_comment_by_id(self, id: int) -> Comment:
        return self._DocxDocumentReaderBase__id_to_comment[id]

    def get_embedded_object(self, id: str) -> IEmbeddedObject:
        ole_part = self.get_relationship_target_part(id)
        # WORDSNET-Defect 1581. We should check the presence of OLE object data before preceding.
        if ole_part is None:
            return None

        # WORDSNET-15758 System.InvalidCastException is thrown while loading DOC file.
        # One OLE package may be referred more than once in document. Need to reset position.
        ole_part.stream.seek(0)

        if FileSystem.is_structured_storage(ole_part.stream):
            # This is an embedded OLE object.
            fs = FileSystem(ole_part.stream)
            return OleObject(fs.root)
        else:
            # This must be an embedded OOXML package.
            return OoxmlObject(ole_part.stream, ole_part.content_type, ole_part.name)

    def get_part_by_name(self, name: str) -> OpcPackagePart:
        return self._DocxDocumentReaderBase__package.get_part_by_name(name)

    def get_part_by_relationship_type(self, parentPart: OpcPackagePart, relType: str) -> OpcPackagePart:
        return self._DocxDocumentReaderBase__package.get_part_by_relationship_type(parentPart, relType)

    def get_relationship_target(self, relId: str) -> str:
        return self._DocxDocumentReaderBase__xml_reader.part.get_relationship_target(relId)

    def get_relationship_target_part(self, relId: str) -> OpcPackagePart:
        part_name = self.get_relationship_target(relId)
        return (
            self._DocxDocumentReaderBase__package.get_part_by_name(part_name)
            if stringutil.has_chars(part_name)
            else None
        )

    @property
    def is_custom_xml_tag(self) -> bool:
        raise InvalidOperationException("Not expected to call this.")

    @property
    def is_docx(self) -> bool:
        return True

    def is_external_image(self, src: str) -> bool:
        rel = self._DocxDocumentReaderBase__xml_reader.part.rels.get_by_id(src)

        # WORDSNET-23938 Resilience for missing relationship part.
        return (rel is None) or rel.is_external

    def is_external_package(self, src: str) -> bool:
        rel = self._DocxDocumentReaderBase__xml_reader.part.rels.get_by_id(src)
        return rel.is_external

    @property
    def is_smart_tag(self) -> bool:
        raise InvalidOperationException("Not expected to call this.")

    def push_part_reader(self, reader: DocxXmlReader) -> DocxXmlReader:
        self._DocxDocumentReaderBase__xml_reader_stack.append(self._DocxDocumentReaderBase__xml_reader)
        self._DocxDocumentReaderBase__xml_reader = reader
        return self._DocxDocumentReaderBase__xml_reader

    def read_bin_data(self) -> None:
        # Do nothing. This is applicable for WordML implementation only.
        pass

    def restore_part_reader(self) -> DocxXmlReader:
        stack = self._DocxDocumentReaderBase__xml_reader_stack
        self._DocxDocumentReaderBase__xml_reader = stack.pop() if len(stack) > 0 else None
        return self._DocxDocumentReaderBase__xml_reader

    def switch_to_part_reader_by_rel_id(self, relId: str) -> DocxXmlReader:
        part = self.get_part_by_name(self.get_relationship_target(relId))

        if part is None:
            return None

        self._DocxDocumentReaderBase__xml_reader_stack.append(self._DocxDocumentReaderBase__xml_reader)
        self._DocxDocumentReaderBase__xml_reader = DocxXmlReader(
            part,
            self._DocxDocumentReaderBase__xml_reader.warning_callback,
            WarningSource.Docx,
            self.compliance_info,
        )
        return self._DocxDocumentReaderBase__xml_reader

    @overload
    def switch_to_part_reader_by_rel_type(self, relType: str, /) -> DocxXmlReader: ...
    @overload
    def switch_to_part_reader_by_rel_type(self, parentPart: OpcPackagePart, relType: str, /) -> DocxXmlReader: ...
    def switch_to_part_reader_by_rel_type(self, relType: str | OpcPackagePart, relType_2: str = ..., /) -> DocxXmlReader:
        if relType_2 is ...:
            parent_part = self._DocxDocumentReaderBase__document_part
            rel_type = relType
        else:
            parent_part = relType
            rel_type = relType_2

        part = self.get_part_by_relationship_type(parent_part, rel_type)
        if part is None:
            return None

        return self.push_part_reader(
            DocxXmlReader(
                part,
                self.load_options.warning_callback,
                WarningSource.Docx,
                self.compliance_info,
            )
        )