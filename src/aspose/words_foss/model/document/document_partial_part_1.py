from __future__ import annotations
import datetime
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.settings.documentprotection import DocumentProtection
from aspose.words_foss.model.framesets.frameset import Frameset
from aspose.words_foss.model.settings.hyphenationoptions import HyphenationOptions
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.settings.viewoptions import ViewOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import datetimeutil
    from aspose.foundation.collections import dictionaryextension
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.digitalsignatures.digitalsignaturecollection import DigitalSignatureCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.revisions.editsession import EditSession
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.protectiontype import ProtectionType
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
    from aspose.words_foss.model.document.variablecollection import VariableCollection
    from aspose.words_foss.model.settings.writeprotection import WriteProtection
else:
    datetimeutil = _lazy_import(globals(), 'datetimeutil', 'aspose.foundation.base', 'datetimeutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    DocumentBase = _lazy_import(globals(), 'DocumentBase', 'aspose.words_foss.model.document.documentbase', 'DocumentBase')
    EditSession = _lazy_import(globals(), 'EditSession', 'aspose.words_foss.model.revisions.editsession', 'EditSession')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabel import FieldNumListLabel
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.sections.section import Section


class Document_partial_part_1:
    @overload
    def append_document(self, srcDoc: 'Document', importFormatMode: ImportFormatMode, /) -> None: ...
    @overload
    def append_document(self, srcDoc: 'Document', importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions, /) -> None: ...
    def append_document(self, srcDoc: 'Document', importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions = ..., /) -> None:
        # WORDSNET-22103 Reworked to use DocumentInserter instead of pure NodeImporter for appending documents.
        from aspose.words_foss.model.document.documentinserter import DocumentInserter
        if importFormatOptions is ...:
            importFormatOptions = None
        document_inserter = DocumentInserter(self)
        document_inserter.append_document(srcDoc, importFormatMode, importFormatOptions)

    def can_insert(self, newChild: Node) -> bool:
        return newChild.node_type == NodeType.Section

    def clear_field_num_list_labels(self) -> None:
        self._Document__field_num_list_labels = None

    def clone_comp_obj(self, lhs: 'Document') -> None:
        lhs._Document__comp_obj = MemoryStream()
        self._Document__comp_obj.write_to(lhs._Document__comp_obj)

    @property
    def comp_obj(self) -> MemoryStream:
        return self._Document__comp_obj

    @comp_obj.setter
    def comp_obj(self, value: MemoryStream) -> None:
        self._Document__comp_obj = value

    @property
    def current_date_time_cache(self) -> datetime.datetime:
        if self._Document__current_date_time_cache == datetime.datetime.min:
            self._Document__current_date_time_cache = datetimeutil.get_now()
        return self._Document__current_date_time_cache

    @property
    def digital_signatures(self) -> DigitalSignatureCollection:
        return self._Document__digital_signatures

    @property
    def document_protection(self) -> DocumentProtection:
        return self.doc_pr.DocumentProtection

    @property
    def dropdown_strings(self) -> list[int]:
        return self._Document__dropdown_strings

    @dropdown_strings.setter
    def dropdown_strings(self, value: list[int]) -> None:
        self._Document__dropdown_strings = value

    @property
    def edit_session(self) -> EditSession:
        return self._Document__edit_session

    @edit_session.setter
    def edit_session(self, value: EditSession) -> None:
        self._Document__edit_session = value

    @property
    def frameset(self) -> Frameset:
        return self._Document__frame

    @frameset.setter
    def frameset(self, value: Frameset) -> None:
        self._Document__frame = value

    def get_field_num_list_label(self, fieldStart: 'FieldStart') -> 'FieldNumListLabel':
        if self._Document__field_num_list_labels is None:
            return None
        value = dictionaryextension.get_value_or_null(self._Document__field_num_list_labels, fieldStart)
        return value

    def get_next_toc_entry_bookmark_index(self) -> int:
        index = self._Document__toc_entry_bookmark_index
        self._Document__toc_entry_bookmark_index = index + 1
        return index

    @property
    def hyphenation_options(self) -> HyphenationOptions:
        return self.doc_pr.HyphenationOptions

    @property
    def last_section(self) -> 'Section':
        return self.get_child(NodeType.Section, -1, False)

    @property
    def mso_envelope(self) -> list[int]:
        return self._Document__mso_envelope

    @mso_envelope.setter
    def mso_envelope(self, value: list[int]) -> None:
        self._Document__mso_envelope = value

    @property
    def node_type(self) -> NodeType:
        return NodeType.Document

    def normalize_field_types(self) -> None:
        self.range.normalize_field_types()

    @property
    def original_file_name(self) -> str:
        return self._Document__original_file_name

    @property
    def original_load_format(self) -> LoadFormat:
        return getattr(self, "_source_load_format", self._Document__original_load_format)

    @property
    def protection_type(self) -> ProtectionType:
        return self.doc_pr.DocumentProtection.enforced_protection_type

    def set_field_num_list_label(self, fieldStart: 'FieldStart', label: 'FieldNumListLabel') -> None:
        # Create on the first demand.
        if self._Document__field_num_list_labels is None:
            self._Document__field_num_list_labels = {}
        self._Document__field_num_list_labels[fieldStart] = label

    @overload
    def start_track_revisions(self, author: str, dateTime: datetime.datetime, /) -> None: ...
    @overload
    def start_track_revisions(self, author: str, /) -> None: ...
    def start_track_revisions(self, author: str, dateTime: datetime.datetime = ..., /) -> None:
        if dateTime is ...:
            dateTime = datetime.datetime.now()
        self._Document__track_revisions_enabled = True
        self._Document__edit_session = EditSession(author, dateTime)

    def stop_track_revisions(self) -> None:
        self._Document__track_revisions_enabled = False

    def unlink_fields(self) -> None:
        with SuspendTrackRevisionsDocument(self):
            self.range.unlink_fields()

    def update_actual_reference_marks(self) -> None:
        from aspose.words_foss.model.footnotes.footnoteindexupdater import FootnoteIndexUpdater
        FootnoteIndexUpdater.execute(self)

    def update_fields(self) -> None:
        # Field engine tracking is quite complex task so postpone it till later and
        # suspend tracking during this operation.
        with SuspendTrackRevisionsDocument(self), SuspendMappedCustomXmlUpdateDocument(self):
            self.range.update_fields()

    def update_fields_before_save(self) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
        with SuspendTrackRevisionsDocument(self):
            FieldUpdater.update_fields_before_save(self)

    def update_list_labels(self) -> None:
        from aspose.words_foss.model.lists.listlabelupdater import ListLabelUpdater
        ListLabelUpdater.update_list_labels(self)

    @property
    def variables(self) -> VariableCollection:
        return DocumentBase.variables.fget(self)

    @property
    def versions_count(self) -> int:
        return self.doc_pr.VersionsCount

    @property
    def view_options(self) -> ViewOptions:
        return self.doc_pr.ViewOptions

    @property
    def write_protection(self) -> WriteProtection:
        return self.doc_pr.WriteProtection


from inspect import getattr_static as _static

Document_partial_part_1.append_document = _api.keywords(_static(Document_partial_part_1, 'append_document'), False, [['srcDoc', 'importFormatMode'], ['srcDoc', 'importFormatMode', 'importFormatOptions']])
Document_partial_part_1.start_track_revisions = _api.keywords(_static(Document_partial_part_1, 'start_track_revisions'), False, [['author', 'dateTime'], ['author']])
