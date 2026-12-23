from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer
from aspose.words_foss.model.fields.update.fieldupdater_partial_part_1 import FieldUpdater_partial_part_1
from aspose.words_foss.model.fields.update.fieldupdater_partial_part_2 import FieldUpdater_partial_part_2
from aspose.words_foss.model.fields.update.fieldupdater_partial_part_3 import FieldUpdater_partial_part_3
from aspose.words_foss.model.fields.update.fieldupdater_partial_part_4 import FieldUpdater_partial_part_4
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.model.fields.fields.linksandreferences.autotextentryextractor import AutoTextEntryExtractor
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkcache import BookmarkCache
    from aspose.words_foss.model.fields.update.externalaction.externalactioncollection import ExternalActionCollection
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fielddisplaycontext import FieldDisplayContext
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.fields.update.fieldupdatelistenercollection import FieldUpdateListenerCollection
    from aspose.words_foss.model.fields.fieldupdatesession import FieldUpdateSession
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.hiddenattributecache import HiddenAttributeCache
    from aspose.words_foss.model.fields.update.ifieldcleaner import IFieldCleaner
    from aspose.words_foss.model.fields.importedstylesistdscollector import ImportedStylesIstdsCollector
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.fields.update.tocentriesbookmarkdeferredremover import TocEntriesBookmarkDeferredRemover
else:
    BookmarkCache = _lazy_import(globals(), 'BookmarkCache', 'aspose.words_foss.model.bookmarks.bookmarkcache', 'BookmarkCache')
    FieldUpdateContext = _lazy_import(globals(), 'FieldUpdateContext', 'aspose.words_foss.model.fields.update.fieldupdatecontext', 'FieldUpdateContext')
    FieldUpdateListenerCollection = _lazy_import(globals(), 'FieldUpdateListenerCollection', 'aspose.words_foss.model.fields.update.fieldupdatelistenercollection', 'FieldUpdateListenerCollection')
    FieldUpdateSession = _lazy_import(globals(), 'FieldUpdateSession', 'aspose.words_foss.model.fields.fieldupdatesession', 'FieldUpdateSession')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    TocEntriesBookmarkDeferredRemover = _lazy_import(globals(), 'TocEntriesBookmarkDeferredRemover', 'aspose.words_foss.model.fields.update.tocentriesbookmarkdeferredremover', 'TocEntriesBookmarkDeferredRemover')


class FieldUpdater(FieldUpdater_partial_part_1, FieldUpdater_partial_part_2, FieldUpdater_partial_part_3, FieldUpdater_partial_part_4, FieldUpdateContextContainer):

    @overload
    def __init__(self, document: Document, /) -> None: ...

    @overload
    def __init__(self, document: Document, displayContext: FieldDisplayContext, /) -> None: ...

    @overload
    def __init__(self, document: Document, bookmarkCache: BookmarkCache, fieldCleaner: IFieldCleaner, /) -> None: ...

    @overload
    def __init__(self, document: Document, updateBeforeSave: bool, updateDirtyFields: bool, /) -> None: ...

    @overload
    def __init__(self, document: Document, displayContext: FieldDisplayContext, fieldCleaner: IFieldCleaner, /) -> None: ...

    def __init__(self, document: Document, displayContext: FieldDisplayContext | BookmarkCache | bool = ..., fieldCleaner: IFieldCleaner | bool = ..., /) -> None:
        # Field initializers run first, as in the C# constructor.
        self.__toc_entries_bookmark_deferred_remover: TocEntriesBookmarkDeferredRemover = TocEntriesBookmarkDeferredRemover()
        self.__is_update_before_save: bool = False
        self.__is_update_dirty_fields: bool = False
        self.__need_reflow_layout: bool = False
        self.__deferred_fields_to_remove: 'list[Field]' = None
        self.__is_field_to_update_inserting: bool = False

        # Select the constructor that the C# overload chain reaches.
        display_context = None
        field_cleaner = None
        bookmark_cache = None
        if isinstance(displayContext, bool):
            self.__is_update_before_save = displayContext
            self.__is_update_dirty_fields = fieldCleaner
        elif isinstance(displayContext, BookmarkCache):
            bookmark_cache = displayContext
            if fieldCleaner is not ...:
                field_cleaner = fieldCleaner
        else:
            if displayContext is not ...:
                display_context = displayContext
            if fieldCleaner is not ...:
                field_cleaner = fieldCleaner

        self.__current_stage = FieldUpdateStage.MainLoop
        self.__document = document
        if bookmark_cache is None:
            self.__bookmark_cache = BookmarkCache(document)
            self.__internal_created_bookmark_cache: bool = True
        else:
            self.__bookmark_cache = bookmark_cache
            self.__internal_created_bookmark_cache = False
        if field_cleaner is None:
            from aspose.words_foss.model.fields.update.defaultfieldcleaner import DefaultFieldCleaner
            self.__field_cleaner: IFieldCleaner = DefaultFieldCleaner()
        else:
            self.__field_cleaner = field_cleaner
        self.__display_context = display_context
        self.__is_update_initiated_by_layout = display_context is not None
        self.__listeners = FieldUpdateListenerCollection()
        if display_context is not None and display_context.field_update_session is not None:
            self.__session: FieldUpdateSession = display_context.field_update_session
        else:
            self.__session = FieldUpdateSession(document)
        from aspose.words_foss.model.fields.update.fieldupdatedataprovider import FieldUpdateDataProvider
        self.__data_providers = FieldUpdateDataProvider(self, self.__session.data_provider_collection)

    def add_topmost_field_to_update(self, field: Field, isTopmostField: NullableBool) -> FieldUpdateContext:
        self.begin_insert_field_to_update()
        context = FieldUpdateContext.append_topmost_context(field, self, isTopmostField)
        self.end_insert_field_to_update(context)
        return context

    @property
    def auto_text_entry_extractor(self) -> AutoTextEntryExtractor:
        return self.__session.auto_text_entry_extractor

    def begin_insert_field_to_update(self) -> None:
        self.__is_field_to_update_inserting = True

    @property
    def bookmark_cache(self) -> BookmarkCache:
        return self.__bookmark_cache

    def clear_bookmark_cache(self) -> None:
        if not self.__internal_created_bookmark_cache:
            return
        self.__bookmark_cache.clear()

    @property
    def data_providers(self) -> 'FieldUpdateDataProvider':
        return self.__data_providers

    @property
    def display_context(self) -> FieldDisplayContext:
        return self.__display_context

    @display_context.setter
    def display_context(self, value: FieldDisplayContext) -> None:
        self.__display_context = value

    @property
    def document(self) -> Document:
        return self.__document

    def end_insert_field_to_update(self, context: FieldUpdateContext) -> None:
        self.__is_field_to_update_inserting = False
        if context is None:
            return
        # FOSS

    @property
    def external_actions(self) -> ExternalActionCollection:
        return self.__session.external_actions

    def freeze_toc_entry_bookmark(self, bookmarkName: str) -> None:
        self.__toc_entries_bookmark_deferred_remover.register_bookmark(bookmarkName)

    def get_cached_bookmark(self, bookmarkName: str) -> Bookmark:
        return self.__bookmark_cache[bookmarkName]

    @property
    def hidden_attribute_cache(self) -> HiddenAttributeCache:
        return self.__session.hidden_attribute_cache

    @property
    def imported_styles_istds_collector(self) -> ImportedStylesIstdsCollector:
        return self.__session.imported_styles_istds_collector

    def insert_field_result_field(self, sourceContext: FieldUpdateContext, field: Field) -> FieldUpdateContext:
        self.begin_insert_field_to_update()
        context = sourceContext.insert_field_result_context_after(field)
        self.end_insert_field_to_update(context)
        return context

    @property
    def is_field_to_update_inserting(self) -> bool:
        return self.__is_field_to_update_inserting

    @is_field_to_update_inserting.setter
    def is_field_to_update_inserting(self, value: bool) -> None:
        self.__is_field_to_update_inserting = value

    @property
    def is_update_initiated_by_layout(self) -> bool:
        return self.__is_update_initiated_by_layout

    @property
    def listeners(self) -> FieldUpdateListenerCollection:
        return self.__listeners

    def remove_topmost_field_contexts(self, nodes: list[Node]) -> None:
        helper = FieldUpdater.RemoveTopmostFieldHelper()
        helper.extract(nodes)
        with self.get_enumerator() as context_enumerator:
            while len(helper.field_starts) != 0 and context_enumerator.move_next():
                context = context_enumerator.current
                start = context.field.start
                field_starts = helper.field_starts
                field_start_index = field_starts.index(start) if start in field_starts else -1
                if field_start_index == -1:
                    continue
                self.remove_child(context)
                field_starts.pop(field_start_index)

    def to_string(self) -> str:
        return f"Updater [Stage: {self.current_stage.name}]"

    def __str__(self) -> str:
        return self.to_string()

    class AddTopmostFieldHelper(FieldExtractor):
        def __init__(self, updater: 'FieldUpdater', isTopmostField: NullableBool) -> None:
            super().__init__()
            self.__updater: 'FieldUpdater' = updater
            self.__is_topmost_field: NullableBool = isTopmostField

        def on_field_extracted(self) -> None:
            if not self.is_in_field:
                self.__updater.add_topmost_field_to_update(self.current_field, self.__is_topmost_field)

    class InsertFieldResultFieldHelper(FieldExtractor):
        def __init__(self, sourceContext: FieldUpdateContext) -> None:
            super().__init__()
            self.__source_context: FieldUpdateContext = sourceContext

        def on_field_extracted(self) -> None:
            if self.is_in_field:
                return
            new_context = self.__source_context.updater.insert_field_result_field(self.__source_context, self.current_field)
            if new_context is not None:
                self.__source_context = new_context

    class RemoveTopmostFieldHelper(FieldExtractor):
        def __init__(self) -> None:
            super().__init__()
            self.__field_starts: 'list[FieldStart]' = []

        @property
        def field_starts(self) -> 'list[FieldStart]':
            return self.__field_starts

        def on_field_extracted(self) -> None:
            if not self.is_in_field:
                self.__field_starts.append(self.current_field.start)