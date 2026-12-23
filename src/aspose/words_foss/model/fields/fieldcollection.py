from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.nodes.emptynodecollection import create_empty
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    create_empty = _lazy_import(globals(), 'create_empty', 'aspose.words_foss.model.nodes.emptynodecollection', 'create_empty')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')


class FieldCollection:
    @overload
    def __init__(self, parent: Node, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, parent: Node | NodeRange, /) -> None:
        if isinstance(parent, NodeRange):
            field_starts = NodeCollection(
                parent.document, FieldCollection.FieldMatcher(parent), True)
        elif parent.is_composite:
            field_starts = parent.get_child_nodes(NodeType.FieldStart, True)
        else:
            field_starts = create_empty()
        self.__field_starts: NodeCollection = field_starts

    def clear(self) -> None:
        # Fields can be nested to each other so we can not rely on their count.
        while True:  # Break inside.
            field_start = self.__field_starts[0] if self.__field_starts.count > 0 else None
            if field_start is None:
                break
            FieldCollection.remove(field_start, ...)

    @property
    def count(self) -> int:
        return self.__field_starts.count

    def get_enumerator(self) -> Iterator[Field]:
        return FieldCollection.FieldEnumerator(self.__field_starts)

    def __iter__(self):
        return iter(self.get_enumerator())

    @overload
    def remove(self, field: Field, /) -> None: ...
    @overload
    def remove(fieldStart: FieldStart, /) -> None: ...
    def remove(self, field: Field | FieldStart, /) -> None:
        if isinstance(self, FieldCollection):
            # Remove(Field field)
            if field is None:
                raise ArgumentNullException("field")
            field.remove()
            return
        # Remove(FieldStart fieldStart), the static overload: called as FieldCollection.remove(fieldStart, ...)
        field_start = self
        field_end = FieldBundle.get_field_bundle(field_start).end
        NodeRemover.remove(field_start, field_end)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < self.__field_starts.count:
            raise ArgumentOutOfRangeException("index")
        field_start = self.__field_starts[index]
        if field_start is None:
            raise ArgumentOutOfRangeException("index")
        FieldCollection.remove(field_start, ...)

    def __getitem__(self, index: int) -> Field:
        field_start = self.__field_starts[index]
        return field_start.get_field() if field_start is not None else None

    class FieldEnumerator:
        def __init__(self, fieldStarts: NodeCollection) -> None:
            self.__node_collection: NodeCollection = fieldStarts
            self.__field_starts_enumerator: Iterator[Node] = fieldStarts.get_enumerator()
            self.__current_node: Node | None = None

        @property
        def current(self) -> Field | object:
            field_start = self.__current_node
            return field_start.get_field()

        def __iter__(self):
            return self

        def __next__(self):
            if self.move_next():
                return self.current
            raise StopIteration

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            try:
                self.__current_node = next(self.__field_starts_enumerator)
            except StopIteration:
                return False
            return True

        def reset(self) -> None:
            self.__field_starts_enumerator = self.__node_collection.get_enumerator()
            self.__current_node = None

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class FieldMatcher(NodeMatcher):
        def __init__(self, range: NodeRange) -> None:
            self.__range_is_empty: bool = False
            self.__initial_change_count: int = 0
            self.__field_nodes: list[Node] = []
            self.__node_range: NodeRange = range
            self.update_fields_cache()

        @property
        def document(self) -> Document:
            return self.__node_range.document.fetch_document()

        def is_match(self, node: Node) -> bool:
            if self.__initial_change_count != self.document.tree_change_count:
                self.update_fields_cache()

            if self.__range_is_empty or node.node_type != NodeType.FieldStart:
                return False

            return node in self.__field_nodes

        @property
        def is_skip_markup_nodes(self) -> bool:
            return True

        def update_fields_cache(self) -> None:
            self.__initial_change_count = self.document.tree_change_count

            self.__field_nodes.clear()

            self.__range_is_empty = (
                self.__node_range.is_empty
                or self.__node_range.is_void
                or self.__node_range.start.node.is_removed
                or self.__node_range.end.node.is_removed
            )

            if self.__range_is_empty:
                return

            fields = FieldExtractor.extract_to_collection(self.__node_range)
            for field in fields:
                self.__field_nodes.append(field.start)


from inspect import getattr_static as _static

FieldCollection.__init__ = _api.keywords(_static(FieldCollection, '__init__'), False, [['parent'], ['nodeRange']])
FieldCollection.remove = _api.keywords(_static(FieldCollection, 'remove'), False, [['field'], []])
