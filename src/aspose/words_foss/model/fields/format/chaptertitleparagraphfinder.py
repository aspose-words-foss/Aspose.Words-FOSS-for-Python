from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fieldparagraphfinder import FieldParagraphFinder
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.styles import styleindex
else:
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class ChapterTitleParagraphFinder(FieldParagraphFinder):
    def __init__(self, field: Field, formatSection: Section) -> None:
        super().__init__()
        self.__field: Field = field
        self.__format_section: Section = formatSection

    def confirm_paragraph(self, candidateParagraph: Paragraph) -> Paragraph:
        if candidateParagraph is None:
            return None

        return candidateParagraph if self.is_chapter_title(candidateParagraph) else None

    @overload
    @staticmethod
    def find_chapter_title_paragraph(field: Field, formatSection: Section, /) -> Paragraph: ...
    @overload
    @staticmethod
    def find_chapter_title_paragraph(self) -> Paragraph: ...
    def find_chapter_title_paragraph(field: Field = ..., formatSection: Section = ..., /) -> Paragraph:
        # One def for both overloads: an instance of the finder is the instance overload,
        # anything else is the static overload's field.
        if isinstance(field, ChapterTitleParagraphFinder):
            finder = field
            start_node = finder.get_start_node()
            if start_node is None:
                return None

            if start_node.get_ancestor(NodeType.HeaderFooter) is not None:
                return finder.find_chapter_title_paragraph_header_footer()

            return finder.find_chapter_title_paragraph_main_text(start_node)

        # Ensure that the field is being updated.

        finder = ChapterTitleParagraphFinder(field, formatSection)
        return finder.find_chapter_title_paragraph()

    def find_chapter_title_paragraph_header_footer(self) -> Paragraph:
        # MS Word does not consider bookmarks in headers/footers while PAGEREF fields' updating.
        if self.__field.type_ == FieldType.FieldPageRef:
            return None

        # MS Word 2013 and earlier versions use different algorithms of chapter title paragraph selecting
        # for headers/footers. Respect the difference.
        if self.__field.fetch_document().compatibility_options.msw_version < MsWordVersionCore.Word2013:
            return self.find_paragraph_header_footer(self.__field)

        chapter_title_paragraph = None

        # MS Word 2013 works here as follows.
        #
        # 1. Get the first paragraph in the parent section's body considering nested (i.e. inside tables, etc.)
        #    paragraphs. If it is a chapter title, return it.
        body = self.__format_section.body
        if body is not None and body.has_child_nodes:
            candidate_node = body.get_child(NodeType.Paragraph, 0, True)
            chapter_title_paragraph = self.confirm_paragraph_node(candidate_node)

        # 2. If the first paragraph of the parent section's body is not a chapter title, seek for a chapter title
        #    paragraph backward starting from the parent section exclusively (i.e. before its first body paragraph).

        # 3. If nothing is found, seek for a chapter title paragraph forward starting from the parent section
        #    inclusively, since its body may contain chapter title paragraphs after its first paragraph.
        if chapter_title_paragraph is None:
            chapter_title_paragraph = self.find_paragraph(self.__format_section, False, False)

        if chapter_title_paragraph is None:
            chapter_title_paragraph = self.find_paragraph(self.__format_section, True, True)

        return chapter_title_paragraph

    def find_chapter_title_paragraph_main_text(self, startNode: Node) -> Paragraph:
        # MS Word works here as follows.
        #
        # 1. Seek backward from the start node.
        # 2. If nothing is found, seek forward from the start node.
        result = self.find_paragraph(startNode, False, True)
        if result is None:
            result = self.find_paragraph(startNode, True, False)
        return result

    def get_start_node(self) -> Node:
        field_type = self.__field.type_
        if field_type == FieldType.FieldPage:
            return self.__field.start
        if field_type == FieldType.FieldPageRef:
            return self.__field.get_chapter_title_node()
        return None

    def is_chapter_title(self, paragraph: Paragraph) -> bool:
        # MS Word considers a paragraph to be a chapter title in the context of a concrete section,
        # if it satisfies the following conditions.
        #
        # 1. The paragraph and the section should belong to the same document.
        document = paragraph.get_ancestor(NodeType.Document)
        if document is None or document is not self.__format_section.get_ancestor(NodeType.Document):
            return False

        # 2. The paragraph should be located directly in a body story. Even paragraphs in body textboxes
        #    are not considered.
        if paragraph.get_story_ancestor(NodeType.Body) is None:
            return False

        # 3. The paragraph should have a heading style applied.
        istd = paragraph.para_pr.istd
        if not styleindex.is_heading_istd(istd):
            return False

        # 4. The paragraph's style should correspond to the section's chapter heading level.
        if self.__format_section.sect_pr.heading_level_for_chapter_final != istd:
            return False

        # 5. The paragraph should be a list item.
        if not paragraph.is_list_item_final:
            return False

        # 6. The paragraph's style should correspond to a style defined for the paragraph's list level.
        #    It seems to be a useless check but TestIndexAndTables.TestJira6554 fails without it.
        #    Use ListLabel.ListLevel to handle revisions properly.
        if paragraph.list_label.list_level_final.para_style_istd != istd:
            return False

        # WORDSNET-11170
        # 7. List item should has numberstate. For example, in some cases numberstate can be null because paragraph contains only page break
        if paragraph.list_label.number_state_final is None:
            return False

        # 8. The paragraph's list level number format should contain any level number placeholder.
        return self.number_format_has_any_level_number(paragraph)

    @property
    def is_forward_page_scan(self) -> bool:
        return False

    @staticmethod
    def number_format_has_any_level_number(paragraph: Paragraph) -> bool:
        # Use ListLabel.ListLevel to handle revisions properly.
        number_format = paragraph.list_label.list_level_final.number_format

        for c in number_format:
            if ListLevel.is_level_number_valid(ord(c)):
                return True

        return False