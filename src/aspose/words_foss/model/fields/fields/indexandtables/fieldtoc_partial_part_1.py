from __future__ import annotations
from typing import cast

from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
from aspose.words_foss.model.fields.fields.linksandreferences.fieldpageref import FieldPageRef
from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')
    Bookmark = _lazy_import(globals(), 'Bookmark', 'aspose.words_foss.model.bookmarks.bookmark', 'Bookmark')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdater = _lazy_import(globals(), 'FieldUpdater', 'aspose.words_foss.model.fields.update.fieldupdater', 'FieldUpdater')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')


class FieldToc_partial_part_1:
    def get_document_bookmark_names(self) -> list[str]:
        bookmark_nodes = self.document.get_child_nodes(
            [NodeType.BookmarkStart, NodeType.BookmarkEnd], True)
        bookmark_names = [None] * bookmark_nodes.count
        for i in range(bookmark_nodes.count):
            bookmark_node = cast(IBookmarkNode, bookmark_nodes[i])
            bookmark_names[i] = bookmark_node.name
        return bookmark_names

    @staticmethod
    def get_field_bookmark_name(field: Field) -> str:
        field_type = field.type_
        if field_type == FieldType.FieldPageRef:
            return cast(FieldPageRef, field).bookmark_name
        if field_type == FieldType.FieldHyperlink:
            return cast(FieldHyperlink, field).sub_address
        if field_type == FieldType.FieldSequence:
            return cast(FieldSeq, field).bookmark_name
        raise ArgumentOutOfRangeException()

    def get_no_entries_error_message(self, options: ITocEntryExtractorOptions) -> str:
        if options.is_bookmark_range_specified and (options.get_range_bookmark() is None):
            from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

            bookmark_arg = self.field_code_cache.get_switch_argument(
                FieldToc._FieldToc__bookmark_name_switch)
            is_bookmark_name_really_specified = (bookmark_arg is not None) and not bookmark_arg.range.is_void
            return (Bookmark.ErrorBookmarkNotDefined if is_bookmark_name_really_specified
                    else "Error! No bookmark name given.")

        return ("No table of figures entries found." if options.is_table_of_figures
                else "No table of contents entries found.")

    def get_unique_toc_bookmark_name(self, bookmarkNames: list[str]) -> str:
        while True:
            bookmark_name = "_Toc" + str(self.fetch_document().get_next_toc_entry_bookmark_index())
            contains = arrayutil.binary_search(bookmarkNames, bookmark_name) >= 0
            if not contains:
                break
        return bookmark_name

    def get_update_stage(self) -> FieldUpdateStage:
        return FieldUpdateStage.DeferredUpdateRef

    def remove_old_result_bookmarks(self) -> None:
        fields = FieldExtractor.extract_to_collection(
            self.get_field_result_range(),
            True,
            FieldType.FieldPageRef,
            FieldType.FieldHyperlink,
            FieldType.FieldSequence)
        if len(fields) == 0:
            return

        removed_bookmarks: ISetGeneric[str] = CaseInsensitiveHashSet(len(fields))
        for field in fields:
            bookmark_name = self.get_field_bookmark_name(field)
            if not bookmark_name:
                continue

            if not removed_bookmarks.add(bookmark_name):
                continue

            bookmark = self.updater.get_cached_bookmark(bookmark_name)
            if bookmark is None:
                continue

            bookmark.remove()

    def update_page_numbers(self) -> bool:
        result_range = self.get_field_result_range()

        page_ref_fields = FieldExtractor.extract_to_collection(result_range, True, FieldType.FieldPageRef)

        if len(page_ref_fields) == 0:
            return False

        for field in page_ref_fields:
            if cast(FieldPageRef, field).bookmark_node is None:
                return False

        FieldUpdater.update_fields(page_ref_fields)

        return True