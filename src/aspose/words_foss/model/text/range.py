from __future__ import annotations

import re
from typing import TYPE_CHECKING, Iterator, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkcollection import BookmarkCollection
    from aspose.words_foss.model.fields.fieldcollection import FieldCollection
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.fields.fieldunlinker import FieldUnlinker
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
    from aspose.words_foss.model.findreplace.findreplace import FindReplace
    from aspose.words_foss.model.findreplace.findreplacedirection import FindReplaceDirection
    from aspose.words_foss.model.findreplace.findreplacelegacy import FindReplaceLegacy
    from aspose.words_foss.model.findreplace.findreplaceoptions import FindReplaceOptions
    from aspose.words_foss.model.fields.formfields.formfieldcollection import FormFieldCollection
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.navigation.rangeenumerator import RangeEnumerator
    from aspose.words_foss.model.revisions.revisioncollection import RevisionCollection
    from aspose.words_foss.model.markup.sdt.structureddocumenttagcollection import StructuredDocumentTagCollection
else:
    BookmarkCollection = _lazy_import(globals(), 'BookmarkCollection', 'aspose.words_foss.model.bookmarks.bookmarkcollection', 'BookmarkCollection')
    FieldCollection = _lazy_import(globals(), 'FieldCollection', 'aspose.words_foss.model.fields.fieldcollection', 'FieldCollection')
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    FieldUnlinker = _lazy_import(globals(), 'FieldUnlinker', 'aspose.words_foss.model.fields.fieldunlinker', 'FieldUnlinker')
    FieldUpdater = _lazy_import(globals(), 'FieldUpdater', 'aspose.words_foss.model.fields.update.fieldupdater', 'FieldUpdater')
    FindReplace = _lazy_import(globals(), 'FindReplace', 'aspose.words_foss.model.findreplace.findreplace', 'FindReplace')
    FindReplaceDirection = _lazy_import(globals(), 'FindReplaceDirection', 'aspose.words_foss.model.findreplace.findreplacedirection', 'FindReplaceDirection')
    FindReplaceLegacy = _lazy_import(globals(), 'FindReplaceLegacy', 'aspose.words_foss.model.findreplace.findreplacelegacy', 'FindReplaceLegacy')
    FindReplaceOptions = _lazy_import(globals(), 'FindReplaceOptions', 'aspose.words_foss.model.findreplace.findreplaceoptions', 'FindReplaceOptions')
    FormFieldCollection = _lazy_import(globals(), 'FormFieldCollection', 'aspose.words_foss.model.fields.formfields.formfieldcollection', 'FormFieldCollection')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RangeEnumerator = _lazy_import(globals(), 'RangeEnumerator', 'aspose.words_foss.model.nodes.navigation.rangeenumerator', 'RangeEnumerator')
    RevisionCollection = _lazy_import(globals(), 'RevisionCollection', 'aspose.words_foss.model.revisions.revisioncollection', 'RevisionCollection')
    StructuredDocumentTagCollection = _lazy_import(globals(), 'StructuredDocumentTagCollection', 'aspose.words_foss.model.markup.sdt.structureddocumenttagcollection', 'StructuredDocumentTagCollection')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.nodes.node import Node


class Range:
    def __init__(self, node: Node) -> None:
        self.__node: Node = node
        self.__form_fields: FormFieldCollection = None
        self.__bookmarks: BookmarkCollection = None
        self.__fields: FieldCollection = None
        self.__structured_document_tags: StructuredDocumentTagCollection = None
        self.__revisions_cache: RevisionCollection = None

    @property
    def bookmarks(self) -> BookmarkCollection:
        if self.__bookmarks is None:
            self.__bookmarks = BookmarkCollection(self.__node)

        return self.__bookmarks

    def delete(self) -> None:
        # We do want to delete all content from the range.
        if self.__node.is_composite:
            self.__node.remove_all_children()

        # If this is not a detached node or document, we do want to remove the node itself from the tree.
        if self.__node.parent_node is not None:
            self.__node.parent_node.remove_child(self.__node)

    @property
    def fields(self) -> FieldCollection:
        if self.__fields is None:
            self.__fields = FieldCollection(self.__node)

        return self.__fields

    @property
    def form_fields(self) -> FormFieldCollection:
        if self.__form_fields is None:
            self.__form_fields = FormFieldCollection(self.__node)

        return self.__form_fields

    def get_enumerator(self) -> Iterator[Node]:
        node = self.__node

        if node.node_type == NodeType.StructuredDocumentTagRangeStart:
            child_nodes = node.child_nodes

            return RangeEnumerator(NodeRange(child_nodes[0], child_nodes[child_nodes.count - 1]))

        if not node.is_composite:
            return RangeEnumerator(NodeRange(node, node))

        if node.node_type == NodeType.Section:
            return RangeEnumerator(NodeRange(node.body, node.body.last_child))

        return RangeEnumerator(NodeRange(node.first_child, node.last_child))

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def node(self) -> Node:
        return self.__node

    def normalize_field_types(self) -> None:
        field_collection = FieldExtractor.extract_to_collection(self.__node)

        for field in field_collection:
            field.determine_field_type()

    @overload
    def replace(self, pattern: str, replacement: str, /) -> int: ...
    @overload
    def replace(self, pattern: re.Pattern[str], replacement: str, /) -> int: ...
    @overload
    def replace(self, pattern: str, replacement: str, options: FindReplaceOptions, /) -> int: ...
    @overload
    def replace(self, pattern: re.Pattern[str], replacement: str, options: FindReplaceOptions, /) -> int: ...
    def replace(self, pattern: str | re.Pattern[str], replacement: str, options: FindReplaceOptions = ..., /) -> int:
        if options is ...:
            options = FindReplaceOptions()

        if isinstance(pattern, str):
            if options.legacy_mode:
                fr = FindReplaceLegacy(self.__node, pattern, replacement, options.match_case,
                                       options.find_whole_words_only)
                return fr.replace()
            else:
                fr = FindReplace(self.__node, pattern, replacement, options)
                return fr.replace()
        else:
            if options.legacy_mode:
                fr = FindReplaceLegacy(self.__node, pattern, replacement, options.replacing_callback,
                                       options.direction == FindReplaceDirection.Forward)
                return fr.replace()
            else:
                fr = FindReplace(self.__node, pattern, replacement, options)
                return fr.replace()

    @property
    def revisions(self) -> RevisionCollection:
        if self.__revisions_cache is None:
            self.__revisions_cache = RevisionCollection(self.__node)

        return self.__revisions_cache

    @property
    def structured_document_tags(self) -> StructuredDocumentTagCollection:
        if self.__structured_document_tags is None:
            self.__structured_document_tags = StructuredDocumentTagCollection(self.__node)

        return self.__structured_document_tags

    @property
    def text(self) -> str:
        return self.__node.get_text()

    def to_document(self) -> Document:
        from aspose.words_foss.model.document import rangedocumentbuilder

        return rangedocumentbuilder.build(self)

    def unlink_fields(self) -> None:
        FieldUnlinker.unlink_fields(self.__node)

    def update_fields(self) -> None:
        FieldUpdater.update_fields(self.__node)


from inspect import getattr_static as _static

Range.replace = _api.keywords(_static(Range, 'replace'), False, [['pattern', 'replacement'], ['pattern', 'replacement'], ['pattern', 'replacement', 'options'], ['pattern', 'replacement', 'options']])
