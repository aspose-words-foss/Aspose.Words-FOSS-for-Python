from __future__ import annotations

from typing import TYPE_CHECKING, Iterator, overload

from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes import emptynodecollection
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    emptynodecollection = _lazy_import(globals(), 'emptynodecollection', 'aspose.words_foss.model.nodes', 'emptynodecollection')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.formfields.formfield import FormField


class FormFieldCollection:
    @overload
    def __init__(self, parent: Node, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, parent: Node | NodeRange, /) -> None:
        if isinstance(parent, NodeRange):
            items = NodeCollection(
                parent.document, FormFieldCollection.FormFieldMatcher(parent), True
            )
        elif parent.is_composite:
            items = parent.get_child_nodes(NodeType.FormField, True)
        else:
            items = emptynodecollection.create_empty()
        self.__items: NodeCollection = items

    def clear(self) -> None:
        # SPEED This is a proper way for removing.
        remaining = self.count
        while remaining > 0:
            self.remove_at(0)
            remaining -= 1

    @property
    def count(self) -> int:
        return self.__items.count

    def get_enumerator(self) -> Iterator[FormField]:
        return self.__items.get_node_enumerator()

    def __iter__(self) -> Iterator[FormField]:
        return iter(self.get_enumerator())

    def remove(self, formField: str) -> None:
        argumentutil.check_has_chars(formField, "formField")
        self.remove_internal(self[formField])

    def remove_at(self, index: int) -> None:
        self.remove_internal(self[index])

    @staticmethod
    def remove_internal(formField: FormField) -> None:
        if formField is None:
            raise ArgumentNullException("formField")
        # A form field consists of multiple nodes, so Node.Remove alone is not enough.
        formField.remove_field()

    def __getitem__(self, index: int | str) -> FormField:
        if isinstance(index, str):
            argumentutil.check_has_chars(index, "bookmarkName")
            for i in range(self.count):
                if stringutil.equals_ignore_case(self[i].name, index):
                    return self[i]
            return None
        return self.__items[index]

    class FormFieldMatcher(NodeMatcher):
        def __init__(self, range: NodeRange) -> None:
            self.__range_is_empty: bool = False
            self.__initial_change_count: int = 0
            self.__form_fields: list[Node] = []
            self.__node_range: NodeRange = range
            self.update_form_fields_cache()

        @property
        def document(self) -> Document:
            return self.__node_range.document.fetch_document()

        def is_match(self, node: Node) -> bool:
            if self.__initial_change_count != self.document.tree_change_count:
                self.update_form_fields_cache()

            if node.node_type != NodeType.FormField or self.__range_is_empty:
                return False

            return node in self.__form_fields

        @property
        def is_skip_markup_nodes(self) -> bool:
            return True

        def update_form_fields_cache(self) -> None:
            self.__initial_change_count = self.document.tree_change_count

            self.__range_is_empty = (
                self.__node_range.is_empty
                or self.__node_range.is_void
                or self.__node_range.start.node.is_removed
                or self.__node_range.end.node.is_removed
            )

            if self.__range_is_empty:
                return

            self.__form_fields = NodeFinder.find_nodes(self.__node_range, NodeType.FormField)


from inspect import getattr_static as _static

FormFieldCollection.__init__ = _api.keywords(_static(FormFieldCollection, '__init__'), False, [['parent'], ['nodeRange']])
FormFieldCollection.remove = _api.keywords(_static(FormFieldCollection, 'remove'), False, [['formField']])
FormFieldCollection.get_by_name = _api.indexer(None)
