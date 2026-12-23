from __future__ import annotations

from typing import Iterator, overload

from aspose.foundation.base import debug
from aspose.words_foss.model.revisions.irevisioncriteria import IRevisionCriteria
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base.enumeratorwrapperpalgeneric import EnumeratorWrapperPalGeneric
    from aspose.words_foss.model.revisions.bookmarkdeleter import BookmarkDeleter
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.revisions.revision import Revision
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.revisions.revisiongroup import RevisionGroup
    from aspose.words_foss.model.revisions.revisiongroupcollection import RevisionGroupCollection
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
    from aspose.words_foss.model.revisions.revisionutil import get_node_formatting
    from aspose.words_foss.model.revisions.revisionutil import has_revision
    from aspose.words_foss.model.revisions.revisionutil import process_delayed_nodes
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
    from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    EnumeratorWrapperPalGeneric = _lazy_import(globals(), 'EnumeratorWrapperPalGeneric', 'aspose.foundation.base.enumeratorwrapperpalgeneric', 'EnumeratorWrapperPalGeneric')
    BookmarkDeleter = _lazy_import(globals(), 'BookmarkDeleter', 'aspose.words_foss.model.revisions.bookmarkdeleter', 'BookmarkDeleter')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NodeCollection = _lazy_import(globals(), 'NodeCollection', 'aspose.words_foss.model.nodes.nodecollection', 'NodeCollection')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    Revision = _lazy_import(globals(), 'Revision', 'aspose.words_foss.model.revisions.revision', 'Revision')
    RevisionGroupCollection = _lazy_import(globals(), 'RevisionGroupCollection', 'aspose.words_foss.model.revisions.revisiongroupcollection', 'RevisionGroupCollection')
    RevisionHandlingContext = _lazy_import(globals(), 'RevisionHandlingContext', 'aspose.words_foss.model.revisions.revisionhandlingcontext', 'RevisionHandlingContext')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')
    get_node_formatting = _lazy_import(globals(), 'get_node_formatting', 'aspose.words_foss.model.revisions.revisionutil', 'get_node_formatting')
    has_revision = _lazy_import(globals(), 'has_revision', 'aspose.words_foss.model.revisions.revisionutil', 'has_revision')
    process_delayed_nodes = _lazy_import(globals(), 'process_delayed_nodes', 'aspose.words_foss.model.revisions.revisionutil', 'process_delayed_nodes')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class RevisionCollection:
    @overload
    def __init__(self, node: Node, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, /) -> None: ...
    def __init__(self, node: Node | NodeRange, /) -> None:
        from aspose.words_foss.model.nodes.nodematchers.revisionnodematcher import RevisionNodeMatcher

        self.__document_change_count: int = 0
        self.__document: DocumentBase = None
        self.__parent_node: Node = None
        self.__node_range: NodeRange = None
        self.__node_revisions: list[Revision] = []
        self.__empty_format_revisions: list[Revision] = []
        self.__style_revisions: list[Revision] = []
        self.__revision_node_matcher: 'RevisionNodeMatcher' = RevisionNodeMatcher()
        self.__revision_groups: RevisionGroupCollection = None
        self.__change_count: int = 0

        if isinstance(node, NodeRange):
            self.__document = node.document
            self.__node_range = node
        elif node.node_type != NodeType.Document:
            self.__document = node.document
            self.__parent_node = node
        else:
            self.__document = node

        self.collect_revisions()

    def accept(self, criteria: IRevisionCriteria) -> int:
        argumentutil.check_not_null(criteria, "filter")
        return self.handle_revisions(criteria, True)

    def accept_all(self) -> None:
        self.accept(RevisionCollection.DefaultRevisionCriteria.Instance)

    def add_empty_style_format_revision(self, style: Style) -> None:
        if style.run_pr.has_empty_format_revision:
            self.add_style_revision(self.__empty_format_revisions, style.run_pr.format_revision, style, False)
        if style.para_pr.has_empty_format_revision:
            self.add_style_revision(self.__empty_format_revisions, style.para_pr.format_revision, style, False)

    def add_node_revision(self, revArr: list[Revision], type: RevisionType, revision: RevisionBase, nodeWithRevisions: Node, incChangeCount: bool) -> None:
        revArr.append(Revision(type, revision, nodeWithRevisions, self))
        self.increment_change_count(incChangeCount)

    def add_node_revisions(self, attrCollection: WordAttrCollection, node: Node) -> None:
        if attrCollection.has_insert_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.Insertion, attrCollection.insert_revision, node, True)
        if attrCollection.has_delete_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.Deletion, attrCollection.delete_revision, node, True)
        if attrCollection.has_format_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.FormatChange, attrCollection.format_revision, node, True)
        if attrCollection.has_move_from_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.Moving, attrCollection.move_from_revision, node, True)
        if attrCollection.has_move_to_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.Moving, attrCollection.move_to_revision, node, True)

        if attrCollection.has_empty_format_revision:
            self.add_node_revision(self.__empty_format_revisions, RevisionType.FormatChange, attrCollection.format_revision, node, False)

        para_pr = attrCollection if isinstance(attrCollection, ParaPr) else None
        if para_pr is not None and para_pr.has_number_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.FormatChange, para_pr.number_revision, node, True)

        run_pr = attrCollection if isinstance(attrCollection, RunPr) else None
        if run_pr is not None and run_pr.has_number_revision:
            self.add_node_revision(self.__node_revisions, RevisionType.FormatChange, run_pr.number_revision, node, True)

    def add_style_revision(self, revArr: list[Revision], revision: RevisionBase, styleWithRevisions: Style, incChangeCount: bool) -> None:
        revArr.append(Revision(RevisionType.StyleDefinitionChange, revision, styleWithRevisions, self))
        self.increment_change_count(incChangeCount)

    def add_style_revisions(self, style: Style) -> None:
        if style.run_pr.has_format_revision:
            self.add_style_revision(self.__style_revisions, style.run_pr.format_revision, style, True)
        if style.para_pr.has_format_revision:
            self.add_style_revision(self.__style_revisions, style.para_pr.format_revision, style, True)

    @property
    def change_count(self) -> int:
        return self.__change_count

    @change_count.setter
    def change_count(self, value: int) -> None:
        self.__change_count = value

    def check_invalidate(self) -> None:
        if self.__document_change_count != self.document_change_count:
            self.collect_revisions()

    @staticmethod
    def collect_revision(revisions: list[Revision], revision: Revision, criteria: IRevisionCriteria) -> None:
        if not criteria.is_match(revision):
            return

        revisions.append(revision)

    def collect_revisions(self) -> None:
        self.__node_revisions.clear()
        self.__style_revisions.clear()
        self.__empty_format_revisions.clear()

        self.__document_change_count = self.document_change_count
        self.__revision_node_matcher.parent_node = self.__parent_node

        if self.__node_range is not None:
            if (self.__node_range.is_empty or self.__node_range.is_void
                    or self.__node_range.start.node.is_removed or self.__node_range.end.node.is_removed):
                return

            nodes_with_revisions: list[Node] = []
            for node in self.__node_range:
                if has_revision(node):
                    nodes_with_revisions.append(node)

            parent = None
        elif self.__parent_node is None:
            nodes_with_revisions = NodeCollection(self.__document, self.__revision_node_matcher, True).to_node_list()
            parent = self.__document
        else:
            parent = self.__parent_node if isinstance(self.__parent_node, CompositeNode) else None
            if parent is not None:
                nodes_with_revisions = NodeCollection(parent, self.__revision_node_matcher, True).to_node_list()
            else:
                nodes_with_revisions = []
            nodes_with_revisions.append(self.__parent_node)

        if parent is not None:
            # Get revisions from fallback shapes.
            for shape in parent.get_child_nodes(NodeType.Shape, True):
                if shape.fallback_shape is not None:
                    nodes = NodeCollection(shape.fallback_shape, self.__revision_node_matcher, True)
                    nodes_with_revisions.extend(nodes.to_node_list())

        # andrnosk: WORDSNET-9611 A node can have more then one revision,
        # that is why we have to go through all nodes with revisions and create real collection of revisions.
        for node in nodes_with_revisions:
            formatting = get_node_formatting(node)
            if formatting is not None:
                self.add_node_revisions(formatting, node)

            # Paragraph and SDT have extra formatting that is checked for revisions separately.
            paragraph = node if isinstance(node, Paragraph) else None
            if paragraph is not None:
                self.add_node_revisions(paragraph.paragraph_break_run_pr, paragraph)

            sdt = node if isinstance(node, StructuredDocumentTag) else None
            if sdt is not None:
                self.add_node_revisions(sdt.end_character_run_pr, sdt)

        for style in self.__document.styles:
            if style.has_revisions:
                self.add_style_revisions(style)
            if style.has_empty_format_revision:
                self.add_empty_style_format_revision(style)

        self.__change_count += 1

    @property
    def count(self) -> int:
        self.check_invalidate()
        return len(self.__node_revisions) + len(self.__style_revisions)

    @property
    def document_change_count(self) -> int:
        # mDocument is null in case when mContainer is EmptyCompositeNode so let's handle this properly.
        return self.__document.tree_change_count if self.__document is not None else 0

    @property
    def empty_format_revisions_count(self) -> int:
        return len(self.__empty_format_revisions)

    def get_enumerator(self) -> Iterator[Revision]:
        return RevisionCollection.RevisionIterator(self)

    def __iter__(self) -> Iterator[Revision]:
        return iter(self.get_enumerator())

    def get_group_by_revision(self, revision: Revision) -> RevisionGroup:
        revision_node = revision.parent_node
        # WORDSNET-24018 There are no separate groups for cells/rows in Word, but there is a group of table revisions instead.
        if revision_node.node_type == NodeType.Row:
            revision_node = revision_node.parent_table
        if revision_node.node_type == NodeType.Cell:
            revision_node = revision_node.parent_table

        for group in self.groups:
            if group.revision_type == revision.revision_type and revision_node in group.nodes:
                return group

        return None

    @property
    def groups(self) -> RevisionGroupCollection:
        if self.__revision_groups is None:
            self.__revision_groups = RevisionGroupCollection(self.__document)
        return self.__revision_groups

    def handle_revisions(self, criteria: IRevisionCriteria, isAcceptance: bool) -> int:
        # Nodes should be actually inserted/deleted here so suspend tracking during this operation.
        try:
            with SuspendTrackRevisionsDocument(self.__document):
                # WORDSNET-8209 Use List of revisions to prevent changes of collection in the loop.
                revisions_to_handle = self.to_list(criteria)

                # Accumulates runs, paragraphs, rows, cells to delete since we cannot delete them
                # while visiting document nodes.
                context = RevisionHandlingContext(revisions_to_handle, isAcceptance)

                for revision in revisions_to_handle:
                    revision.handle_revisions(False, context)

                BookmarkDeleter.delete_bookmarks_from_deleting_nodes(self.__document, context)

                with SuspendMappedCustomXmlUpdateDocument(self.__document):
                    process_delayed_nodes(context, self.__document)
                self.invalidate_all()

                return len(revisions_to_handle)
        finally:
            self.__change_count += 1

    def increment_change_count(self, incChangeCount: bool) -> None:
        if incChangeCount:
            self.__change_count += 1

    def invalidate(self, revision: Revision) -> None:

        if revision.revision_type != RevisionType.StyleDefinitionChange:
            if revision in self.__node_revisions:
                self.__node_revisions.remove(revision)
        else:
            if revision in self.__style_revisions:
                self.__style_revisions.remove(revision)

        self.__change_count += 1

    def invalidate_all(self) -> None:
        self.__node_revisions.clear()
        self.__style_revisions.clear()
        self.__empty_format_revisions.clear()

        self.__revision_groups = None

        self.__change_count += 1

    def invalidate_groups(self) -> None:
        self.__revision_groups = None

    def reject(self, criteria: IRevisionCriteria) -> int:
        argumentutil.check_not_null(criteria, "filter")
        return self.handle_revisions(criteria, False)

    def reject_all(self) -> None:
        self.reject(RevisionCollection.DefaultRevisionCriteria.Instance)

    def remove(self, style: Style) -> None:
        found_style_revision: Revision = None
        for style_revision in self.__style_revisions:
            if style_revision.parent_style.istd == style.istd:
                found_style_revision = style_revision
                break

        if found_style_revision is not None:
            self.__style_revisions.remove(found_style_revision)
            self.__change_count += 1

    @overload
    def to_list(self) -> list[Revision]: ...
    @overload
    def to_list(self, criteria: IRevisionCriteria, /) -> list[Revision]: ...
    def to_list(self, criteria: IRevisionCriteria = ..., /) -> list[Revision]:
        if criteria is ...:
            criteria = RevisionCollection.DefaultRevisionCriteria.Instance

        # C# evaluates Count here, which checks the collection first.
        self.check_invalidate()
        result: list[Revision] = []

        for revision in self:
            self.collect_revision(result, revision, criteria)

        for revision in self.__empty_format_revisions:
            self.collect_revision(result, revision, criteria)

        return result

    def __getitem__(self, index: int) -> Revision:
        self.check_invalidate()

        node_count = len(self.__node_revisions)
        if 0 <= index < node_count:
            return self.__node_revisions[index]

        style_index = index - node_count
        if 0 <= style_index < len(self.__style_revisions):
            return self.__style_revisions[style_index]

        raise ArgumentOutOfRangeException("index")

    class DefaultRevisionCriteria(IRevisionCriteria):
        Instance: IRevisionCriteria = None

        @classmethod
        def _static_init(cls) -> None:
            cls.Instance = cls()

        def __init__(self) -> None:
            pass

        def is_match(self, revision: Revision) -> bool:
            return True

    class RevisionIterator:
        __exception_message: str = "RevisionCollection was modified by Accept/Reject operation; enumeration operation may not execute."

        def __init__(self, revisions: RevisionCollection) -> None:
            revisions.check_invalidate()
            self.__collection: RevisionCollection = revisions
            self.__collection_change_count: int = revisions.change_count
            self.__node_revisions: list[Revision] = revisions._RevisionCollection__node_revisions
            self.__style_revisions: EnumeratorWrapperPalGeneric[Revision] = EnumeratorWrapperPalGeneric(iter(revisions._RevisionCollection__style_revisions))
            self.__index: int = 0
            self.__cur_node: Revision = None
            self.reset()

        @property
        def current(self) -> Revision | object:
            if self.__collection_change_count != self.__collection.change_count:
                raise InvalidOperationException(self.__exception_message)

            return self.__cur_node

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__collection_change_count != self.__collection.change_count:
                raise InvalidOperationException(self.__exception_message)

            if 0 <= self.__index < len(self.__node_revisions):
                self.__cur_node = self.__node_revisions[self.__index]
                self.__index += 1
                result = True
            elif self.__style_revisions.move_next():
                self.__cur_node = self.__style_revisions.current
                result = True
            else:
                self.__cur_node = None
                result = False
            return result

        def reset(self) -> None:
            self.__index = 0
            self.__cur_node = None
            self.__collection_change_count = self.__collection.change_count

        def __iter__(self) -> Iterator[Revision]:
            return self

        def __next__(self) -> Revision:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


RevisionCollection.DefaultRevisionCriteria._static_init()


from inspect import getattr_static as _static

RevisionCollection.__init__ = _api.keywords(_static(RevisionCollection, '__init__'), False, [['node'], ['nodeRange']])
