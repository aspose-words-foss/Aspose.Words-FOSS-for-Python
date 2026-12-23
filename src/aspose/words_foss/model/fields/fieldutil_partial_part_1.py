from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


@overload
def add_map_entry(fieldName: str, fieldType: FieldType, /) -> None: ...
@overload
def add_map_entry(fieldName: str, fieldType: FieldType, addToFieldTypesToNames: bool, /) -> None: ...
def add_map_entry(fieldName: str, fieldType: FieldType, addToFieldTypesToNames: bool = ..., /) -> None:
    from aspose.words_foss.model.fields import fieldutil
    if addToFieldTypesToNames is ...:
        addToFieldTypesToNames = True
    fieldutil.__field_names_to_types.add(fieldName, int(fieldType))
    if addToFieldTypesToNames:
        fieldutil.__field_types_to_names.add(int(fieldType), fieldName)


def build_field_result_node_range(start: Node, end: Node) -> NodeRange:
    return NodeRange(extract_first_last_node(start, True), extract_first_last_node(end, False))


def ends_with_field_end(range: NodeRange) -> bool:
    return not range.is_void and (range.end.node.node_type == NodeType.FieldEnd)


def extract_first_last_node(node: Node, isFirst: bool) -> Node:
    if not node.is_composite:
        return node
    if node.node_level == NodeLevel.Inline:
        return node
    if node.node_type == NodeType.Table:
        return node
    composite_node = node
    if not composite_node.has_child_nodes:
        if node.node_type != NodeType.Paragraph:
            return node
        # Appending empty run prevents extra empty para in field result.
        composite_node.append_child(Run(node.document, ""))
    return extract_first_last_node(
        composite_node.first_child if isFirst else composite_node.last_child, isFirst)


def get_cached_bookmark(field: Field, bookmarkName: str) -> Bookmark:
    if field.is_updating:
        return field.updater.get_cached_bookmark(bookmarkName)
    return field.document.range.bookmarks[bookmarkName]


def get_effective_field_locked(field: Field) -> bool:
    if not field.is_locked:
        return False
    if field.type_ in (FieldType.FieldPage, FieldType.FieldNumPages):
        return not field.is_in_header_footer
    return True


def get_field_old_result_removal_node_join_mode(field: Field) -> NodeJoinMode:
    if (field.has_separator
            and (field.type_ == FieldType.FieldIncludeText or field.type_ == FieldType.FieldInclude)
            and (field.separator.get_ancestor(NodeType.Section) is not field.end.get_ancestor(NodeType.Section))):
        return NodeJoinMode.JoinToPreviousSibling
    return NodeJoinMode.DontJoin


def get_field_result_removal_node_join_mode(field: Field) -> NodeJoinMode:
    if field.type_ == FieldType.FieldIndex:
        field_index = field
        if field_index.has_number_of_columns_switch and (
                field_index.number_of_columns_as_int_32.get_value_or_default() > 0):
            return NodeJoinMode.JoinToPreviousSibling
    return NodeJoinMode.JoinToNextSibling


def has_constant_field_result_visibility(fieldType: FieldType) -> bool:
    if fieldType in (FieldType.FieldNone, FieldType.FieldRefNoKeyword):
        return False
    return True


def is_dynamic_bookmark(bookmarkStart: BookmarkStart) -> bool:
    from aspose.words_foss.model.fields import fieldutil
    decisive_node = bookmarkStart.previous_non_annotation_sibling
    return (decisive_node is not None
            and decisive_node.node_type == NodeType.FieldSeparator
            and fieldutil.produces_bookmark_as_result(decisive_node.field_type))


@overload
def is_field_result_invisible(fieldType: FieldType, /) -> bool: ...
@overload
def is_field_result_invisible(fieldChar: FieldChar, /) -> bool: ...
@overload
def is_field_result_invisible(fieldStart: 'FieldStart', fieldCodeEnd: FieldChar, /) -> bool: ...
@overload
def is_field_result_invisible(field: Field, /) -> bool: ...
def is_field_result_invisible(
        fieldType: 'FieldType | FieldChar | FieldStart | Field',
        fieldCodeEnd: FieldChar = ..., /) -> bool:
    if fieldCodeEnd is not ...:
        from aspose.words_foss.model.fields.fields.other.fieldunknown import FieldUnknown
        field_start = fieldType
        if has_constant_field_result_visibility(field_start.field_type):
            return is_field_result_invisible(field_start.field_type)
        return not FieldUnknown.is_bookmark_ref(field_start, fieldCodeEnd)
    if isinstance(fieldType, FieldType):
        from aspose.words_foss.model.fields import fieldutil
        return fieldutil.produces_bookmark_as_result(fieldType)
    if isinstance(fieldType, FieldChar):
        field_char = fieldType
        if has_constant_field_result_visibility(field_char.field_type):
            return is_field_result_invisible(field_char.field_type)
        bundle = FieldBundle.get_field_bundle(field_char)
        return is_field_result_invisible(bundle.start, bundle.field_code_end)
    field = fieldType
    if has_constant_field_result_visibility(field.type_):
        return is_field_result_invisible(field.type_)
    return not field.is_bookmark_ref()


def preserve_double_quotes_in_result(fieldType: FieldType) -> bool:
    if fieldType in (FieldType.FieldQuote, FieldType.FieldShape):
        return True
    return False


def preserve_escaping_backslashes_in_result(fieldType: FieldType) -> bool:
    if fieldType == FieldType.FieldIf:
        return True
    return False


def retain_original_formatting(field: Field) -> bool:
    field_type = field.type_
    if field_type in (
            FieldType.FieldIf,
            FieldType.FieldIncludeText,
            FieldType.FieldInclude,
            FieldType.FieldIncludePicture,
            FieldType.FieldImport,
            FieldType.FieldRef,
            FieldType.FieldRefNoKeyword,
            FieldType.FieldNone,
            FieldType.FieldQuote,
            FieldType.FieldShape,
            FieldType.FieldAutoText,
            FieldType.FieldDatabase):
        return True
    if field_type == FieldType.FieldNoteRef:
        field_note_ref = field
        return field_note_ref.insert_reference_mark
    return False