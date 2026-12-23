from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.autotextentryextractor import AutoTextEntryExtractor
    from aspose.words_foss.model.fields.update.externalaction.externalactioncollection import ExternalActionCollection
    from aspose.words_foss.model.fields.fieldparagraphfindercache import FieldParagraphFinderCache
    from aspose.words_foss.model.fields.update.fieldupdatedataprovidercollection import FieldUpdateDataProviderCollection
    from aspose.words_foss.model.fields.hiddenattributecache import HiddenAttributeCache
    from aspose.words_foss.model.fields.importedstylesistdscollector import ImportedStylesIstdsCollector
else:
    AutoTextEntryExtractor = _lazy_import(globals(), 'AutoTextEntryExtractor', 'aspose.words_foss.model.fields.fields.linksandreferences.autotextentryextractor', 'AutoTextEntryExtractor')
    ExternalActionCollection = _lazy_import(globals(), 'ExternalActionCollection', 'aspose.words_foss.model.fields.update.externalaction.externalactioncollection', 'ExternalActionCollection')
    FieldParagraphFinderCache = _lazy_import(globals(), 'FieldParagraphFinderCache', 'aspose.words_foss.model.fields.fieldparagraphfindercache', 'FieldParagraphFinderCache')
    FieldUpdateDataProviderCollection = _lazy_import(globals(), 'FieldUpdateDataProviderCollection', 'aspose.words_foss.model.fields.update.fieldupdatedataprovidercollection', 'FieldUpdateDataProviderCollection')
    HiddenAttributeCache = _lazy_import(globals(), 'HiddenAttributeCache', 'aspose.words_foss.model.fields.hiddenattributecache', 'HiddenAttributeCache')
    ImportedStylesIstdsCollector = _lazy_import(globals(), 'ImportedStylesIstdsCollector', 'aspose.words_foss.model.fields.importedstylesistdscollector', 'ImportedStylesIstdsCollector')


class FieldUpdateSession:
    def __init__(self, document: Document) -> None:
        self.__num_pages_cover_page_offset: int = 0
        self.__external_actions = ExternalActionCollection()
        self.__data_provider_collection = FieldUpdateDataProviderCollection()
        self.__hidden_attribute_cache = HiddenAttributeCache()
        self.__imported_styles_istds_collector = ImportedStylesIstdsCollector()
        self.__auto_text_entry_extractor = AutoTextEntryExtractor(document)
        self.__field_paragraph_finder_cache = FieldParagraphFinderCache()
        self.__has_num_pages_cover_page_offset: bool = False

    @property
    def auto_text_entry_extractor(self) -> AutoTextEntryExtractor:
        return self.__auto_text_entry_extractor

    @property
    def data_provider_collection(self) -> FieldUpdateDataProviderCollection:
        return self.__data_provider_collection

    @property
    def external_actions(self) -> ExternalActionCollection:
        return self.__external_actions

    @property
    def field_paragraph_finder_cache(self) -> FieldParagraphFinderCache:
        return self.__field_paragraph_finder_cache

    @property
    def has_num_pages_cover_page_offset(self) -> bool:
        return self.__has_num_pages_cover_page_offset

    @has_num_pages_cover_page_offset.setter
    def has_num_pages_cover_page_offset(self, value: bool) -> None:
        self.__has_num_pages_cover_page_offset = value

    @property
    def hidden_attribute_cache(self) -> HiddenAttributeCache:
        return self.__hidden_attribute_cache

    @property
    def imported_styles_istds_collector(self) -> ImportedStylesIstdsCollector:
        return self.__imported_styles_istds_collector

    @property
    def num_pages_cover_page_offset(self) -> int:
        return self.__num_pages_cover_page_offset

    @num_pages_cover_page_offset.setter
    def num_pages_cover_page_offset(self, value: int) -> None:
        self.__num_pages_cover_page_offset = value
        self.has_num_pages_cover_page_offset = True