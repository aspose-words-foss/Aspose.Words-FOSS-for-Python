from __future__ import annotations

import unicodedata
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fields.indexandtables.toc.hiddenparagraphtocentry import HiddenParagraphTocEntry
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentry import ParagraphTocEntry
    from aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentryinfo import ParagraphTocEntryInfo
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HiddenParagraphTocEntry = _lazy_import(globals(), 'HiddenParagraphTocEntry', 'aspose.words_foss.model.fields.fields.indexandtables.toc.hiddenparagraphtocentry', 'HiddenParagraphTocEntry')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    LevelRange = _lazy_import(globals(), 'LevelRange', 'aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange', 'LevelRange')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParagraphTocEntry = _lazy_import(globals(), 'ParagraphTocEntry', 'aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentry', 'ParagraphTocEntry')
    ParagraphTocEntryInfo = _lazy_import(globals(), 'ParagraphTocEntryInfo', 'aspose.words_foss.model.fields.fields.indexandtables.toc.paragraphtocentryinfo', 'ParagraphTocEntryInfo')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fields.numbering.fieldseq import FieldSeq
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph


class TocEntryExtractor_partial_part_1:
    def add_hidden_paragraph_toc_entry(self, paragraph: Paragraph, level: int) -> None:
        self._TocEntryExtractor__toc_entries.append(HiddenParagraphTocEntry(paragraph, level))

    def add_paragraph_toc_entry(self, paragraph: Paragraph, entryInfo: ParagraphTocEntryInfo) -> None:
        options = self._TocEntryExtractor__toc_entry_extractor_options

        first_child = entryInfo.first_child
        if (first_child is not None) or entryInfo.is_empty_toc_entry:
            first_node = first_child
        else:
            first_node = paragraph.first_non_markup_descendant

        last_child = entryInfo.last_child
        if (last_child is not None) or entryInfo.is_empty_toc_entry:
            last_node = last_child
        else:
            last_node = paragraph.last_non_markup_descendant

        is_first_node_met = False
        is_toc_end_met = False
        is_paragraph_part_added = False

        if (first_node is not None) and (last_node is not None):
            node_range = NodeRange(first_node, last_node)
            for node in node_range:
                if node is first_node:
                    is_first_node_met = True

                if node is options.end:
                    is_toc_end_met = True

                if (node is options.start) and (node is not first_node) and is_first_node_met:
                    self.add_paragraph_toc_entry_core(
                        paragraph, entryInfo.level, first_node, options.start.previous_sibling)
                    is_paragraph_part_added = True
                elif (node is last_node) and (node is not options.end) and is_toc_end_met:
                    self.add_paragraph_toc_entry_core(
                        paragraph, entryInfo.level, options.end.next_sibling, last_node)
                    is_paragraph_part_added = True

        if not is_paragraph_part_added:
            self.add_paragraph_toc_entry_core(paragraph, entryInfo)

    @overload
    def add_paragraph_toc_entry_core(self, paragraph: Paragraph, entryInfo: ParagraphTocEntryInfo, /) -> None: ...
    @overload
    def add_paragraph_toc_entry_core(self, paragraph: Paragraph, entryLevel: int, firstNode: Node, lastNode: Node, /) -> None: ...
    def add_paragraph_toc_entry_core(self, paragraph: Paragraph, entryInfo: ParagraphTocEntryInfo | int, firstNode: Node = ..., lastNode: Node = ..., /) -> None:
        if isinstance(entryInfo, int):
            self.add_paragraph_toc_entry_core(
                paragraph, ParagraphTocEntryInfo(entryInfo, firstNode, lastNode))
            return

        self._TocEntryExtractor__toc_entries.append(ParagraphTocEntry(paragraph, entryInfo))

    def add_paragraph_toc_entry_from_level(self, paragraph: Paragraph, level: int) -> bool:
        if not LevelRange.is_level_valid(level):
            return False

        toc_entry_info = self.get_toc_entry_info_bookmark_range_aware(paragraph, level)
        if toc_entry_info is None:
            return False

        self.add_toc_entry_for_paragraph(paragraph, toc_entry_info)

        return True

    def add_toc_entries_from_heading_style(self, paragraph: Paragraph) -> bool:
        if not self.can_use_heading_style():
            return False

        options = self._TocEntryExtractor__toc_entry_extractor_options

        # WORDSNET-19435 Skip if the \\u switch is specified and paragraph outline level is body text.
        if options.use_paragraph_outline_level:
            outline_level = self.get_paragraph_level_from_outline_level(paragraph)
            if outline_level == LevelRange.InvalidLevel:
                return False

        # Get outline level from paragraph.
        level = self.get_paragraph_level_from_style(paragraph)
        if not options.heading_level_range.is_in_range(level):
            return False

        return self.add_paragraph_toc_entry_from_level(paragraph, level)

    def add_toc_entry_for_paragraph(self, paragraph: Paragraph, entryInfo: ParagraphTocEntryInfo) -> None:
        options = self._TocEntryExtractor__toc_entry_extractor_options

        # WORDSNET-14226 MS Word does not use paragraphs inside tables in PDF bookmarks.
        if options.skip_tables and (paragraph.get_ancestor(NodeType.Table) is not None):
            return

        if self._TocEntryExtractor__last_paragraph is paragraph:
            return

        self._TocEntryExtractor__last_paragraph = paragraph

        if self.is_inside_field_code:
            self.add_hidden_paragraph_toc_entry(paragraph, entryInfo.level)
        else:
            self.add_paragraph_toc_entry(paragraph, entryInfo)

    def add_toc_entry_from_custom_style(self, paragraph: Paragraph) -> bool:
        # Check if the paragraph has one of the specified custom styles.
        if not self.can_use_custom_style():
            return False

        options = self._TocEntryExtractor__toc_entry_extractor_options
        level = options.get_level_for_custom_style(
            paragraph,
            paragraph.get_paragraph_style(RevisionsView.Final))

        return self.add_paragraph_toc_entry_from_level(paragraph, level)

    def add_toc_entry_from_outline_level(self, paragraph: Paragraph) -> bool:
        options = self._TocEntryExtractor__toc_entry_extractor_options

        if not options.use_paragraph_outline_level:
            return False

        if options.are_custom_styles_specified and not options.is_heading_level_range_specified:
            return False

        level = self.get_paragraph_level_from_outline_level(paragraph)
        if not options.heading_level_range.is_in_range(level):
            return False

        return self.add_paragraph_toc_entry_from_level(paragraph, level)

    def can_use_custom_style(self) -> bool:
        return self._TocEntryExtractor__toc_entry_extractor_options.are_custom_styles_specified

    def can_use_heading_style(self) -> bool:
        options = self._TocEntryExtractor__toc_entry_extractor_options

        # Not included if table of figures.
        if options.is_table_of_figures and not options.is_heading_level_range_specified:
            return False

        # Bail out if nothing to do.
        if options.are_custom_styles_specified and not options.is_heading_level_range_specified:
            return False

        return True

    @staticmethod
    def get_captionless_figure_entry_first_node(field: Field) -> Node:
        node = TocEntryExtractor_partial_part_1.get_next_sibling_empty_run_aware(field)

        if not isinstance(node, Run):
            return node
        run = node

        if not stringutil.is_punctuation_mark(run.text[0]):
            return run

        return run if run.split_before(1) is not None else run.next_sibling

    @staticmethod
    def get_next_sibling_empty_run_aware(field: Field) -> Node:
        current = field.end.next_sibling
        while current is not None:
            if nodeutil.is_cross_structure_annotation(current):
                current = current.next_sibling
                continue

            if current.node_type != NodeType.Run:
                return current

            if len(current.text) != 0:
                return current

            current = current.next_sibling

        return None

    def get_paragraph_level_from_linked_style(self, inline: IInline, paragraph: Paragraph, resolveHeadingStyle: bool, resolveCustomStyle: bool) -> int:
        run_pr = inline.run_pr_i_inline
        styles = inline.document_i_inline.styles
        style = styles.fetch_by_istd(run_pr.istd, styleindex.DefaultParagraphFont)
        linked_style = styles.get_by_istd(style.linked_istd, False)

        if linked_style is None:
            return LevelRange.InvalidLevel

        options = self._TocEntryExtractor__toc_entry_extractor_options

        if resolveHeadingStyle:
            level = self.get_paragraph_level_from_style(linked_style)
            if options.heading_level_range.is_in_range(level):
                return level

        if resolveCustomStyle:
            return options.get_level_for_custom_style(paragraph, linked_style)

        return LevelRange.InvalidLevel

    @overload
    @staticmethod
    def get_paragraph_level_from_outline_level(paragraph: Paragraph, /) -> int: ...
    @overload
    @staticmethod
    def get_paragraph_level_from_outline_level(outlineLevel: OutlineLevel, /) -> int: ...
    @staticmethod
    def get_paragraph_level_from_outline_level(paragraph: Paragraph | OutlineLevel, /) -> int:
        if isinstance(paragraph, OutlineLevel):
            outline_level = paragraph
        else:
            # We don't use ParagraphFormat facade because there is no "Final" analog for the ParagraphFormat.OutlineLevel property.
            outline_level = OutlineLevel(
                paragraph.fetch_para_attr(paraattr.OutlineLevel, RevisionsView.Final))

        if outline_level == OutlineLevel.Level1:
            return 1
        if outline_level == OutlineLevel.Level2:
            return 2
        if outline_level == OutlineLevel.Level3:
            return 3
        if outline_level == OutlineLevel.Level4:
            return 4
        if outline_level == OutlineLevel.Level5:
            return 5
        if outline_level == OutlineLevel.Level6:
            return 6
        if outline_level == OutlineLevel.Level7:
            return 7
        if outline_level == OutlineLevel.Level8:
            return 8
        if outline_level == OutlineLevel.Level9:
            return 9
        return LevelRange.InvalidLevel

    @overload
    @staticmethod
    def get_paragraph_level_from_style(paragraph: Paragraph, /) -> int: ...
    @overload
    @staticmethod
    def get_paragraph_level_from_style(style: Style, /) -> int: ...
    @staticmethod
    def get_paragraph_level_from_style(paragraph: Paragraph | Style, /) -> int:
        if isinstance(paragraph, Style):
            style = paragraph
        else:
            style = paragraph.get_paragraph_style(RevisionsView.Final)

        if style.paragraph_format is None:
            return LevelRange.InvalidLevel

        return TocEntryExtractor_partial_part_1.get_paragraph_level_from_outline_level(
            style.paragraph_format.outline_level)

    def get_toc_entry_info_bookmark_range_aware(self, paragraph: Paragraph, level: int) -> ParagraphTocEntryInfo:
        if not LevelRange.is_level_valid(level):
            return None

        if self._TocEntryExtractor__is_bookmark_range_started:
            return ParagraphTocEntryInfo(level)

        # Actually, range can start deeper in a composite node. There is a CR for that: 4930.
        range_bookmark = self._TocEntryExtractor__range_bookmark
        if range_bookmark is None:
            return None

        if not self.is_bookmark_starts_in_the_beginning_of_paragraph(paragraph, range_bookmark.bookmark_start):
            return None

        return ParagraphTocEntryInfo(level, range_bookmark.bookmark_start, None)

    @staticmethod
    def is_bookmark_starts_in_the_beginning_of_paragraph(paragraph: Paragraph, bookmarkStart: BookmarkStart) -> bool:
        if not bookmarkStart.is_ancestor_node(paragraph):
            return False

        node = bookmarkStart
        while node is not paragraph:
            while node.previous_sibling is not None:
                node = node.previous_sibling
                if isinstance(node, IInline):
                    run = node if isinstance(node, Run) else None
                    if (run is not None) and (run.text == controlchar.PageBreak):
                        break

                    return False
            node = node.parent_node

        return True

    @staticmethod
    def is_text_char(c: str) -> bool:
        if c in (controlchar.PageBreakChar, controlchar.ColumnBreakChar):
            return False

        # char.IsWhiteSpace: \t \n \v \f \r, U+0085, and the space, line and paragraph separators.
        is_white_space = (c in ("\t", "\n", "\v", "\f", "\r", "\x85")) or (
            unicodedata.category(c) in ("Zs", "Zl", "Zp"))
        return not is_white_space

    @staticmethod
    def is_toc_entry_start_candidate(run: Run) -> bool:
        for c in run.text:
            # WORDSNET-26724 Skip leading spaces and breaks, with any style.
            if not TocEntryExtractor_partial_part_1.is_text_char(c):
                continue

            # WORDSNET-20677 Skip hidden runs.
            if run.is_hidden_or_deleted:
                continue

            return True

        return False

    def process_field_seq(self, field: FieldSeq) -> None:
        options = self._TocEntryExtractor__toc_entry_extractor_options
        if not options.is_table_of_figures:
            return

        if not self.is_table_of_figures_entry(field):
            return

        paragraph = field.start.parent_paragraph

        if not options.captionless_table_of_figures_label:
            first_node = paragraph.first_child
        else:
            first_node = self.get_captionless_figure_entry_first_node(field)
        last_node = paragraph.last_child

        if first_node is not None:
            entry = ParagraphTocEntryInfo(1, first_node, last_node)
        else:
            entry = ParagraphTocEntryInfo.EmptyTocEntryInfoInstance

        self.add_toc_entry_for_paragraph(paragraph, entry)