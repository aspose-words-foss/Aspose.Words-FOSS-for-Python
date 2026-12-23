from __future__ import annotations
import sys

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')


class FieldIndexAndTablesUtil_partial_part_1:
    @staticmethod
    def add_tab_stop_to_entry_paragraph(paragraph: Paragraph, position: float, alignment: TabAlignment, leader: TabLeader) -> None:
        # All TOCN styles are auto redefined, but AW does not support this feature at the moment.
        # We will do that ourselves if needed.
        entry_paragraph_format = paragraph.paragraph_format
        tab_stop = entry_paragraph_format.style.paragraph_format.tab_stops[position]
        if tab_stop is None or tab_stop.is_clear:
            entry_paragraph_format.tab_stops.add(position, alignment, leader)

    @staticmethod
    def ensure_entry_paragraph_tab_stop(builder: DocumentBuilder, sourceParagraph: Paragraph) -> None:
        if FieldIndexAndTablesUtil_partial_part_1.is_inside_floating_table(builder.current_paragraph):
            return

        if FieldIndexAndTablesUtil_partial_part_1.extract_right_tab_stop(builder.current_paragraph) is not None:
            return

        section = builder.current_section
        columns_count = section.sect_pr.columns_count

        # WORDSNET-8152 Use ContentWidth instead of PageWidth - (LeftMargin + RightMargin)
        # because it takes into account a Gutter.
        content_width = section.page_setup.content_width
        tab_stop_position = content_width
        if columns_count > 1:
            # WORDSNET-8457 If the parent section has multiple columns, we need to consider spaces between them and
            # distribute available content width between the columns equally.
            columns_spacing = convertutilcore.twip_to_point(section.sect_pr.columns_spacing)
            tab_stop_position = (content_width - columns_spacing * (columns_count - 1)) / columns_count

        # WORDSNET-12456 The first paragraph's tab leader determines TOC's tab leaders.
        stop = FieldIndexAndTablesUtil_partial_part_1.extract_right_tab_stop(sourceParagraph)
        leader = stop.leader if stop is not None else TabLeader.Dots

        tab_stop_position -= 0.5  # MS Word does it.

        FieldIndexAndTablesUtil_partial_part_1.add_tab_stop_to_entry_paragraph(
            builder.current_paragraph, tab_stop_position, TabAlignment.Right, leader)

    @staticmethod
    def ensure_toc_entry_tab_stop(run: Run, entryLevel: int, isTableOfFigures: bool) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
        from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector

        node_range = NodeRange(run.parent_paragraph.first_child, True, run, False)
        text = NodeTextCollector.get_text(node_range, True)

        tab_stop_position = FieldIndexAndTablesUtil_partial_part_1.get_tab_stop_position(
            run.fetch_document(), run.font, text, entryLevel, isTableOfFigures)

        if not mathutil.is_min_value(tab_stop_position):
            FieldIndexAndTablesUtil_partial_part_1.add_tab_stop_to_entry_paragraph(
                run.parent_paragraph, tab_stop_position, TabAlignment.Left, TabLeader.None_)

        FieldIndexAndTablesUtil.set_font_for_tab_stop_or_paragraph_break(run.fetch_document(), run)

    @staticmethod
    def extract_right_tab_stop(paragraph: Paragraph) -> TabStop:
        if paragraph is None:
            return None

        para_pr = paragraph.get_expanded_para_pr(ParaPrExpandFlags.Normal)
        stops = para_pr.tab_stops

        if stops is None:
            return None

        if stops.count == 0:
            return None

        if stops[stops.count - 1].alignment != TabAlignment.Right:
            return None

        return stops[stops.count - 1]

    @staticmethod
    def get_default_tab_stop_position(entryLevel: int, paddingPosition: float, document: Document) -> float:
        max_entry_level = 9

        paragraph_format = FieldIndexAndTablesUtil_partial_part_1.get_paragraph_format_for_level(
            entryLevel, document, False)

        first_line_indent = paragraph_format.first_line_indent
        left_indent = paragraph_format.left_indent

        padding_width2 = (left_indent - paddingPosition) if first_line_indent < 0 else 0.0

        padding_width = 0.0
        if padding_width2 > 0:
            padding_width = padding_width2

        if padding_width > 0:
            return paddingPosition + padding_width

        if entryLevel < max_entry_level:
            next_level_paragraph_format = FieldIndexAndTablesUtil_partial_part_1.get_paragraph_format_for_level(
                entryLevel + 1, document, False)
            next_level_indent = next_level_paragraph_format.left_indent
            if next_level_indent - paddingPosition > 0:
                return next_level_indent

            return FieldIndexAndTablesUtil_partial_part_1.get_default_tab_stop_position(
                entryLevel + 1, paddingPosition, document)

        return paddingPosition

    @staticmethod
    def get_paragraph_format_for_level(entryLevel: int, document: Document, isTableOfFigures: bool) -> ParagraphFormat:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc import FieldToc

        default_toc_entry_left_indent_step = 11.0

        style_identifier = FieldToc.get_style_identifier_for_level(entryLevel, isTableOfFigures)
        style = document.styles.get_by_sti(style_identifier, False)

        if style is not None:
            # WORDSNET-16347 Take into account base styles.
            para_pr = style.get_expanded_para_pr(ParaPrExpandFlags.Normal)
            return ParagraphFormat(para_pr, document.styles)

        # Correct built-in TOC styles to make the TOC look like updated by Word 2010.
        style = document.styles.built_in_styles[style_identifier]
        style_para_pr = attrcollectionextension.clone(style.para_pr)
        paragraph_format = ParagraphFormat(style_para_pr, document.styles)
        paragraph_format.left_indent = (entryLevel - 1) * default_toc_entry_left_indent_step

        return paragraph_format

    @staticmethod
    def get_tab_stop_position(document: Document, font: Font, text: str, level: int, isTableOfFigures: bool) -> float:
        min_indent_padding_width = 11.0
        min_hanging_padding_width = 4.0

        drawing_font = document.font_provider.fetch_dr_font(font.name, font.size, font.font_style)

        list_label_width = drawing_font.get_text_width_points(text)

        paragraph_format = FieldIndexAndTablesUtil_partial_part_1.get_paragraph_format_for_level(
            level, document, isTableOfFigures)

        first_line_indent = paragraph_format.first_line_indent
        left_indent = paragraph_format.left_indent
        padding_position = left_indent + first_line_indent + list_label_width

        is_hanging = first_line_indent < 0

        tab_stop_position = FieldIndexAndTablesUtil_partial_part_1.get_tab_stop_position_from_toc_style(
            padding_position, paragraph_format)

        if mathutil.is_min_value(tab_stop_position):
            padding_position += (min_indent_padding_width if not is_hanging else min_hanging_padding_width)

            tab_stop_position = FieldIndexAndTablesUtil_partial_part_1.get_default_tab_stop_position(
                level, padding_position, document)

        # WORDSNET-18715 Paragraph hanging aware
        if is_hanging and mathutil.is_less_or_equal(tab_stop_position, -first_line_indent):
            return -sys.float_info.max

        return tab_stop_position

    @staticmethod
    def get_tab_stop_position_from_toc_style(paddingPosition: float, paragraphFormat: ParagraphFormat) -> float:
        first_line_indent = paragraphFormat.first_line_indent
        left_indent = paragraphFormat.left_indent

        padding_width2 = (left_indent - paddingPosition) if first_line_indent < 0 else 0.0

        para_tab_stops = paragraphFormat.tab_stops
        tab_stop = para_tab_stops.after(paddingPosition)

        consider_use_toc_style_tab_stop = (tab_stop is not None) and (tab_stop.alignment == TabAlignment.Left)

        if consider_use_toc_style_tab_stop:
            padding_width = tab_stop.position - paddingPosition

            if (padding_width2 > 0) and (padding_width2 < padding_width):
                padding_width = padding_width2

            if padding_width > 0:
                return paddingPosition + padding_width

        return -sys.float_info.max

    @staticmethod
    def is_inside_floating_table(paragraph: Paragraph) -> bool:
        table = paragraph.parent_table
        if table is None:
            return False

        return table.is_floating