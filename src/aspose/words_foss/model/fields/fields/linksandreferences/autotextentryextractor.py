from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblockgallery import BuildingBlockGallery
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BuildingBlockGallery = _lazy_import(globals(), 'BuildingBlockGallery', 'aspose.words_foss.model.buildingblocks.buildingblockgallery', 'BuildingBlockGallery')
    GlossaryDocument = _lazy_import(globals(), 'GlossaryDocument', 'aspose.words_foss.model.buildingblocks.glossarydocument', 'GlossaryDocument')


class AutoTextEntryExtractor:
    def __init__(self, document: Document) -> None:
        self.__document: Document = document
        self.__glossary_documents: list[GlossaryDocument] = None

    def add_glossary_document(self, document: Document) -> None:
        if document.glossary_document is not None:
            self.__glossary_documents.append(document.glossary_document)

    def ensure_glossary_documents(self) -> None:
        if self.__glossary_documents is not None:
            return

        self.__glossary_documents = []

        self.add_glossary_document(self.__document)
        self.try_load_template_document(self.__document.attached_template)
        for path in self.__document.field_options.built_in_templates_paths:
            self.try_load_template_document(path)

    @overload
    def extract(self, entryName: str, /) -> BuildingBlock: ...
    @overload
    def extract(document: GlossaryDocument, entryName: str, /) -> BuildingBlock: ...
    def extract(self, entryName: str | GlossaryDocument, entryName_2: str = ..., /) -> BuildingBlock:
        if isinstance(self, AutoTextEntryExtractor):
            if isinstance(entryName, GlossaryDocument):
                # x.extract(document, name): the static form, called on an instance
                return AutoTextEntryExtractor.extract(entryName, entryName_2)
            self.ensure_glossary_documents()
            for document in self.__glossary_documents:
                building_block = AutoTextEntryExtractor.extract(document, entryName)
                if building_block is not None:
                    return building_block
            return None

        # Static form: self is the GlossaryDocument, entryName is the name.
        document = self
        for building_block in document.building_blocks:
            # NOTE: ECMA $17.16.5.5 restricts gallery attribute to autotext, but MS Word does not after the Insert (Tab) -> Text (Group) -> Quick Parts menu is opened.
            if building_block.gallery == BuildingBlockGallery.NoGallery:
                continue

            if not stringutil.equals_ignore_case(building_block.name, entryName):
                continue

            return building_block

        return None

    def try_load_template_document(self, path: str) -> None:
        if not stringutil.has_chars(path):
            return

        try:
            with Document.open_document_stream(path, self.__document.resource_loading_callback) as stream:
                document = Document(stream, None, False)
                self.add_glossary_document(document)
        except Exception:
            # Suppress any exceptions
            pass