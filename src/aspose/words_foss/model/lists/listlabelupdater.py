from __future__ import annotations

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.lists.listitemprocessor import ListItemProcessor
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listnumbergenerator import ListNumberGenerator
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    FieldNumListLabelUpdater = _lazy_import(globals(), 'FieldNumListLabelUpdater', 'aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater', 'FieldNumListLabelUpdater')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ListNumberGenerator = _lazy_import(globals(), 'ListNumberGenerator', 'aspose.words_foss.model.lists.listnumbergenerator', 'ListNumberGenerator')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class ListLabelUpdater(ListItemProcessor):

    class ParagraphProcessingState:

        def __init__(self, paragraph: Paragraph) -> None:
            self.__is_processed: bool = False
            self.__paragraph: Paragraph = paragraph

        @property
        def is_processed(self) -> bool:
            return self.__is_processed

        @is_processed.setter
        def is_processed(self, value: bool) -> None:
            self.__is_processed = value

        @property
        def paragraph(self) -> Paragraph:
            return self.__paragraph

    def __init__(self, doc: Document, revisionsView: RevisionsView) -> None:
        super().__init__()
        self.__field_chars: list[FieldChar] = []
        self.__number_generator_stack: list[ListNumberGenerator] = []
        self.__current_paragraphs: list[ListLabelUpdater.ParagraphProcessingState] = []
        self.__occured_list_ids: list[int] = []
        self.__has_revisions: bool = False
        self.__revisions_view: RevisionsView = revisionsView
        self.__field_num_list_label_updater: FieldNumListLabelUpdater = FieldNumListLabelUpdater(doc)
        # Some of the list number generators may stay unused for simple documents,
        # but creating a ListNumberGenerator is cheap.
        self.__list_number_generators: list[ListNumberGenerator] = [
            ListNumberGenerator() for _ in range(ListItemProcessor._number_of_areas)
        ]
        self.__body_list_number_generator: ListNumberGenerator = self.__list_number_generators[
            int(ListItemProcessor.ListNumberingArea.Body)
        ]

    @property
    def current_field_char(self) -> FieldChar:
        return self.__field_chars[-1] if self.is_in_field else None

    @property
    def current_number_generator(self) -> ListNumberGenerator:
        return self.__number_generator_stack[-1]

    @property
    def current_paragraph(self) -> Paragraph:
        return self.__current_paragraphs[-1].paragraph

    @property
    def has_current_number_generator(self) -> bool:
        return len(self.__number_generator_stack) > 0

    @property
    def is_current_paragraph_processed(self) -> bool:
        return self.__current_paragraphs[-1].is_processed

    @is_current_paragraph_processed.setter
    def is_current_paragraph_processed(self, value: bool) -> None:
        self.__current_paragraphs[-1].is_processed = value

    @property
    def is_in_field(self) -> bool:
        return len(self.__field_chars) > 0

    @property
    def is_in_topmost_field_result(self) -> bool:
        # We are in the field result if the field separator is at the top of the stack.
        # WORDSNET-18309: Count == 2 means we are in the topmost field result.
        return (len(self.__field_chars) == 2) and (
            self.current_field_char.node_type == NodeType.FieldSeparator
        )

    def on_numbering_area_end(self) -> None:
        self.pop_number_generator()

    def on_numbering_area_start(self, area: ListItemProcessor.ListNumberingArea) -> None:
        self.push_number_generator(area)

    def pop_number_generator(self) -> None:
        self.__number_generator_stack.pop()
        if self.has_current_number_generator:
            self.__field_num_list_label_updater.process_area(self.current_number_generator)

    def process_paragraph(self) -> None:
        if self.is_current_paragraph_processed:
            return

        # WORDSNET-18309: When in a field, update list labels for the topmost fields only.
        if self.is_in_field and not self.is_in_topmost_field_result:
            return

        generator = self.current_number_generator
        is_inside_body = generator is self.__body_list_number_generator
        paragraph = self.current_paragraph

        is_list_label_updated = ListLabelUtil.update_paragraph_list_label(
            paragraph, generator, self.__revisions_view
        )
        self.__field_num_list_label_updater.process_paragraph(
            paragraph, is_list_label_updated, is_inside_body
        )

        self.is_current_paragraph_processed = True

    def push_number_generator(self, area: ListItemProcessor.ListNumberingArea) -> None:
        # The stack holds the ListNumberGenerator itself, so Peek in
        # current_number_generator returns the topmost generator directly.
        self.__number_generator_stack.append(self.__list_number_generators[int(area)])
        self.__field_num_list_label_updater.process_area(self.current_number_generator)

    @staticmethod
    def update_list_labels(doc: Document) -> None:
        original_label_updater = ListLabelUpdater(doc, RevisionsView.Original)
        doc.accept(original_label_updater)

        if not original_label_updater.__has_revisions:
            return

        # The document has revisions: do a second pass to update the final list labels.
        final_label_updater = ListLabelUpdater(doc, RevisionsView.Final)
        doc.accept(final_label_updater)

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        # There could be a field separator; pop it.
        if (self.current_field_char is not None) and (
            self.current_field_char.node_type == NodeType.FieldSeparator
        ):
            self.__field_chars.pop()

        # And pop the field start.
        if self.current_field_char is not None:
            self.__field_chars.pop()

        self.__field_num_list_label_updater.process_field_end(fieldEnd)

        self.process_paragraph()

        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        # Protection against a standalone field separator.
        if self.current_field_char is not None:
            self.__field_chars.append(fieldSeparator)
            self.__field_num_list_label_updater.process_field_separator(fieldSeparator)

        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        self.__field_chars.append(fieldStart)

        self.__field_num_list_label_updater.process_field_start(fieldStart)
        return VisitorAction.Continue

    def visit_paragraph_end(self, paragraph: Paragraph) -> VisitorAction:
        if not self.is_current_paragraph_processed:
            is_inside_body = self.current_number_generator is self.__body_list_number_generator
            self.__field_num_list_label_updater.process_paragraph(
                self.current_paragraph, False, is_inside_body
            )

        self.__current_paragraphs.pop()
        return VisitorAction.Continue

    def visit_paragraph_start(self, para: Paragraph) -> VisitorAction:
        self.__current_paragraphs.append(ListLabelUpdater.ParagraphProcessingState(para))

        # WORDSNET-18475: Restart from a specific list level.
        if para.is_list_item:
            list_id = para.list_format.list_id
            list_level = para.list_format.list_level_number_original

            if list_id not in self.__occured_list_ids:
                for list_number_generator in self.__list_number_generators:
                    list_number_generator.restart(list_id, list_level)

            self.__occured_list_ids.append(list_id)

        # SPEED: Do the second pass only if the document has revisions.
        if para.has_revisions:
            self.__has_revisions = True

        self.process_paragraph()

        return VisitorAction.Continue

    def visit_section_start(self, section: Section) -> VisitorAction:
        self.__occured_list_ids.clear()
        return VisitorAction.Continue