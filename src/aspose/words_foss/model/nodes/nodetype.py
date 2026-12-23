# generated from process group nodetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class NodeType(IntEnum):

    ANY = 0
    Any = ANY
    DOCUMENT = 1
    Document = DOCUMENT
    SECTION = 2
    Section = SECTION
    BODY = 3
    Body = BODY
    HEADER_FOOTER = 4
    HeaderFooter = HEADER_FOOTER
    TABLE = 5
    Table = TABLE
    ROW = 6
    Row = ROW
    CELL = 7
    Cell = CELL
    PARAGRAPH = 8
    Paragraph = PARAGRAPH
    BOOKMARK_START = 9
    BookmarkStart = BOOKMARK_START
    BOOKMARK_END = 10
    BookmarkEnd = BOOKMARK_END
    EDITABLE_RANGE_START = 11
    EditableRangeStart = EDITABLE_RANGE_START
    EDITABLE_RANGE_END = 12
    EditableRangeEnd = EDITABLE_RANGE_END
    MOVE_FROM_RANGE_START = 13
    MoveFromRangeStart = MOVE_FROM_RANGE_START
    MOVE_FROM_RANGE_END = 14
    MoveFromRangeEnd = MOVE_FROM_RANGE_END
    MOVE_TO_RANGE_START = 15
    MoveToRangeStart = MOVE_TO_RANGE_START
    MOVE_TO_RANGE_END = 16
    MoveToRangeEnd = MOVE_TO_RANGE_END
    GROUP_SHAPE = 17
    GroupShape = GROUP_SHAPE
    SHAPE = 18
    Shape = SHAPE
    COMMENT = 19
    Comment = COMMENT
    FOOTNOTE = 20
    Footnote = FOOTNOTE
    RUN = 21
    Run = RUN
    FIELD_START = 22
    FieldStart = FIELD_START
    FIELD_SEPARATOR = 23
    FieldSeparator = FIELD_SEPARATOR
    FIELD_END = 24
    FieldEnd = FIELD_END
    FORM_FIELD = 25
    FormField = FORM_FIELD
    SPECIAL_CHAR = 26
    SpecialChar = SPECIAL_CHAR
    SMART_TAG = 27
    SmartTag = SMART_TAG
    STRUCTURED_DOCUMENT_TAG = 28
    StructuredDocumentTag = STRUCTURED_DOCUMENT_TAG
    STRUCTURED_DOCUMENT_TAG_RANGE_START = 29
    StructuredDocumentTagRangeStart = STRUCTURED_DOCUMENT_TAG_RANGE_START
    STRUCTURED_DOCUMENT_TAG_RANGE_END = 30
    StructuredDocumentTagRangeEnd = STRUCTURED_DOCUMENT_TAG_RANGE_END
    GLOSSARY_DOCUMENT = 31
    GlossaryDocument = GLOSSARY_DOCUMENT
    BUILDING_BLOCK = 32
    BuildingBlock = BUILDING_BLOCK
    COMMENT_RANGE_START = 33
    CommentRangeStart = COMMENT_RANGE_START
    COMMENT_RANGE_END = 34
    CommentRangeEnd = COMMENT_RANGE_END
    OFFICE_MATH = 35
    OfficeMath = OFFICE_MATH
    SUB_DOCUMENT = 36
    SubDocument = SUB_DOCUMENT
    SYSTEM = 37
    System = SYSTEM
    NULL = 38
    Null = NULL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


NodeType.name = _api.names({'ANY': 'Any', 'BODY': 'Body', 'BOOKMARK_END': 'BookmarkEnd', 'BOOKMARK_START': 'BookmarkStart', 'BUILDING_BLOCK': 'BuildingBlock', 'CELL': 'Cell', 'COMMENT': 'Comment', 'COMMENT_RANGE_END': 'CommentRangeEnd', 'COMMENT_RANGE_START': 'CommentRangeStart', 'DOCUMENT': 'Document', 'EDITABLE_RANGE_END': 'EditableRangeEnd', 'EDITABLE_RANGE_START': 'EditableRangeStart', 'FIELD_END': 'FieldEnd', 'FIELD_SEPARATOR': 'FieldSeparator', 'FIELD_START': 'FieldStart', 'FOOTNOTE': 'Footnote', 'FORM_FIELD': 'FormField', 'GLOSSARY_DOCUMENT': 'GlossaryDocument', 'GROUP_SHAPE': 'GroupShape', 'HEADER_FOOTER': 'HeaderFooter', 'MOVE_FROM_RANGE_END': 'MoveFromRangeEnd', 'MOVE_FROM_RANGE_START': 'MoveFromRangeStart', 'MOVE_TO_RANGE_END': 'MoveToRangeEnd', 'MOVE_TO_RANGE_START': 'MoveToRangeStart', 'NULL': 'Null', 'OFFICE_MATH': 'OfficeMath', 'PARAGRAPH': 'Paragraph', 'ROW': 'Row', 'RUN': 'Run', 'SECTION': 'Section', 'SHAPE': 'Shape', 'SMART_TAG': 'SmartTag', 'SPECIAL_CHAR': 'SpecialChar', 'STRUCTURED_DOCUMENT_TAG': 'StructuredDocumentTag', 'STRUCTURED_DOCUMENT_TAG_RANGE_END': 'StructuredDocumentTagRangeEnd', 'STRUCTURED_DOCUMENT_TAG_RANGE_START': 'StructuredDocumentTagRangeStart', 'SUB_DOCUMENT': 'SubDocument', 'SYSTEM': 'System', 'TABLE': 'Table'})
