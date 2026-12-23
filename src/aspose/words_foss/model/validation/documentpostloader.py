from __future__ import annotations

from aspose.words_foss.model.validation.documentpostloader_partial_part_1 import DocumentPostLoader_partial_part_1
from aspose.words_foss.model.validation.documentpostloader_partial_part_2 import DocumentPostLoader_partial_part_2
from aspose.words_foss.model.validation.documentpostloader_partial_part_3 import DocumentPostLoader_partial_part_3
from aspose.words_foss.model.validation.documentpostloader_partial_part_4 import DocumentPostLoader_partial_part_4
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.validation.annotationvalidator import AnnotationValidator
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.progress.postloadingprogressprocessor import PostLoadingProgressProcessor
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
    from aspose.words_foss.model.tables.tablemerger import TableMerger
    from aspose.words_foss.model.validation.unitconverter import UnitConverter
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    StoryTypeStack = _lazy_import(globals(), 'StoryTypeStack', 'aspose.words_foss.model.sections.storytypestack', 'StoryTypeStack')
    TableMerger = _lazy_import(globals(), 'TableMerger', 'aspose.words_foss.model.tables.tablemerger', 'TableMerger')
    UnitConverter = _lazy_import(globals(), 'UnitConverter', 'aspose.words_foss.model.validation.unitconverter', 'UnitConverter')
    XmlMappingContext = _lazy_import(globals(), 'XmlMappingContext', 'aspose.words_foss.model.markup.sdt.xmlmappingcontext', 'XmlMappingContext')


class DocumentPostLoader(DocumentPostLoader_partial_part_1, DocumentPostLoader_partial_part_2, DocumentPostLoader_partial_part_3, DocumentPostLoader_partial_part_4, DocumentVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__field_nodes_stack: list[FieldChar] = []
        self.__annotation_validator: AnnotationValidator = None
        self.__bookmark_validator: BookmarkValidator = None
        self.__load_options: LoadOptions = None
        self.__nested_tables: list[Table] = []
        self.__table_merger: TableMerger = TableMerger()
        self.__unit_converter: UnitConverter = UnitConverter()
        self.__xml_mapping_context: XmlMappingContext = XmlMappingContext()
        self.__progress_processor: PostLoadingProgressProcessor = None
        self.__story_type_stack: StoryTypeStack = StoryTypeStack()

    @property
    def nested_tables(self) -> list[Table]:
        return self.__nested_tables