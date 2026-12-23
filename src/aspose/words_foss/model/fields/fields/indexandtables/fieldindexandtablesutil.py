from __future__ import annotations
import os

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil_partial_part_1 import FieldIndexAndTablesUtil_partial_part_1
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fields.indexandtables.fieldrd import FieldRD
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


class FieldIndexAndTablesUtil(FieldIndexAndTablesUtil_partial_part_1):
    MissingEntryType: int = -1
    NullEntryType: int = -2
    __empty_entry_type: int = -3
    __default_entry_font_name: str = "Calibri"
    __default_entry_font_name_bi: str = "Arial"
    __default_entry_font_size: int = 22
    __frame_attrs: list[int] = [1292, 1302, 1340, 1310, 1430, 1520, 1500, 1490, 1330, 1320, 1290, 1300, 1480, 1660]

    def __init__(self) -> None:
        # Hide from using.
        pass

    @staticmethod
    def convert_outer_inline_sdt_to_block(field: Field) -> None:
        sdt = field.start.get_ancestor(StructuredDocumentTag)

        if sdt is None:
            return

        if sdt.level != MarkupLevel.Inline:
            return

        sdt.convert_to_block()

    @staticmethod
    def create_and_insert_dummy_ref_node(builder: DocumentBuilder) -> Node:
        dummy_ref_node: Node = Run(builder.document)
        builder.current_paragraph.append_child(dummy_ref_node)
        return dummy_ref_node

    @staticmethod
    def get_document_builder(field: Field) -> DocumentBuilder:
        builder = DocumentBuilder(field.fetch_document())

        FieldIndexAndTablesUtil.move_out_inline_sdt(field)

        if FieldIndexAndTablesUtil.requires_split_result_from_trailing_nodes(field) and not FieldIndexAndTablesUtil.is_first_non_zero_length_child(field):
            # WORDSNET-9673 If field occupies more than one paragraphs, insert paragraph with attributes from first one.
            if field.separator.parent_node is not field.end.parent_node:
                builder.move_to(field.separator.parent_paragraph)
            else:
                builder.move_to(field.end)

            FieldIndexAndTablesUtil.convert_outer_inline_sdt_to_block(field)

            builder.writeln()

        builder.move_to(field.end)

        return builder

    @staticmethod
    def get_entry_type(entryType: str) -> int:
        if entryType is None:
            return FieldIndexAndTablesUtil.NullEntryType

        # We should be able to distinguish null and empty strings as they are processed differently by MS Word.
        if len(entryType) == 0:
            return FieldIndexAndTablesUtil.__empty_entry_type

        # MS Word considers only the first character of an entry type string.
        # The first UTF-16 code unit is taken; ToUpperInvariant maps one unit to one unit.
        unit = entryType[0]
        if ord(unit) > 0xFFFF:
            unit = chr(0xD800 + ((ord(unit) - 0x10000) >> 10))
        upper = unit.upper()
        if len(upper) != 1:
            upper = unit
        return ord(upper)

    @staticmethod
    def get_index_entry_type(entryType: str) -> int:
        return FieldIndexAndTablesUtil.get_entry_type(entryType)

    @staticmethod
    def __is_path_rooted(path: str) -> bool:
        if not path:
            return False
        if path[0] in ("/", "\\"):
            return True
        return len(path) >= 2 and path[1] == ":" and path[0].isalpha()

    @staticmethod
    def get_ref_doc_file_path(field: FieldRD) -> str:
        file_name = field.file_name
        if not file_name:
            return None

        document = field.fetch_document()

        if field.is_path_relative and document.original_file_name:
            if FieldIndexAndTablesUtil.__is_path_rooted(file_name):
                return file_name
            return os.path.join(os.path.dirname(document.original_file_name), file_name)

        return file_name

    @staticmethod
    def get_toc_entry_type(fieldCode: FieldCode, switchName: str) -> int:
        if not fieldCode.has_switch(switchName):
            return FieldIndexAndTablesUtil.MissingEntryType

        entry_type = fieldCode.get_switch_argument_as_string(switchName)

        return FieldIndexAndTablesUtil.get_entry_type(entry_type)

    @staticmethod
    def is_first_non_zero_length_child(field: Field) -> bool:
        start = field.start
        if not start.is_first_non_zero_length_child:
            return False

        parent = start.parent_node
        sdt = parent if isinstance(parent, StructuredDocumentTag) else None
        if sdt is None:
            return True


        return sdt.is_first_non_zero_length_child

    @staticmethod
    def move_out_inline_sdt(field: Field) -> None:
        start = field.start
        parent = start.parent_node
        sdt = parent if isinstance(parent, StructuredDocumentTag) else None
        if sdt is None:
            return


        if sdt.is_first_non_zero_length_child:
            return

        sdt.insert_next(field.start, None)

    @staticmethod
    def open_ref_document(field: FieldRD) -> Document:
        from aspose.words_foss.model.fields import fieldutil

        file_name = FieldIndexAndTablesUtil.get_ref_doc_file_path(field)
        if not file_name:
            return None

        stream = fieldutil.open_stream(file_name, field.document.resource_loading_callback)
        if stream is None:
            return None

        with stream:
            return Document(stream, None, False)

    @staticmethod
    def requires_split_result_from_trailing_nodes(field: Field) -> bool:
        field_type = field.type_
        if field_type == FieldType.FieldIndex or field_type == FieldType.FieldTOC:
            return True
        if field_type == FieldType.FieldTOA:
            return False
        raise ArgumentOutOfRangeException()

    @staticmethod
    def set_font_for_tab_stop_or_paragraph_break(document: Document, runAttrSource: IRunAttrSource) -> None:
        is_bidi_text_supported = document.field_options.is_bidi_text_supported_on_update

        if document.get_theme_internal() is not None:
            runAttrSource.set_run_attr(fontattr.NameAscii, ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi))
            runAttrSource.set_run_attr(fontattr.NameOther, ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi))

            if is_bidi_text_supported:
                runAttrSource.set_run_attr(fontattr.NameBi, ComplexFontName.from_theme(ThemeFontCore.MinorBidi))
                runAttrSource.set_run_attr(fontattr.NameFarEast, ComplexFontName.from_theme(ThemeFontCore.MinorEastAsia))
        else:
            runAttrSource.set_run_attr(fontattr.NameAscii, ComplexFontName.from_name(FieldIndexAndTablesUtil.__default_entry_font_name))
            runAttrSource.set_run_attr(fontattr.NameOther, ComplexFontName.from_name(FieldIndexAndTablesUtil.__default_entry_font_name))

            if is_bidi_text_supported:
                runAttrSource.set_run_attr(fontattr.NameBi, ComplexFontName.from_name(FieldIndexAndTablesUtil.__default_entry_font_name_bi))
                runAttrSource.set_run_attr(fontattr.NameFarEast, ComplexFontName.from_name(FieldIndexAndTablesUtil.__default_entry_font_name))

        runAttrSource.set_run_attr(fontattr.Size, FieldIndexAndTablesUtil.__default_entry_font_size)
        if is_bidi_text_supported:
            runAttrSource.set_run_attr(fontattr.SizeBi, FieldIndexAndTablesUtil.__default_entry_font_size)

        runAttrSource.set_run_attr(fontattr.NoProofing, AttrBoolEx.True_)

    @staticmethod
    def set_up_entry_paragraph(field: Field, builder: DocumentBuilder, styleIdentifier: StyleIdentifier) -> None:
        # One entry - one paragraph. Also we separate the entry paragraph from the End's parent.
        builder.move_to(field.end)
        builder.writeln()
        builder.move_to(builder.current_paragraph.previous_non_annotation_sibling)

        field_start_para_pr = attrcollectionextension.clone(field.start.parent_paragraph.para_pr)

        is_bidi_text_supported = builder.document.field_options.is_bidi_text_supported_on_update
        is_bidi_paragraph = is_bidi_text_supported and builder.paragraph_format.bidi

        # Clear paragraph format but restore BIDI.
        builder.paragraph_format.clear_formatting()
        builder.paragraph_format.style_identifier = styleIdentifier
        if is_bidi_paragraph:
            builder.paragraph_format.bidi = True

        is_bidi_paragraph_break = is_bidi_text_supported and builder.current_paragraph.paragraph_break_font.bidi

        # Clear paragraph break format but restore BIDI.
        builder.current_paragraph.paragraph_break_font.clear_formatting()
        if is_bidi_paragraph_break:
            builder.current_paragraph.paragraph_break_font.bidi = True

        # andrnosk: WORDSNET-8500 Copy frame attributes to TOC entry paragraph,
        # we have to preserve frame related attributes.
        field_start_para_pr.mirror_to(builder.current_paragraph.para_pr, *FieldIndexAndTablesUtil.__frame_attrs)