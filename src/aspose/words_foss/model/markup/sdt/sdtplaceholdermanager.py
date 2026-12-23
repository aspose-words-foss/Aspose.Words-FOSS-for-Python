from __future__ import annotations
from typing import overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import enumutilpal
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.common import randomutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.buildingblocks.buildingblockbehavior import BuildingBlockBehavior
    from aspose.words_foss.model.buildingblocks.buildingblockgallery import BuildingBlockGallery
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.markup.sdt.referencecounter import ReferenceCounter
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.styles import styleindex
else:
    enumutilpal = _lazy_import(globals(), 'enumutilpal', 'aspose.foundation.base', 'enumutilpal')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    BuildingBlock = _lazy_import(globals(), 'BuildingBlock', 'aspose.words_foss.model.buildingblocks.buildingblock', 'BuildingBlock')
    BuildingBlockBehavior = _lazy_import(globals(), 'BuildingBlockBehavior', 'aspose.words_foss.model.buildingblocks.buildingblockbehavior', 'BuildingBlockBehavior')
    BuildingBlockGallery = _lazy_import(globals(), 'BuildingBlockGallery', 'aspose.words_foss.model.buildingblocks.buildingblockgallery', 'BuildingBlockGallery')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    GlossaryDocument = _lazy_import(globals(), 'GlossaryDocument', 'aspose.words_foss.model.buildingblocks.glossarydocument', 'GlossaryDocument')
    ReferenceCounter = _lazy_import(globals(), 'ReferenceCounter', 'aspose.words_foss.model.markup.sdt.referencecounter', 'ReferenceCounter')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class SdtPlaceholderManager:
    __sdt_type_count: int

    BuildingBlockCategory: str = "General"
    TextPlaceholderName: str = "DefaultPlaceholder_22675703"
    ListboxPlaceholderName: str = "DefaultPlaceholder_22675704"
    DatePlaceholderName: str = "DefaultPlaceholder_22675705"
    BuildingBlockPlaceholderName: str = "DefaultPlaceholder_22675706"

    @classmethod
    def _static_init(cls) -> None:
        cls.__sdt_type_count = enumutilpal.get_effective_array_length(type(SdtType.Group), 17)

    def __init__(self, doc: DocumentBase) -> None:
        self.__style: Style = None
        self.__glossary: GlossaryDocument = None
        self.__main_document: Document = None
        self.__type_cache: list[BuildingBlock] = [None] * SdtPlaceholderManager.__sdt_type_count
        self.__name_cache: dict[str, BuildingBlock] = {}
        self.__placeholder_counter: ReferenceCounter = ReferenceCounter()

        if isinstance(doc, Document):
            self.__main_document = doc
            self.__glossary = self.__main_document.glossary_document
        else:
            self.__glossary = doc
            self.__main_document = None

        if not self.is_glossary_empty:
            self.populate_placeholder_cache_from_glossary()

    def add_building_block_placeholder_to_cache(self, placeholder: BuildingBlock) -> None:
        self.__type_cache[int(SdtType.BuildingBlockGallery)] = placeholder
        self.__name_cache[SdtPlaceholderManager.BuildingBlockPlaceholderName] = placeholder

    @overload
    def add_compatible_placeholder_to_cache(self, name: str, placeholder: BuildingBlock, /) -> None: ...
    @overload
    def add_compatible_placeholder_to_cache(self, type: SdtType, placeholder: BuildingBlock, /) -> None: ...
    def add_compatible_placeholder_to_cache(self, name: str | SdtType, placeholder: BuildingBlock, /) -> None:
        if isinstance(name, str):
            if name not in self.__name_cache:
                self.__name_cache[name] = placeholder
        else:
            index = int(name)
            if not (0 <= index < len(self.__type_cache)):
                raise IndexOutOfRangeException()
            if self.__type_cache[index] is None:
                self.__type_cache[index] = placeholder

    def add_date_placeholder_to_cache(self, placeholder: BuildingBlock) -> None:
        self.__type_cache[int(SdtType.Date)] = placeholder
        self.__name_cache[SdtPlaceholderManager.DatePlaceholderName] = placeholder

    def add_listbox_placeholder_to_cache(self, placeholder: BuildingBlock) -> None:
        self.add_compatible_placeholder_to_cache(SdtType.ComboBox, placeholder)
        self.add_compatible_placeholder_to_cache(SdtType.DropDownList, placeholder)

        self.add_compatible_placeholder_to_cache(SdtPlaceholderManager.ListboxPlaceholderName, placeholder)

    def add_text_placeholder_to_cahce(self, placeholder: BuildingBlock) -> None:
        self.add_compatible_placeholder_to_cache(SdtType.RichText, placeholder)
        self.add_compatible_placeholder_to_cache(SdtType.PlainText, placeholder)
        # MS Word uses text-placeholder for Group sdt, although it seems silly.
        self.add_compatible_placeholder_to_cache(SdtType.Group, placeholder)

        self.add_compatible_placeholder_to_cache(SdtPlaceholderManager.TextPlaceholderName, placeholder)

    def append_placeholder_references(self, referencedObjects: list[object]) -> None:
        for r in referencedObjects:
            self.__placeholder_counter.increment_reference(r)

    def create_building_block(self, blockName: str) -> BuildingBlock:
        self.ensure_style_creation()

        block = BuildingBlock(self.glossary)
        block.category = SdtPlaceholderManager.BuildingBlockCategory
        block.gallery = BuildingBlockGallery.StructuredDocumentTagPlaceholderText
        block.type_ = BuildingBlockType.StructuredDocumentTagPlaceholderText
        block.behavior = BuildingBlockBehavior.Content
        block.guid = randomutil.new_guid(blockName)
        block.name = blockName

        return block

    def create_custom_placeholder(self, placeholderRunText: str) -> str:
        return self.create_placeholder_core(self.get_unused_custom_placeholder_name(), placeholderRunText).name

    def create_placeholder(self, type: SdtType) -> BuildingBlock:
        placeholder = None
        if type in (SdtType.RichText, SdtType.PlainText, SdtType.Group):
            placeholder = self.create_placeholder_core(SdtPlaceholderManager.TextPlaceholderName, "Click here to enter text.")
            self.add_text_placeholder_to_cahce(placeholder)
        elif type in (SdtType.ComboBox, SdtType.DropDownList):
            placeholder = self.create_placeholder_core(SdtPlaceholderManager.ListboxPlaceholderName, "Choose an item.")
            self.add_listbox_placeholder_to_cache(placeholder)
        elif type == SdtType.Date:
            placeholder = self.create_placeholder_core(SdtPlaceholderManager.DatePlaceholderName, "Click here to enter a date.")
            self.add_date_placeholder_to_cache(placeholder)
        elif type == SdtType.BuildingBlockGallery:
            placeholder = self.create_placeholder_core(SdtPlaceholderManager.BuildingBlockPlaceholderName, "Choose a building block.")
            self.add_building_block_placeholder_to_cache(placeholder)

        return placeholder

    def create_placeholder_core(self, placehoderName: str, placeholderRunText: str) -> BuildingBlock:
        block = self.create_building_block(placehoderName)
        self.glossary.append_child(block)
        s = Section(self.glossary)
        block.append_child(s)

        b = Body(self.glossary)
        s.append_child(b)

        para = Paragraph(self.glossary)
        b.append_child(para)

        run = Run(self.glossary, placeholderRunText)
        run.run_pr.set_attr(fontattr.Istd, self.__style.istd)
        para.append_child(run)

        return block

    def ensure_style_creation(self) -> None:
        if self.__style is None:
            self.glossary.styles.ensure_minimum()

            self.__style = self.glossary.styles.get_by_name("Placeholder Text", False)
            if self.__style is None:
                self.__style = self.glossary.styles.add(StyleType.Character, "Placeholder Text")
                self.__style.based_on_istd = styleindex.DefaultParagraphFont
                self.__style.priority = 99
                self.__style.semi_hidden = True
                self.__style.run_pr.color = DrColor.from_argb(0, 0x80, 0x80, 0x80)

    def fetch_placeholder_by_type(self, type: SdtType) -> BuildingBlock:
        index = int(type)
        if not (0 <= index < len(self.__type_cache)):
            raise IndexOutOfRangeException()
        placeholder = self.__type_cache[index]
        return placeholder if placeholder is not None else self.create_placeholder(type)

    def find_placeholder(self, tag: StructuredDocumentTag, isCreateNewPlaceholder: bool) -> BuildingBlock:
        placeholder = None
        if tag.placeholder_name != "":
            placeholder = self.get_placeholder_by_name(tag)

        # WORDSNET-15953 System.InvalidOperationException throws StructuredDocumentTag.PlaceholderName.
        # If SdtPlaceholderManager doesn't contain placeholder then try to find it in GlossaryDocument
        if placeholder is None:
            for building_block in self.glossary.building_blocks:
                if building_block.name == tag.placeholder_name:
                    placeholder = building_block
                    break

        if isCreateNewPlaceholder and placeholder is None:
            placeholder = self.fetch_placeholder_by_type(tag.sdt_type)

        return placeholder

    def get_placeholder_by_name(self, tag: StructuredDocumentTag) -> BuildingBlock:
        name = tag.placeholder_name
        result = self.__name_cache[name] if name in self.__name_cache else None
        if result is None:
            # possible case where non-MS Word names are used, so we have to look some more.
            result = self.glossary.get_building_block(BuildingBlockGallery.StructuredDocumentTagPlaceholderText, None, name)
            if result is not None:
                # some non MSWord documents do not reuse placeholders for same sdt types, so we might encounter different names
                # for the same type of sdt placeholder.
                self.add_compatible_placeholder_to_cache(name, result)
                self.add_compatible_placeholder_to_cache(tag.sdt_type, result)

        return result

    def get_unused_custom_placeholder_name(self) -> str:
        name_start = "CustomPlaceholder_"

        custom_placeholder_name_count = 0
        for block in self.glossary:
            if block.name.startswith(name_start):
                number = formatterpal.try_parse_long(block.name[len(name_start):])
                if custom_placeholder_name_count < number:
                    custom_placeholder_name_count = number
        custom_placeholder_name_count += 1
        return name_start + str(custom_placeholder_name_count)

    @property
    def glossary(self) -> GlossaryDocument:
        # delay creation of GlossaryDocument until it is actually requested by this SdtPlaceholderManager
        if self.__glossary is None:
            if self.__main_document is not None:
                if self.__main_document.glossary_document is None:
                    self.__main_document.glossary_document = GlossaryDocument()

                self.__glossary = self.__main_document.glossary_document
            else:
                raise InvalidOperationException("Please report exception.")

        return self.__glossary

    def increment_reference(self, sdt: StructuredDocumentTag) -> None:
        if sdt.placeholder is not None:
            self.__placeholder_counter.increment_reference(sdt.placeholder.name)

    @property
    def is_glossary_empty(self) -> bool:
        return self.__glossary is None

    @staticmethod
    def is_predefined_placeholder_name(placeholderName: str) -> bool:
        return placeholderName in (
            SdtPlaceholderManager.TextPlaceholderName,
            SdtPlaceholderManager.ListboxPlaceholderName,
            SdtPlaceholderManager.DatePlaceholderName,
            SdtPlaceholderManager.BuildingBlockPlaceholderName,
        )

    @staticmethod
    def is_sdt_placeholder(block: BuildingBlock) -> bool:
        return (block.gallery == BuildingBlockGallery.StructuredDocumentTagPlaceholderText) and (
            block.type_ == BuildingBlockType.StructuredDocumentTagPlaceholderText
        )

    @property
    def placeholders_used(self) -> list[object]:
        return self.__placeholder_counter.referenced_objects

    def populate_placeholder_cache_from_glossary(self) -> None:
        for block in self.glossary:
            if block.gallery == BuildingBlockGallery.StructuredDocumentTagPlaceholderText:
                name = block.name
                if name == SdtPlaceholderManager.TextPlaceholderName:
                    self.add_text_placeholder_to_cahce(block)
                elif name == SdtPlaceholderManager.DatePlaceholderName:
                    self.add_date_placeholder_to_cache(block)
                elif name == SdtPlaceholderManager.ListboxPlaceholderName:
                    self.add_listbox_placeholder_to_cache(block)
                elif name == SdtPlaceholderManager.BuildingBlockPlaceholderName:
                    self.add_building_block_placeholder_to_cache(block)
                # there exist blocks with non-MS default, we will deal with them in GetPlaceholderByName function.

    def remove_unused_placeholders(self) -> bool:
        result = False
        for block in self.glossary.building_blocks:
            if (
                block.parent_node is not None
                and SdtPlaceholderManager.is_sdt_placeholder(block)
                and not self.__placeholder_counter.is_referenced(block.name)
            ):
                block.remove()
                result = True

        return result

    def start_reference_counter(self) -> None:
        self.__placeholder_counter.reset()


SdtPlaceholderManager._static_init()