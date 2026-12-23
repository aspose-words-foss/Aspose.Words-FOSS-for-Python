from __future__ import annotations
from aspose.words_foss.model.document.documentmerger_partial_part_1 import DocumentMerger_partial_part_1
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.document.docmergerinfocollector import DocMergerInfoCollector
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.properties import propertyname
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DocMergerInfoCollector = _lazy_import(globals(), 'DocMergerInfoCollector', 'aspose.words_foss.model.document.docmergerinfocollector', 'DocMergerInfoCollector')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    propertyname = _lazy_import(globals(), 'propertyname', 'aspose.words_foss.model.properties', 'propertyname')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class DocumentMerger(DocumentMerger_partial_part_1):
    __import_format_options: ImportFormatOptions = ImportFormatOptions()
    __import_format_options.is_merger = True
    __import_format_options.ignore_header_footer = False
    __import_format_options.ignore_text_boxes = False
    __import_format_options.keep_source_numbering = True
    __import_format_mode: ImportFormatMode = ImportFormatMode.KeepSourceFormatting

    class FieldRemoverFilter(IFieldRemoverFilter):
        def __init__(self, *fieldTypes: FieldType) -> None:
            argumentutil.check_not_null(fieldTypes, "fieldTypes")
            self.__field_types: list[FieldType] = list(fieldTypes)

        def need_replace_field_with_result(self, fieldChar: FieldChar) -> bool:
            for field_type in self.__field_types:
                if field_type == fieldChar.field_type:
                    return True
            return False

    def __init__(self, dstDoc: DocumentBase, srcDoc: DocumentBase) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        self.__info_collector: DocMergerInfoCollector = DocMergerInfoCollector()
        self.__node_importer: 'NodeImporter' = NodeImporter(
            srcDoc, dstDoc, DocumentMerger.__import_format_mode, DocumentMerger.__import_format_options)

    @property
    def dst_doc(self) -> 'Document':
        return self.__node_importer.context.dst_doc

    @staticmethod
    def ensure_no_text_box_in_last_para(doc: 'Document') -> None:
        # WORDSNET-26815 Resilience against a completely empty document.
        if doc.last_section is None:
            return

        last_para = doc.last_section.body.last_paragraph
        if last_para is None:
            return

        shape = last_para.get_child(NodeType.Shape, 0, True)
        # If there is no TextBox, or it is not vertically anchored to paragraph,
        # then nothing to do and just exit.
        if shape is None or not shape.is_text_box or shape.relative_vertical_position != RelativeVerticalPosition.Paragraph:
            return

        # To ensure TextBox is not inside a very last paragraph
        # just add extra paragraph after it.
        last_para.parent_node.append_child(Paragraph(doc))

    @staticmethod
    def is_blank(doc: 'Document') -> bool:
        if doc.first_section is None:
            return True

        # For the moment consider blank only single-section documents.
        if doc.count > 1:
            return False

        # For the moment consider as blank, if there are no any headers and footers.
        if doc.first_section.headers_footers.has_headers or doc.first_section.headers_footers.has_footers:
            return False

        if doc.first_section.body is None:
            return True

        for node in doc.first_section.body:
            node_type = node.node_type
            if node_type in (NodeType.BookmarkStart, NodeType.BookmarkEnd):
                continue
            if node_type == NodeType.Paragraph and node.is_empty_or_contains_only_cross_annotation:
                continue
            return False

        return True

    @property
    def src_doc(self) -> 'Document':
        return self.__node_importer.context.src_doc

    def update_core_properties_sdts(self) -> None:
        for sdt in self.__info_collector.core_prop_sdts:
            # For the moment we process only Title sdts.
            self.update_title_sdt(sdt)

    @staticmethod
    def update_last_paragraph(doc: 'Document') -> None:
        if doc.last_section is None or doc.last_section.body is None:
            return

        last_para = doc.last_section.body.last_paragraph
        if last_para is None or last_para.is_empty_or_contains_only_cross_annotation:
            return

        if last_para.para_pr.alignment == ParagraphAlignment.Justify:
            # A zero-size paragraph is added, so that the page layout does not have to be changed.
            # In fact, the actual height of such paragraph is 2 pixels, or 30 twips.
            hidden_para = Paragraph(doc)
            hidden_para.para_pr.space_after = 0
            hidden_para.para_pr.space_before = 0
            hidden_para.paragraph_break_run_pr.size = 0
            hidden_para.paragraph_break_run_pr.size_bi = 0
            doc.last_section.body.append_child(hidden_para)

    def update_title_sdt(self, sdt: 'StructuredDocumentTag') -> None:
        if sdt.xml_mapping.get_property_name() != propertyname.Title:
            return

        # Save current Title.
        dst_title = self.dst_doc.built_in_document_properties.title

        # Update with source document Title.
        self.dst_doc.built_in_document_properties.title = self.src_doc.built_in_document_properties.title
        sdt.xml_mapping.update_content()

        # Remove mapping to preserve updated content from any future changes.
        sdt.xml_mapping.delete()

        # Restore original Title.
        self.dst_doc.built_in_document_properties.title = dst_title