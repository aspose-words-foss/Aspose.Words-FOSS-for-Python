from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.absolutepositiontab import AbsolutePositionTab
    from aspose.words_foss.model.sections.body import Body
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.tables.cell import Cell
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.revisions.moverevision.moverangeend import MoveRangeEnd
    from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.tables.row import Row
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.sections.section import Section
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.markup.smarttag import SmartTag
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.subdocument import SubDocument
    from aspose.words_foss.model.tables.table import Table


class DocumentVisitor:
    def __init__(self) -> None:
        self.__lock_count: int = 0

    @property
    def is_locked(self) -> bool:
        return self.__lock_count > 0

    def lock(self) -> None:
        self.__lock_count += 1

    def unlock(self) -> None:

        # Do not over-Unlock().
        if self.__lock_count > 0:
            # Over-unlocking here would cause subsequent Lock() failure.
            self.__lock_count -= 1

    def visit_absolute_position_tab(self, tab: "AbsolutePositionTab") -> VisitorAction:
        # by default we will treat AbsolutePositionTab as simple special char that represents regular tab
        return self.visit_special_char(tab)

    def visit_body_end(self, body: "Body") -> VisitorAction:
        return VisitorAction.Continue

    def visit_body_start(self, body: "Body") -> VisitorAction:
        return VisitorAction.Continue

    def visit_bookmark_end(self, bookmarkEnd: "BookmarkEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: "BookmarkStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_building_block_end(self, block: "BuildingBlock") -> VisitorAction:
        return VisitorAction.Continue

    def visit_building_block_start(self, block: "BuildingBlock") -> VisitorAction:
        return VisitorAction.Continue

    def visit_cell_end(self, cell: "Cell") -> VisitorAction:
        return VisitorAction.Continue

    def visit_cell_start(self, cell: "Cell") -> VisitorAction:
        return VisitorAction.Continue

    def visit_comment_end(self, comment: "Comment") -> VisitorAction:
        return VisitorAction.Continue

    def visit_comment_range_end(self, commentRangeEnd: "CommentRangeEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_comment_range_start(self, commentRangeStart: "CommentRangeStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_comment_start(self, comment: "Comment") -> VisitorAction:
        return VisitorAction.Continue

    def visit_document_end(self, doc: "Document") -> VisitorAction:
        return VisitorAction.Continue

    def visit_document_start(self, doc: "Document") -> VisitorAction:
        return VisitorAction.Continue

    def visit_editable_range_end(self, editableRangeEnd: "EditableRangeEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_editable_range_start(self, editableRangeStart: "EditableRangeStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_field_end(self, fieldEnd: "FieldEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: "FieldSeparator") -> VisitorAction:
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: "FieldStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: "Footnote") -> VisitorAction:
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: "Footnote") -> VisitorAction:
        return VisitorAction.Continue

    def visit_form_field(self, formField: "FormField") -> VisitorAction:
        return VisitorAction.Continue

    def visit_glossary_document_end(self, glossary: "GlossaryDocument") -> VisitorAction:
        return VisitorAction.Continue

    def visit_glossary_document_start(self, glossary: "GlossaryDocument") -> VisitorAction:
        return VisitorAction.Continue

    def visit_group_shape_end(self, groupShape: "GroupShape") -> VisitorAction:
        return VisitorAction.Continue

    def visit_group_shape_start(self, groupShape: "GroupShape") -> VisitorAction:
        return VisitorAction.Continue

    def visit_header_footer_end(self, headerFooter: "HeaderFooter") -> VisitorAction:
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: "HeaderFooter") -> VisitorAction:
        return VisitorAction.Continue

    def visit_move_from_range_end(self, moveFromRangeEnd: "MoveRangeEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_move_from_range_start(self, moveFromRangeStart: "MoveRangeStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_move_to_range_end(self, moveToRangeEnd: "MoveRangeEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_move_to_range_start(self, moveToRangeStart: "MoveRangeStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_office_math_end(self, officeMath: "OfficeMath") -> VisitorAction:
        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: "OfficeMath") -> VisitorAction:
        return VisitorAction.Continue

    def visit_paragraph_end(self, paragraph: "Paragraph") -> VisitorAction:
        return VisitorAction.Continue

    def visit_paragraph_start(self, paragraph: "Paragraph") -> VisitorAction:
        return VisitorAction.Continue

    def visit_row_end(self, row: "Row") -> VisitorAction:
        return VisitorAction.Continue

    def visit_row_start(self, row: "Row") -> VisitorAction:
        return VisitorAction.Continue

    def visit_run(self, run: "Run") -> VisitorAction:
        return VisitorAction.Continue

    def visit_section_end(self, section: "Section") -> VisitorAction:
        return VisitorAction.Continue

    def visit_section_start(self, section: "Section") -> VisitorAction:
        return VisitorAction.Continue

    def visit_shape_end(self, shape: "Shape") -> VisitorAction:
        return VisitorAction.Continue

    def visit_shape_start(self, shape: "Shape") -> VisitorAction:
        return VisitorAction.Continue

    def visit_smart_tag_end(self, smartTag: "SmartTag") -> VisitorAction:
        return VisitorAction.Continue

    def visit_smart_tag_start(self, smartTag: "SmartTag") -> VisitorAction:
        return VisitorAction.Continue

    def visit_special_char(self, specialChar: "SpecialChar") -> VisitorAction:
        return VisitorAction.Continue

    def visit_structured_document_tag_end(self, sdt: "StructuredDocumentTag") -> VisitorAction:
        return VisitorAction.Continue

    def visit_structured_document_tag_range_end(self, sdtRangeEnd: "StructuredDocumentTagRangeEnd") -> VisitorAction:
        return VisitorAction.Continue

    def visit_structured_document_tag_range_start(self, sdtRangeStart: "StructuredDocumentTagRangeStart") -> VisitorAction:
        return VisitorAction.Continue

    def visit_structured_document_tag_start(self, sdt: "StructuredDocumentTag") -> VisitorAction:
        return VisitorAction.Continue

    def visit_sub_document(self, subDocument: "SubDocument") -> VisitorAction:
        return VisitorAction.Continue

    def visit_table_end(self, table: "Table") -> VisitorAction:
        return VisitorAction.Continue

    def visit_table_start(self, table: "Table") -> VisitorAction:
        return VisitorAction.Continue

    @property
    def visits_deleted_nodes(self) -> bool:
        return True


from inspect import getattr_static as _static

DocumentVisitor.visit_bookmark_end = _api.keywords(_static(DocumentVisitor, 'visit_bookmark_end'), False, [['bookmarkEnd']])
DocumentVisitor.visit_bookmark_start = _api.keywords(_static(DocumentVisitor, 'visit_bookmark_start'), False, [['bookmarkStart']])
DocumentVisitor.visit_comment_range_end = _api.keywords(_static(DocumentVisitor, 'visit_comment_range_end'), False, [['commentRangeEnd']])
DocumentVisitor.visit_comment_range_start = _api.keywords(_static(DocumentVisitor, 'visit_comment_range_start'), False, [['commentRangeStart']])
DocumentVisitor.visit_editable_range_end = _api.keywords(_static(DocumentVisitor, 'visit_editable_range_end'), False, [['editableRangeEnd']])
DocumentVisitor.visit_editable_range_start = _api.keywords(_static(DocumentVisitor, 'visit_editable_range_start'), False, [['editableRangeStart']])
DocumentVisitor.visit_field_end = _api.keywords(_static(DocumentVisitor, 'visit_field_end'), False, [['fieldEnd']])
DocumentVisitor.visit_field_separator = _api.keywords(_static(DocumentVisitor, 'visit_field_separator'), False, [['fieldSeparator']])
DocumentVisitor.visit_field_start = _api.keywords(_static(DocumentVisitor, 'visit_field_start'), False, [['fieldStart']])
DocumentVisitor.visit_form_field = _api.keywords(_static(DocumentVisitor, 'visit_form_field'), False, [['formField']])
DocumentVisitor.visit_group_shape_end = _api.keywords(_static(DocumentVisitor, 'visit_group_shape_end'), False, [['groupShape']])
DocumentVisitor.visit_group_shape_start = _api.keywords(_static(DocumentVisitor, 'visit_group_shape_start'), False, [['groupShape']])
DocumentVisitor.visit_header_footer_end = _api.keywords(_static(DocumentVisitor, 'visit_header_footer_end'), False, [['headerFooter']])
DocumentVisitor.visit_header_footer_start = _api.keywords(_static(DocumentVisitor, 'visit_header_footer_start'), False, [['headerFooter']])
DocumentVisitor.visit_office_math_end = _api.keywords(_static(DocumentVisitor, 'visit_office_math_end'), False, [['officeMath']])
DocumentVisitor.visit_office_math_start = _api.keywords(_static(DocumentVisitor, 'visit_office_math_start'), False, [['officeMath']])
DocumentVisitor.visit_smart_tag_end = _api.keywords(_static(DocumentVisitor, 'visit_smart_tag_end'), False, [['smartTag']])
DocumentVisitor.visit_smart_tag_start = _api.keywords(_static(DocumentVisitor, 'visit_smart_tag_start'), False, [['smartTag']])
DocumentVisitor.visit_special_char = _api.keywords(_static(DocumentVisitor, 'visit_special_char'), False, [['specialChar']])
DocumentVisitor.visit_structured_document_tag_range_end = _api.keywords(_static(DocumentVisitor, 'visit_structured_document_tag_range_end'), False, [['sdtRangeEnd']])
DocumentVisitor.visit_structured_document_tag_range_start = _api.keywords(_static(DocumentVisitor, 'visit_structured_document_tag_range_start'), False, [['sdtRangeStart']])
DocumentVisitor.visit_sub_document = _api.keywords(_static(DocumentVisitor, 'visit_sub_document'), False, [['subDocument']])
