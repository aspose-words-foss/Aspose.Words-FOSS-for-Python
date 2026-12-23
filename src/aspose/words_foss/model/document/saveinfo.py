from __future__ import annotations
import typing
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.core.shapezordersorter import ShapeZOrderSorter
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
    from aspose.words_foss.model.nrx.zorderutil import z_order_to_z_index
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    ObjToIntDictionary = _lazy_import(globals(), 'ObjToIntDictionary', 'aspose.foundation.collections.auto.objtointdictionary', 'ObjToIntDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    OoxmlSaveOptions = _lazy_import(globals(), 'OoxmlSaveOptions', 'aspose.words_foss.model.saving.ooxmlsaveoptions', 'OoxmlSaveOptions')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeZOrderSorter = _lazy_import(globals(), 'ShapeZOrderSorter', 'aspose.words_foss.model.drawing.core.shapezordersorter', 'ShapeZOrderSorter')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    z_order_to_z_index = _lazy_import(globals(), 'z_order_to_z_index', 'aspose.words_foss.model.nrx.zorderutil', 'z_order_to_z_index')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.comment import Comment


class SaveInfo:
    def __init__(self, doc: Document, stream: typing.IO[bytes], fileName: str, saveOptions: SaveOptions) -> None:
        self.Document = None
        self.Stream = None
        self.SaveOptions = None
        self.AllOleObjects = MemoryStorage()
        self.EmbeddedOleObjects = MemoryStorage()
        self.HasFootnotes = False
        self.HasEndnotes = False
        self.HasOleControls = False
        self.XmlNamespaces = SortedStringListGeneric()
        self.IsSmartTagOriginated = SortedIntegerListGeneric()
        self.AttachedSchemas = SortedStringListGeneric()
        self.SmartTagTypes = SortedStringListGeneric()
        self.BookmarkNamesSet = None
        self.Shapes = IntToObjDictionary()
        self.LinkedShapeIds = HashSetGeneric()
        self.HasHtmlBlockReferences = False
        self.LinkedShapeNameConflict = False
        self.ConnectorsBody = []
        self.ConnectorsHdr = []
        self.UsedParaIdArray = [None] * int(StoryType.EndnoteContinuationSeparator)
        self.UsedRowParaIds = HashSetGeneric()
        self.UsedCommentDurableIds = HashSetGeneric()
        self.__comments_with_range = HashSetGeneric()
        self.__z_index_table = ObjToIntDictionary()
        self.__z_order_list_main = []
        self.__z_order_list_header = []
        self.__z_order_list_footer = []
        self.__shape_to_converted_office_math = None
        self.ForceShowingPlaceholder = HashSetGeneric()
        self.__file_name = None
        self.__has_paragraph_graphics_extension = False


        self.Document = doc
        self.Stream = stream
        self.__file_name = fileName
        self.SaveOptions = saveOptions

        for i in range(len(self.UsedParaIdArray)):
            self.UsedParaIdArray[i] = HashSetGeneric()

    def add_to_z_order_list(self, shape: Node, storyTypeStack: StoryTypeStack) -> None:
        parent = shape.parent_node
        if parent is None or parent.node_type != NodeType.GroupShape:
            self.get_z_order_list(storyTypeStack).append(shape)

    @property
    def file_name(self) -> str:
        return self.__file_name

    def get_original_office_math(self, shapeBase: ShapeBase) -> OfficeMath:
        if self.__shape_to_converted_office_math is not None:
            return dictionaryextension.get_value_or_null(self.__shape_to_converted_office_math, shapeBase)
        return None

    def get_shape_z_index(self, shape: ShapeBase) -> int:
        z_index = self.__z_index_table[shape]
        return 0 if ObjToIntDictionary.is_null_substitute(z_index) else z_index

    def get_z_order_list(self, storyTypeStack: StoryTypeStack) -> list[ShapeBase]:
        if storyTypeStack.is_in_footer:
            return self.__z_order_list_footer
        return self.__z_order_list_header if storyTypeStack.is_in_header else self.__z_order_list_main

    @property
    def has_embedded_ole_objects(self) -> bool:
        return self.EmbeddedOleObjects.count > 0

    @property
    def has_paragraph_graphics_extension(self) -> bool:
        return self.__has_paragraph_graphics_extension

    @has_paragraph_graphics_extension.setter
    def has_paragraph_graphics_extension(self, value: bool) -> None:
        self.__has_paragraph_graphics_extension = value

    def has_range(self, comment: "Comment") -> bool:
        return self.__comments_with_range.contains(comment)

    @property
    def is_doc_format(self) -> bool:
        return self.save_format == SaveFormat.Doc or self.save_format == SaveFormat.Dot

    @property
    def is_docx_format(self) -> bool:
        return (self.save_format == SaveFormat.Docx
                or self.save_format == SaveFormat.Docm
                or self.save_format == SaveFormat.Dotx
                or self.save_format == SaveFormat.Dotm)

    @property
    def is_flat_opc_format(self) -> bool:
        return (self.save_format == SaveFormat.FlatOpc
                or self.save_format == SaveFormat.FlatOpcMacroEnabled
                or self.save_format == SaveFormat.FlatOpcTemplate
                or self.save_format == SaveFormat.FlatOpcTemplateMacroEnabled)

    @property
    def is_legacy_format(self) -> bool:
        return (self.is_doc_format
                or self.save_format == SaveFormat.WordML
                or self.save_format == SaveFormat.Rtf)

    @property
    def is_ooxml_format(self) -> bool:
        return self.is_docx_format or self.is_flat_opc_format

    def is_pre_iso_transitional_word_format(self) -> bool:
        return ((self.is_ooxml_format and self.ooxml_compliance == OoxmlComplianceCore.Ecma376)
                or self.is_legacy_format)

    @overload
    def make_z_index_docx_style(self) -> None: ...
    @overload
    def make_z_index_docx_style(self, zOrderList: list[ShapeBase], /) -> None: ...
    def make_z_index_docx_style(self, zOrderList: list[ShapeBase] = ..., /) -> None:
        if zOrderList is ...:
            self.make_z_index_docx_style(self.__z_order_list_main)

            # WORDSNET-21517 Splitting the images in the headers and footers into two independent subgroups.
            # The Z-ordering of the images is generated for each subgroup separately.
            self.make_z_index_docx_style(self.__z_order_list_header)
            self.make_z_index_docx_style(self.__z_order_list_footer)
            return

        if len(zOrderList) == 0:
            return

        ShapeZOrderSorter.sort(zOrderList)

        # Number shapes in one pass.
        z_order = 0
        for shape in zOrderList:
            if shape.is_inline:
                continue

            self.__z_index_table.add(
                shape,
                z_order_to_z_index(z_order, shape.behind_text and (shape.markup_language != ShapeMarkupLanguage.Dml)))
            z_order += 1

    def make_z_index_html_style(self) -> None:
        self.make_z_index_vml_style(self.__z_order_list_main, 0, -1)
        self.make_z_index_vml_style(
            self.union(self.__z_order_list_header, self.__z_order_list_footer),
            -0x10000,
            -0x10001)

    @overload
    def make_z_index_rtf_style(self, zOrderList: list[ShapeBase], /) -> None: ...
    @overload
    def make_z_index_rtf_style(self) -> None: ...
    def make_z_index_rtf_style(self, zOrderList: list[ShapeBase] = ..., /) -> None:
        if zOrderList is ...:
            self.make_z_index_rtf_style(self.__z_order_list_main)
            self.make_z_index_rtf_style(self.union(self.__z_order_list_header, self.__z_order_list_footer))
            return

        if len(zOrderList) == 0:
            return

        ShapeZOrderSorter.sort(zOrderList)

        z_index = 0
        for shape in zOrderList:
            # Pseudoinline shapes in RTF seem to have a z-index, so let them through even if they are inline.
            if shape.is_inline and not shape.is_pseudo_inline:
                continue

            self.__z_index_table[shape] = z_index
            z_index += 1

    @overload
    def make_z_index_vml_style(self) -> None: ...
    @overload
    def make_z_index_vml_style(self, zOrderList: list[ShapeBase], minAboveIndex: int, maxBelowIndex: int, /) -> None: ...
    def make_z_index_vml_style(self, zOrderList: list[ShapeBase] = ..., minAboveIndex: int = ..., maxBelowIndex: int = ..., /) -> None:
        if zOrderList is ...:
            self.make_z_index_vml_style(self.__z_order_list_main, 1, -1)
            self.make_z_index_vml_style(self.union(self.__z_order_list_header, self.__z_order_list_footer), 1, -1)
            return

        if len(zOrderList) == 0:
            return

        ShapeZOrderSorter.sort(zOrderList)

        # First pass, we number shapes above text starting from minAboveIndex to (minAboveIndex + NumberOfAboveText).
        z_index = minAboveIndex
        below_text_shape_count = 0
        for shape in zOrderList:
            if shape.is_inline:
                continue

            if not shape.behind_text:
                self.__z_index_table[shape] = z_index
                z_index += 1
            else:
                below_text_shape_count += 1

        # Second pass, we number shapes below text starting from (maxBelowIndex - NumberOfBelowText + 1) to -1.
        z_index = maxBelowIndex - below_text_shape_count + 1
        for shape in zOrderList:
            if shape.is_inline:
                continue

            if shape.behind_text:
                self.__z_index_table[shape] = z_index
                z_index += 1

    @property
    def ooxml_compliance(self) -> OoxmlComplianceCore:
        save_options = self.SaveOptions if isinstance(self.SaveOptions, OoxmlSaveOptions) else None
        return OoxmlComplianceInfo.get_compliance(self.Document.compliance_info, save_options)

    @property
    def save_format(self) -> SaveFormat:
        return self.SaveOptions.save_format

    def set_has_range(self, comment: "Comment") -> None:
        self.__comments_with_range.add(comment)

    @property
    def shape_to_converted_office_math(self) -> dict[ShapeBase, OfficeMath]:
        return self.__shape_to_converted_office_math

    @shape_to_converted_office_math.setter
    def shape_to_converted_office_math(self, value: dict[ShapeBase, OfficeMath]) -> None:
        self.__shape_to_converted_office_math = value

    @staticmethod
    def union(list1: list[ShapeBase], list2: list[ShapeBase]) -> list[ShapeBase]:

        union_list = list(list1)
        for shape in list2:
            union_list.append(shape)
        return union_list