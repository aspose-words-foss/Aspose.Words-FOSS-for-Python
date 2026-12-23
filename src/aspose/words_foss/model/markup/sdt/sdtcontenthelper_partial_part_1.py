from __future__ import annotations
import re
from datetime import timezone

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import characterclassifier
    from aspose.foundation.bidi.bidialgorithm import BidiAlgorithm
    from aspose.foundation.bidi.bidirun import BidiRun
    from aspose.foundation.common import formatterpal
    from aspose.foundation.common import systempal
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.formatting import attrcollectionextension
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import DateTimeFormatting
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.bookmarks.ibookmarknode import IBookmarkNode
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    characterclassifier = _lazy_import(globals(), 'characterclassifier', 'aspose.foundation.bidi', 'characterclassifier')
    BidiAlgorithm = _lazy_import(globals(), 'BidiAlgorithm', 'aspose.foundation.bidi.bidialgorithm', 'BidiAlgorithm')
    BidiRun = _lazy_import(globals(), 'BidiRun', 'aspose.foundation.bidi.bidirun', 'BidiRun')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DateTimeFormatting = _lazy_import(globals(), 'DateTimeFormatting', 'dotnet.globalization', 'DateTimeFormatting')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    IBookmarkNode = _lazy_import(globals(), 'IBookmarkNode', 'aspose.words_foss.model.bookmarks.ibookmarknode', 'IBookmarkNode')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ImportFormatOptions = _lazy_import(globals(), 'ImportFormatOptions', 'aspose.words_foss.model.document.importformatoptions', 'ImportFormatOptions')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


def append_run_bi_di_aware(paragraph: Paragraph, run: Run) -> bool:
    if run is None:
        return False

    bidi_runs = BidiAlgorithm.apply(run.text, paragraph.para_pr.bidi)
    for bidi_run in bidi_runs:
        # Word also splits text in SDT by rtl script,
        # if there are more than one BiDi run and it is RTL.
        if (len(bidi_runs) > 1) and bidi_run.rtl:
            sub_runs = split_by_rtl_script(bidi_run.text)
            for sub_run in sub_runs:
                bidi_aware_run = Run(
                    run.document,
                    sub_run.text,
                    attrcollectionextension.clone(run.run_pr),
                )
                # Set BiDi property only if it has been changed to avoid writing of extra BiDi property.
                if bidi_aware_run.run_pr.bidi.to_bool() != sub_run.rtl:
                    bidi_aware_run.run_pr.bidi = AttrBoolEx.from_bool(sub_run.rtl)
                paragraph.append_child(bidi_aware_run)
        else:
            bidi_aware_run = Run(
                run.document,
                bidi_run.text,
                attrcollectionextension.clone(run.run_pr),
            )
            # Set BiDi property only if it has been changed to avoid writing of extra BiDi property.
            if bidi_aware_run.run_pr.bidi.to_bool() != bidi_run.rtl:
                bidi_aware_run.run_pr.bidi = AttrBoolEx.from_bool(bidi_run.rtl)
            paragraph.append_child(bidi_aware_run)

    return True


def convert_format_string(format: str) -> str:
    # Note date is converted to local time as Word does.
    # WORDSNET-10270 The "tt" custom format specifier represents the entire AM/PM designator.
    # Also, replace it case-insensitive.
    result = re.sub("AM/PM", "tt", format, flags=re.IGNORECASE)

    # WORDSNET-25629 Spec allows a case insensitive year format.
    result = result.replace("YY", "yy")

    return result


def copy_identifiers(paraFrom: Paragraph, paraTo: Paragraph) -> None:
    paraTo.para_id = paraFrom.para_id
    paraTo.text_id = paraFrom.text_id


def copy_properties(paraFrom: Paragraph, paraTo: Paragraph) -> None:
    paraTo.para_pr = attrcollectionextension.clone(paraFrom.para_pr)


def create_reference_node(sdt: StructuredDocumentTag) -> Node:
    from aspose.words_foss.model.markup.sdt import sdtcontenthelper

    # For Block, Inline and Cell remove all child nodes and replace them with a new node.
    if sdt.level == MarkupLevel.Block:
        return sdtcontenthelper.replace_children_with_paragraph(sdt)
    if sdt.level == MarkupLevel.Inline:
        return sdtcontenthelper.replace_children_with_node(sdt, Run(sdt.document))
    if sdt.level == MarkupLevel.Cell:
        # WORDSNET-21138 We need to remove all child nodes from the Cell
        # but keep the properties of the last paragraph (if it exists).
        return sdtcontenthelper.replace_children_with_paragraph(
            sdt.get_child(NodeType.Cell, 0, False)
        )
    # After WORDSNET-9813 will be fixed we can came back to implement this case.
    # MarkupLevel.Row and every other value: unknown markup level.
    raise InvalidOperationException("Unknown markup level.")


def get_last_paragraph(sdt: StructuredDocumentTag) -> Paragraph:
    # NodeCollection skips SDTs, let's find in a cycle.
    paragraph = sdt.last_child
    while paragraph is not None and (paragraph.node_type != NodeType.Paragraph):
        paragraph = paragraph.previous_sibling
    return paragraph


def get_sdt_date_display_value(sdt: StructuredDocumentTag, datetime: str, ctx: XmlMappingContext) -> str:
    field_update_culture_name = localeconverter.locale_to_docx_tag(sdt.date_display_locale)
    need_set_location = stringutil.has_chars(field_update_culture_name)

    try:
        if need_set_location:
            systempal.save_culture()
            systempal.set_culture(field_update_culture_name)

        date_display_format = convert_format_string(sdt.date_display_format)

        # Use value as date only if it's in strict Xml dateTime format otherwise render it as is.
        date_time = formatterpal.xml_to_date_time_exact(datetime)

        # DateTime.MinValue
        if date_time == type(date_time).min:
            return datetime

        # TimeZoneInfo.ConvertTime(dateTime, ctx.CustomTimeZone).ToString(dateDisplayFormat)
        converted = date_time.replace(tzinfo=timezone.utc).astimezone(ctx.CustomTimeZone).replace(tzinfo=None)
        return DateTimeFormatting.format(converted, date_display_format, None)
    finally:
        if need_set_location:
            systempal.restore_culture()


def insert_cell_row_content(sdt: StructuredDocumentTag, content: Node) -> None:
    is_row_level = (sdt.level == MarkupLevel.Row)
    is_cell_level = (sdt.level == MarkupLevel.Cell)

    if (is_row_level and nodeutil.is_row_level_node(content)) or (
        is_cell_level and nodeutil.is_cell_level_node(content)
    ):
        sdt.append_child(content)
    elif nodeutil.is_block_level_node(content):
        if is_cell_level:
            if sdt.has_child_nodes and (sdt.first_child.node_type == NodeType.Cell):
                # Use existing cell, do not create wrapper.
                wrapper = sdt.first_child
            else:
                wrapper = Cell(sdt.document)
                sdt.append_child(wrapper)
        else:
            wrapper = Row(sdt.document)
            sdt.append_child(wrapper)

        # wrap content into cell so we can put it inside row.
        if is_row_level and not nodeutil.is_cell_level_node(content):
            inner_wrapper = Cell(sdt.document)
            wrapper.append_child(inner_wrapper)
            wrapper = inner_wrapper

        wrapper.append_child(content)
    elif nodeutil.is_inline_level_node(content):
        insert_inline_node(content, sdt)
    else:
        raise InvalidOperationException("Can not insert node at this level.")


def insert_document(sdt: StructuredDocumentTag, doc: Document) -> Node:
    from aspose.words_foss.model.markup.sdt import sdtcontenthelper


    if sdt.level == MarkupLevel.Row:
        return insert_document_at_row_level(sdt, doc)

    last_para = doc.last_section.body.last_paragraph
    can_override = sdtcontenthelper.can_override_attrs(last_para)

    # AM. Some of the below comments may be not relevant due to logic changes.
    # WORDSNET-21636 Word deletes the last paragraph if it's empty, so do we.
    # WORDSNET-23213 Word treats numbered paragraphs as non-empty.
    # WORDSNET-23284 Word also doesn't remove an empty paragraph when it has some built-in style.

    # WORDSNET-22815 Microsoft has changed XmlMapping logic and now last paragraph is not deleted except
    # the case with empty document. We need to insert placeholder, that's why paragraph should be removed.
    if sdtcontenthelper.is_document_empty(doc):
        last_para.remove()

    # WORDSNET-25442 Move out SDT in case of updating inline SDT from multiline document.
    moved_out = False
    if (
        (sdt.level == MarkupLevel.Inline)
        and (sdt.sdt_type == SdtType.RichText)
        and sdtcontenthelper.is_multiline_document(doc)
    ):
        sdt.convert_to_block()
        moved_out = True
    else:
        # WORDSNET-26027 Preserve last SDT paragraph if SDT is the last child of story.
        # There is some inconsistency in Word behavior, see related tests.
        parent_story = sdt.get_ancestor(Story)
        last_sdt_para = sdt.last_child
        if not isinstance(last_sdt_para, Paragraph):
            last_sdt_para = None
        if (last_sdt_para is not None) and (sdt is parent_story.last_child):
            parent_story.insert_after(last_sdt_para, sdt)
            last_sdt_para.remove_all_children()

    # We need node inside SDT to insert document before.
    ref_node = create_reference_node(sdt)

    # If referenceNode is null, nothing to do.
    if ref_node is None:
        return None

    builder = DocumentBuilder(sdt.fetch_document())
    builder.move_to(ref_node)

    import_options = ImportFormatOptions()
    # WORDSNET-23889 Use "UseExistingLists" to avoid creating new lists each time an SDT is updated.
    import_options.use_existing_lists = True
    import_options.rename_duplicate_bookmarks = False

    # WORDSNET-27335 Update target document annotation id counter before XML mapping update.
    builder.document.update_annotation_id()

    new_node = builder.insert_document(doc, ImportFormatMode.UseDestinationStyles, import_options)

    # WORDSNET-23284 Word overrides attributes of last paragraph only when this paragraph is not deleted,
    # is not numbered and its style is not built-in.
    if is_cell_or_block_level(sdt.level) and can_override and not last_para.is_removed:
        # The SDT content now consists of 2 parts: the child nodes from the SDT xml and the referenceNode.
        # If the SDT is at the cell or block level, then the referenceNode is a Paragraph.
        # We need to set the referenceNode attributes to the last paragraph of the inserted nodes.
        para = ref_node.previous_sibling_of_type(NodeType.Paragraph)
        if not isinstance(para, Paragraph):
            para = None
        if para is not None:
            # WORDSNET-21636 Copy formatting only if there is at least one property. In other words, we do should
            # not reset formatting. Setting empty ParaPr actually is the same as remove all formatting.
            # WORDSNET-23284 Actually, there seems more complex behavior in Word. Something similar to
            # importing document with KeepSourceFormatting mode. But at the moment, we just copy attributes.
            if moved_out:
                copy_properties(ref_node, para)

            # WORDSNET-21436 Copying ParaId and TextId.
            copy_identifiers(ref_node, para)

    # WORDSNET-22091 Keep the referenceNode if the previous node is a table.
    if not isinstance(ref_node.prev_node, Table):
        # WORDSNET-23284 Word has special logic when removing reference node in a cell-level SDT.
        if sdt.level == MarkupLevel.Cell:
            if (not last_para.is_removed) and can_override:
                ref_node.remove()
        else:
            # WORDSNET-23370 Keep reference paragraph to ensure that section has at least one.
            # AM. There is total mess in which paragraph we delete or keep,
            # it could be reference or last paragraph in document being inserted,
            # sometimes we copy attributes which means we actually remove wrong paragraph, etc.
            # It feels this logic should be reconsidered and simplified.
            if not sdtcontenthelper.is_only_paragraph_in_section(ref_node):
                ref_node.remove()

    return new_node


def insert_document_at_row_level(sdt: StructuredDocumentTag, doc: Document) -> Row:
    sdt.remove_all_children()
    row = doc.get_child(NodeType.Row, 0, True)
    if not isinstance(row, Row):
        row = None

    if row is not None:
        new_row = row.clone(True)
        new_row.set_document(sdt.document)

        sdt.append_child(new_row)

        # Copy following bookmarks.
        node = row.next_sibling
        while isinstance(node, IBookmarkNode):
            new_bookmark_node = node.clone(True)
            new_bookmark_node.set_document(sdt.document)

            sdt.append_child(new_bookmark_node)

            node = node.next_sibling

    return row


def insert_inline_node(content: Node, sdt: StructuredDocumentTag) -> None:
    # Only inline content nodes is expected.
    if nodeutil.is_block_level_node(content) and not nodeutil.is_inline_level_node(content):
        raise ArgumentException("Only inline content nodes is expected.")

    paragraph = sdt.get_child(NodeType.Paragraph, 0, True)
    if paragraph is None:
        paragraph = Paragraph(sdt.document)
        sdt.append_child(paragraph)

    # WORDSNET-26045 Try to append content BiDi aware.
    content_run = content if isinstance(content, Run) else None
    if not append_run_bi_di_aware(paragraph, content_run):
        paragraph.append_child(content)


def is_cell_or_block_level(markupLevel: MarkupLevel) -> bool:
    return (markupLevel == MarkupLevel.Cell) or (markupLevel == MarkupLevel.Block)


def split_by_rtl_script(text: str) -> list[BidiRun]:
    bidi_runs: list[BidiRun] = []

    # C# counts and indexes UTF-16 code units; here each unit is one str,
    # a lone surrogate standing for a unit of a pair.
    data = text.encode("utf-16-le", "surrogatepass")
    units = [data[k:k + 2].decode("utf-16-le", "surrogatepass") for k in range(0, len(data), 2)]

    if len(units) == 0:
        return bidi_runs

    def piece(first: int, last: int) -> str:
        # The units joined back into text, a surrogate pair becoming one character.
        joined = "".join(units[first:last])
        return joined.encode("utf-16-le", "surrogatepass").decode("utf-16-le", "surrogatepass")

    is_rtl = characterclassifier.is_rtl_script(units[0])
    start = 0
    for i in range(1, len(units)):
        if characterclassifier.is_rtl_script(units[i]) == is_rtl:
            continue

        # Found text with different rtl script.
        bidi_runs.append(BidiRun(piece(start, i), 1 if is_rtl else 0))

        is_rtl = not is_rtl
        start = i

    # Proceed with very last piece of Run text.
    bidi_runs.append(BidiRun(piece(start, len(units)), 1 if is_rtl else 0))

    return bidi_runs