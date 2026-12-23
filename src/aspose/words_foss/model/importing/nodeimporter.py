from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.fileformatutil import detect_file_format
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.importing.nodeimporter_partial_part_1 import NodeImporter_partial_part_1
from aspose.words_foss.model.importing.nodeimporter_partial_part_2 import NodeImporter_partial_part_2
from aspose.words_foss.model.importing.nodeimporter_partial_part_3 import NodeImporter_partial_part_3
from aspose.words_foss.model.importing.nodeimporter_partial_part_4 import NodeImporter_partial_part_4
from aspose.words_foss.model.importing.nodeimporter_partial_part_5 import NodeImporter_partial_part_5
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.caseinsensitivehashset import CaseInsensitiveHashSet
    from aspose.foundation.io import streamutil
    from aspose.foundation.xml import xmlutilpal
    from aspose.words_foss.model.markup.customxmlpartcollection import CustomXmlPartCollection
    from aspose.words_foss.model.markup.customxmlutil import extract_xml_nodes
    from aspose.words_foss.model.markup.customxmlutil import get_overall_inner_text
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.importing.formattingdifferencecalculator import FormattingDifferenceCalculator
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    CaseInsensitiveHashSet = _lazy_import(globals(), 'CaseInsensitiveHashSet', 'aspose.foundation.collections.caseinsensitivehashset', 'CaseInsensitiveHashSet')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    CustomXmlPartCollection = _lazy_import(globals(), 'CustomXmlPartCollection', 'aspose.words_foss.model.markup.customxmlpartcollection', 'CustomXmlPartCollection')
    extract_xml_nodes = _lazy_import(globals(), 'extract_xml_nodes', 'aspose.words_foss.model.markup.customxmlutil', 'extract_xml_nodes')
    get_overall_inner_text = _lazy_import(globals(), 'get_overall_inner_text', 'aspose.words_foss.model.markup.customxmlutil', 'get_overall_inner_text')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormattingDifferenceCalculator = _lazy_import(globals(), 'FormattingDifferenceCalculator', 'aspose.words_foss.model.importing.formattingdifferencecalculator', 'FormattingDifferenceCalculator')
    ImportContext = _lazy_import(globals(), 'ImportContext', 'aspose.words_foss.model.importing.importcontext', 'ImportContext')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')

if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping


class NodeImporter(NodeImporter_partial_part_1, NodeImporter_partial_part_2, NodeImporter_partial_part_3, NodeImporter_partial_part_4, NodeImporter_partial_part_5):
    __go_back_bookmark: str = "_GoBack"

    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode, /) -> None: ...
    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions, /) -> None: ...
    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, context: ImportContext, /) -> None: ...
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode | ImportContext, importFormatOptions: ImportFormatOptions = ..., /) -> None:
        if isinstance(importFormatMode, ImportContext):
            context = importFormatMode
        elif importFormatOptions is ...:
            context = ImportContext(srcDoc, dstDoc, importFormatMode)
        else:
            context = ImportContext(srcDoc, dstDoc, importFormatMode, importFormatOptions)

        self.__imported_shapes: IntToObjDictionary[ShapeBase] = IntToObjDictionary()
        self.__dml_txbx_by_txbx_id: IntToObjDictionary[ShapeBase] = IntToObjDictionary()
        self.__dml_linked_txbx_by_lnk_id: IntToObjDictionary[SortedIntegerListGeneric[ShapeBase]] = IntToObjDictionary()
        self.__bookmark_names_cache: CaseInsensitiveHashSet = None
        self.__bookmark_names_translation_table: dict[str, str] = {}
        self.__go_back_bookmark_starts: list[BookmarkStart] = []
        self.__go_back_bookmark_ends: list[BookmarkEnd] = []
        self.__is_topmost_node_included: bool = False
        self.__is_apply_formatting_difference: bool = False
        self.__max_dst_z_order: int = -2147483648

        if srcDoc is None:
            raise ArgumentNullException("srcDoc")
        if dstDoc is None:
            raise ArgumentNullException("dstDoc")

        self.__context: ImportContext = context

        self.copy_theme_no_override()

        dstDoc.font_infos.merge(srcDoc.font_infos)

        self.__formatting_difference_calculator: FormattingDifferenceCalculator = FormattingDifferenceCalculator(self.__context)

    @staticmethod
    def __is_citation_sources(xml_document) -> bool:
        root = xml_document.getroot()
        return root is not None and root.xpath("name()") == CustomXmlPartCollection.CitationSourcesElementName

    @staticmethod
    def append_citations(dstCitations: CustomXmlPart, srcCitations: CustomXmlPart) -> None:
        with MemoryStream(dstCitations.data) as dst_stream:
            dst_xml = xmlutilpal.load_xml(dst_stream, True)
            if not NodeImporter.__is_citation_sources(dst_xml):
                return

            with MemoryStream(srcCitations.data) as src_stream:
                src_xml = xmlutilpal.load_xml(src_stream, True)
                if not NodeImporter.__is_citation_sources(src_xml):
                    return

                src_root = src_xml.getroot()
                dst_root = dst_xml.getroot()

                if src_root.text:
                    if len(dst_root) > 0:
                        dst_root[-1].tail = (dst_root[-1].tail or "") + src_root.text
                    else:
                        dst_root.text = (dst_root.text or "") + src_root.text

                for src_node in src_root:
                    dst_root.append(copy.deepcopy(src_node))

                dst_data = MemoryStream()
                xmlutilpal.save_xml(dst_xml, dst_data)
                dstCitations.data = streamutil.copy_stream_to_byte_array(dst_data)

    @property
    def bookmark_names(self) -> CaseInsensitiveHashSet:
        if self.__bookmark_names_cache is None:
            # WORDSNET-26114 Compare case insensitive.
            self.__bookmark_names_cache = CaseInsensitiveHashSet()

            # WORDSNET-25817 Improved bookmark handling.
            bookmark_ends: dict[str, BookmarkEnd] = {}
            for bookmark_end in self.__context.dst_doc.get_child_nodes(NodeType.BookmarkEnd, True):
                bookmark_ends[bookmark_end.name] = bookmark_end

            for bookmark_start in self.__context.dst_doc.get_child_nodes(NodeType.BookmarkStart, True):
                # Do not add incomplete bookmarks.
                if bookmark_start.name in bookmark_ends:
                    self.__bookmark_names_cache.add(bookmark_start.name)

        return self.__bookmark_names_cache

    @staticmethod
    def contains_flat_opc(xmlPart: CustomXmlPart, xmlMapping: XmlMapping) -> bool:
        xml_nodes = extract_xml_nodes(xmlPart.data, xmlMapping.x_path, xmlMapping.prefix_mappings, None, None)
        if len(xml_nodes) > 0:
            new_content = get_overall_inner_text(xml_nodes)
            if stringutil.has_chars(new_content) and "<pkg:package" in new_content:
                with MemoryStream(Encoding.UTF8.get_bytes(new_content)) as stream:
                    lf = detect_file_format(stream).load_format
                    return lf != LoadFormat.Unknown and lf != LoadFormat.Text
        return False

    @property
    def context(self) -> ImportContext:
        return self.__context

    def copy_theme_no_override(self) -> None:
        src_doc = self.__context.src_doc
        # If src document is not a main document, then there is no theme to copy.
        if not isinstance(src_doc, Document):
            return

        # If dst document is not a main document, there is nowhere to copy the theme to.
        dst_doc = self.__context.dst_doc
        if not isinstance(dst_doc, Document):
            return

        if src_doc.get_theme_internal() is not None and dst_doc.get_theme_internal() is None:
            dst_doc.set_theme_internal(src_doc.get_theme_internal().clone())

    @staticmethod
    def get_xml_parts_with_matching_xml_mapping(dstCollection: CustomXmlPartCollection, xmlMapping: XmlMapping) -> list[CustomXmlPart]:
        xml_parts: list[CustomXmlPart] = []
        for xml_part in dstCollection:
            if len(extract_xml_nodes(xml_part.data, xmlMapping.x_path, xmlMapping.prefix_mappings, None, None)) > 0:
                xml_parts.append(xml_part)
        return xml_parts

    @staticmethod
    def is_contains_only_empty_runs_or_cross_annotation(para: Paragraph) -> bool:
        for node in para.get_child_nodes(NodeType.Any, False):
            if not is_cross_structure_annotation(node) and node.node_type != NodeType.Run:
                return False

            if node.node_type == NodeType.Run:
                run = node
                if stringutil.has_chars(run.text):
                    return False

        return True

    @staticmethod
    def is_empty_citation_collection(citations: CustomXmlPart) -> bool:
        if citations is None:
            return True

        with MemoryStream(citations.data) as stream:
            xml_document = xmlutilpal.load_xml(stream, True)
            if not NodeImporter.__is_citation_sources(xml_document):
                return True

            root = xml_document.getroot()
            return len(root) == 0 and not root.text

    @property
    def max_dst_z_order(self) -> int:
        if self.__max_dst_z_order == -2147483648:
            self.__max_dst_z_order = 0
            shapes = self.context.dst_doc.get_child_nodes([NodeType.Shape, NodeType.GroupShape], True)
            for shape in shapes:
                z_order = shape.z_order
                if z_order > self.__max_dst_z_order:
                    self.__max_dst_z_order = z_order

        return self.__max_dst_z_order


from inspect import getattr_static as _static

NodeImporter.__init__ = _api.keywords(_static(NodeImporter, '__init__'), False, [['srcDoc', 'dstDoc', 'importFormatMode'], ['srcDoc', 'dstDoc', 'importFormatMode', 'importFormatOptions'], ['srcDoc', 'dstDoc', 'context']])
