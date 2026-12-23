from __future__ import annotations

from aspose.words_foss.model.text import run
from typing import TYPE_CHECKING, overload
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.fields.nodes import fieldend
    from aspose.words_foss.model.fields import fieldfactory
    from aspose.words_foss.model.fields.nodes import fieldseparator
    from aspose.words_foss.model.fields import fieldseparatorpresence
    from aspose.words_foss.model.fields.nodes import fieldstart
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.revisions import revisionutil
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fieldend = _lazy_import(globals(), 'fieldend', 'aspose.words_foss.model.fields.nodes', 'fieldend')
    fieldfactory = _lazy_import(globals(), 'fieldfactory', 'aspose.words_foss.model.fields', 'fieldfactory')
    fieldseparator = _lazy_import(globals(), 'fieldseparator', 'aspose.words_foss.model.fields.nodes', 'fieldseparator')
    fieldseparatorpresence = _lazy_import(globals(), 'fieldseparatorpresence', 'aspose.words_foss.model.fields', 'fieldseparatorpresence')
    fieldstart = _lazy_import(globals(), 'fieldstart', 'aspose.words_foss.model.fields.nodes', 'fieldstart')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    revisionutil = _lazy_import(globals(), 'revisionutil', 'aspose.words_foss.model.revisions', 'revisionutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.text.runpr import RunPr


@overload
def insert_field(fieldType: FieldType, updateField: bool, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool, /) -> Field: ...
@overload
def insert_field(fieldCode: str, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool, /) -> Field: ...
@overload
def insert_field(fieldCode: str, fieldValue: str, runPr: RunPr, parent: CompositeNode, initialRefNode: Node, isAfter: bool, /) -> Field: ...
def insert_field(fieldType: FieldType | str, updateField: bool | RunPr | str, runPr: RunPr | CompositeNode, parent: CompositeNode | Node, refNode: Node | bool, isAfter: bool = ..., /) -> Field:
    if isinstance(fieldType, str):
        if isAfter is ...:
            # Five-argument form: every argument after the first arrived one place to the left.
            return _insert_field_by_code(fieldType, updateField, runPr, parent, refNode)
        return _insert_field_by_value(fieldType, updateField, runPr, parent, refNode, isAfter)
    return _insert_field_by_type(fieldType, updateField, runPr, parent, refNode, isAfter)


def _insert_field_by_type(fieldType: FieldType, updateField: bool, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> Field:
    fieldCode = fieldutil.fetch_field_code(fieldType)

    runPr = attrcollectionextension.clone(runPr)
    revisionutil.remove_revisions(runPr)

    field = _insert_field_by_value(f" {fieldCode} ", None, runPr, parent, refNode, isAfter)

    if updateField:
        field.update()

    return field


def _insert_field_by_code(fieldCode: str, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> Field:
    field = _insert_field_by_value(fieldCode, None, runPr, parent, refNode, isAfter)
    field.update()
    return field


def _insert_field_by_value(fieldCode: str, fieldValue: str | None, runPr: RunPr, parent: CompositeNode, initialRefNode: Node, isAfter: bool) -> Field:
    refNode = initialRefNode

    fieldType = fieldutil.get_field_type(fieldCode)

    start = insert_field_start(fieldType, runPr, parent, refNode, isAfter)
    refNode = start

    fieldCodeNode = insert_field_code(fieldCode, runPr, parent, refNode, True)
    refNode = fieldCodeNode

    if fieldutil.get_separator_presence(fieldType) == fieldseparatorpresence.FieldSeparatorPresence.Always:
        separator = insert_field_separator(fieldType, runPr, parent, refNode, True)
        refNode = separator

        if fieldValue is not None:
            fieldValueNode = insert_run(fieldValue, runPr, parent, refNode, True)
            refNode = fieldValueNode

        end = insert_field_end(fieldType, True, runPr, parent, refNode, True)
    else:
        separator = None
        end = insert_field_end(fieldType, False, runPr, parent, refNode, True)

    return fieldfactory.create_field(start, separator, end)


def insert_field_code(fieldCode: str, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> Run:
    fieldCodeNode = insert_run(fieldCode, runPr, parent, refNode, isAfter)
    return fieldCodeNode


def insert_field_end(fieldType: FieldType, hasSeparator: bool, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> FieldEnd:
    fieldEnd = fieldend.FieldEnd(parent.document, attrcollectionextension.clone(runPr), fieldType, hasSeparator)
    insert_node(fieldEnd, parent, refNode, isAfter)
    return fieldEnd


def insert_field_separator(fieldType: FieldType, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> FieldSeparator:
    fieldSeparator = fieldseparator.FieldSeparator(parent.document, attrcollectionextension.clone(runPr), fieldType)
    insert_node(fieldSeparator, parent, refNode, isAfter)
    return fieldSeparator


def insert_field_start(fieldType: FieldType, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> FieldStart:
    fieldStart = fieldstart.FieldStart(parent.document, attrcollectionextension.clone(runPr), fieldType)
    insert_node(fieldStart, parent, refNode, isAfter)
    return fieldStart


def insert_node(node: Node, parent: CompositeNode, refNode: Node, isAfter: bool) -> None:
    if isAfter:
        if refNode is None:
            parent.append_child(node)
        else:
            parent.insert_after(node, refNode)
    else:
        parent.insert_before(node, refNode if refNode is not None else parent.last_child)


def insert_run(text: str, runPr: RunPr, parent: CompositeNode, refNode: Node, isAfter: bool) -> Run:
    newRunNode = run.Run(parent.document, text, attrcollectionextension.clone(runPr))
    insert_node(newRunNode, parent, refNode, isAfter)
    return newRunNode