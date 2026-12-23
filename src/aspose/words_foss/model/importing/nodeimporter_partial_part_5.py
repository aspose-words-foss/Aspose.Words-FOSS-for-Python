from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')

if TYPE_CHECKING:
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class NodeImporter_partial_part_5:
    def get_new_bookmark_name(self, name: str) -> str:
        text = "" if name is None else name
        i = 0
        while True:
            new_name = f"{text}_{i}"
            if not self.bookmark_names.contains(new_name):
                break
            i += 1
        return new_name

    def import_and_append_children(self, srcContainer: CompositeNode, dstContainer: CompositeNode) -> None:
        from aspose.words_foss.model.importing.importformatmode import ImportFormatMode

        context = self._NodeImporter__context
        context.topmost_node = srcContainer
        self._NodeImporter__is_apply_formatting_difference = (
            context.import_format_mode == ImportFormatMode.KeepSourceFormatting
            and not context.import_format_options.force_copy_styles
            and not self.can_preserve_source_styles(srcContainer)
        )
        self._NodeImporter__is_topmost_node_included = False

        self.import_and_append_children_core(srcContainer, dstContainer, None)
        self.update_shapes()
        self.remove_go_back_bookmarks()

    def import_and_append_children_core(self, srcContainer: CompositeNode, dstContainer: CompositeNode, nodeCloningListener: INodeCloningListener) -> None:
        context = self._NodeImporter__context
        if srcContainer is None:
            raise ArgumentNullException("srcContainer")
        if srcContainer.document is not context.src_doc:
            raise ArgumentException("srcContainer should belong to the source document.")

        if dstContainer is None:
            raise ArgumentNullException("dstContainer")
        if dstContainer.document is not context.dst_doc:
            raise ArgumentException("dstContainer should belong to the destination document.")

        child = srcContainer.first_child
        while child is not None:
            dstContainer.append_child(self.import_node_core(child, True, nodeCloningListener))
            child = child.next_sibling

    def import_i_node_with_comment_id(self, src: INodeWithAnnotationId, dst: INodeWithAnnotationId) -> None:
        from aspose.words_foss.model.text.comment import Comment

        context = self._NodeImporter__context
        imported_comment_ids = context.imported_comment_ids
        dst_id = imported_comment_ids[src.id_internal]
        if IntToIntDictionary.is_null_substitute(dst_id):
            dst_id = context.dst_doc.get_next_annotation_id()
            imported_comment_ids.add(src.id_internal, dst_id)
        dst.id_internal = dst_id

        # Comment also can have a parent annotation, so we have to update its Id.
        if src.parent_id_internal != Comment.NoParent:
            dst.parent_id_internal = imported_comment_ids[src.parent_id_internal]

    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, /) -> Node: ...
    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, nodeCloningListener: INodeCloningListener, /) -> Node: ...
    def import_node(self, srcNode: Node, isImportChildren: bool, nodeCloningListener: INodeCloningListener = ..., /) -> Node:
        from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
        from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument

        if nodeCloningListener is Ellipsis:
            nodeCloningListener = None
        context = self._NodeImporter__context
        context.topmost_node = srcNode
        self._NodeImporter__is_apply_formatting_difference = (
            context.import_format_mode == ImportFormatMode.KeepSourceFormatting
            and not context.import_format_options.force_copy_styles
            and not self.can_preserve_source_styles(srcNode)
        )
        self._NodeImporter__is_topmost_node_included = True

        with SuspendMappedCustomXmlUpdateDocument(context.dst_doc):
            node = self.import_node_core(srcNode, isImportChildren, nodeCloningListener)

            self.update_shapes()
            self.remove_go_back_bookmarks()

            return node

    def import_node_core(self, srcNode: Node, isImportChildren: bool, nodeCloningListener: INodeCloningListener) -> Node:
        context = self._NodeImporter__context
        if srcNode is None:
            raise ArgumentNullException("srcNode")

        dstNode = srcNode.clone(False, nodeCloningListener)
        dstNode.set_document(context.dst_doc)

        # Import children of the source node if needed.
        if isImportChildren and srcNode.is_composite:
            self.import_and_append_children_core(srcNode, dstNode, nodeCloningListener)

        self.import_node_without_children(srcNode, dstNode)

        # Postconditions of a correct import.

        return dstNode

    def import_node_without_children(self, srcNode: Node, dstNode: Node) -> None:
        from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
        from aspose.words_foss.model.tables.cell import Cell
        from aspose.words_foss.model.text.iinline import IInline
        from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
        from aspose.words_foss.model.text.paragraph import Paragraph
        from aspose.words_foss.model.tables.row import Row
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
        from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart

        context = self._NodeImporter__context
        if isinstance(srcNode, ShapeBase):
            self.import_shape_base(srcNode, dstNode)
        elif isinstance(srcNode, IInline):
            self._NodeImporter__formatting_difference_calculator.visit_node(srcNode)
            self.import_i_inline(srcNode, dstNode)
        elif isinstance(srcNode, Paragraph):
            self.import_paragraph(srcNode, dstNode)
        elif isinstance(srcNode, Row):
            self.import_row(dstNode)
        elif isinstance(srcNode, Cell):
            self.import_cell(dstNode)
        elif isinstance(srcNode, StructuredDocumentTag):
            self.import_structured_document_tag(srcNode, dstNode)
        elif isinstance(srcNode, (StructuredDocumentTagRangeStart, StructuredDocumentTagRangeEnd)):
            self.import_structured_document_tag_range(srcNode, dstNode)
        elif isinstance(srcNode, BookmarkStart):
            if context.import_format_options.rename_duplicate_bookmarks:
                self.update_bookmark_name_if_needed(srcNode, dstNode)
        elif isinstance(srcNode, BookmarkEnd):
            if context.import_format_options.rename_duplicate_bookmarks:
                self.update_bookmark_name_if_needed(srcNode, dstNode)
        if isinstance(srcNode, INodeWithAnnotationId):
            self.import_i_node_with_comment_id(srcNode, dstNode)

    def process_broken_txbx_chain(self, lnkItems: SortedIntegerListGeneric[ShapeBase]) -> None:
        from aspose.words_foss.model.drawing.core import shapeattr

        context = self._NodeImporter__context

        # It looks like imported node contains separate linked textbox elements chain
        # without appropriate textbox. Remove links between such items.
        for i in range(lnkItems.count):
            lnk_tx_bx = lnkItems.get_by_index(i)

            lnk_tx_bx.linked_textbox_id = 0
            lnk_tx_bx.linked_textbox_seq = 0
            lnk_tx_bx.shape_pr[shapeattr.TextboxNextShapeId] = 0
            lnk_tx_bx.shape_pr[shapeattr.ShapeId] = context.dst_doc.get_next_shape_id()

    def remove_go_back_bookmarks(self) -> None:
        starts = self._NodeImporter__go_back_bookmark_starts
        ends = self._NodeImporter__go_back_bookmark_ends

        # Do not remove bookmarks if something goes wrong.
        if len(starts) == len(ends):
            for i in range(len(starts)):
                bookmark_start = starts[i]
                bookmark_end = ends[i]
                bookmark_start.remove()
                bookmark_end.remove()

        starts.clear()
        ends.clear()

    @overload
    def update_bookmark_name_if_needed(self, srcBookmarkStart: BookmarkStart, dstBookmarkStart: BookmarkStart, /) -> None: ...
    @overload
    def update_bookmark_name_if_needed(self, srcBookmarkEnd: BookmarkEnd, dstBookmarkEnd: BookmarkEnd, /) -> None: ...
    def update_bookmark_name_if_needed(self, srcBookmarkStart: BookmarkStart | BookmarkEnd, dstBookmarkStart: BookmarkStart | BookmarkEnd, /) -> None:
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        # Names of bookmarks of building blocks can be the same as names of bookmarks of other parts of a document.
        # Therefore, if a bookmark is inside a building block that is being imported too, let's assume that bookmark
        # names are correct in it and do not rename them.
        if isinstance(srcBookmarkStart, BookmarkStart):
            if self.is_within_importing_building_block(srcBookmarkStart):
                return

            srcBookmarkName = srcBookmarkStart.name

            if self.bookmark_names.contains(srcBookmarkName):
                if srcBookmarkStart.name == NodeImporter._NodeImporter__go_back_bookmark:
                    self._NodeImporter__go_back_bookmark_starts.append(dstBookmarkStart)

                newName = self.get_new_bookmark_name(srcBookmarkName)
                self.bookmark_names.add(newName)

                # We reset new name of bookmark if encounter bookmark start with the same name without end,
                # this looks like nested bookmarks with the same name. In Ms Word we cannot create such document,
                # only using DocumentBuilder. Anyways this is invalid situation, but we need to avoid exception.
                self._NodeImporter__bookmark_names_translation_table[srcBookmarkName] = newName

                dstBookmarkStart.set_name_internal(newName)
            else:
                self.bookmark_names.add(srcBookmarkName)
        else:
            newName = dictionaryextension.get_value_or_null(
                self._NodeImporter__bookmark_names_translation_table, srcBookmarkStart.name)
            if newName is not None:
                if srcBookmarkStart.name == NodeImporter._NodeImporter__go_back_bookmark:
                    self._NodeImporter__go_back_bookmark_ends.append(dstBookmarkStart)

                dstBookmarkStart.set_name_internal(newName)
                self._NodeImporter__bookmark_names_translation_table.pop(srcBookmarkStart.name, None)

    def update_dml_textbox_ids(self) -> None:
        from aspose.words_foss.model.drawing.core import shapeattr

        context = self._NodeImporter__context
        # WORDSNET-13866 Textbox identifier update algorithm was changed.

        # Go through textboxes and update identifiers.
        for dml in self._NodeImporter__dml_txbx_by_txbx_id.values:
            pr = dml.shape_pr
            doc = context.dst_doc

            # Try to find appropriate linked textbox chain.
            lnkItems = self._NodeImporter__dml_linked_txbx_by_lnk_id[dml.textbox_id]

            nShapeId = doc.get_next_shape_id(dml)
            nShapeId = doc.map_shape_to_range(nShapeId, lnkItems.count) if lnkItems is not None else nShapeId

            # Update shape identifier for unique value in destination document.
            pr[shapeattr.ShapeId] = nShapeId
            prevTxbxId = dml.textbox_id

            # When textbox has identifier of the next shape but linked textbox chain for this
            # element does not exist then reset next textbox identifier.
            if lnkItems is None and pr[shapeattr.TextboxNextShapeId] is not None:
                dml.textbox_id = 0
                pr[shapeattr.TextboxNextShapeId] = 0

            # Update drawingMl TextboxId for unique value in destination document.
            if dml.textbox_id > 0 and lnkItems is not None:
                dml.textbox_id = doc.get_next_dml_text_box_id()

            # Update linked textboxes identifiers.
            if lnkItems is not None:
                self.update_tx_bx_next_shape_id(dml, lnkItems)

                # Textboxes chain was updated, remove for post processing only broken chains.
                if prevTxbxId > 0:
                    self._NodeImporter__dml_linked_txbx_by_lnk_id.remove(prevTxbxId)

        # Go through linked textboxes which grouped by linked textbox identifier.
        # If group has not appropriate textbox in collection then update
        # liked items as broken.
        for lnkItems in self._NodeImporter__dml_linked_txbx_by_lnk_id.values:
            self.process_broken_txbx_chain(lnkItems)

    def update_shape_ids(self) -> None:
        from aspose.words_foss.model.document.documentbase import DocumentBase

        imported_shapes = self._NodeImporter__imported_shapes
        if imported_shapes.count == 0:
            return

        context = self._NodeImporter__context
        doc = context.dst_doc
        # Base index. Every imported shape will be updated to this base.
        base_shape_id = doc.get_next_shape_id()
        # Avoid to put identifiers of the linked shapes to different identifier ranges.
        base_shape_id = DocumentBase.get_nearest_map_id(base_shape_id)
        # Maximum updated shape Id. Actually it's new base index of this document after import will be completed.
        max_shape_id = base_shape_id

        for shape in imported_shapes.values:
            shape.id += base_shape_id
            # I don't care for a while about Ids can possible go out of range. Just care about they are unique.
            max_shape_id = max(max_shape_id, shape.id)

            if shape.textbox_next_shape_id != 0:
                if imported_shapes[shape.textbox_next_shape_id] is None:
                    # This means that referred shape has not been imported during last import operation so break link.
                    shape.textbox_next_shape_id = 0
                else:
                    # Referred shape has been imported so update link to new id.
                    shape.textbox_next_shape_id += base_shape_id
                    max_shape_id = max(max_shape_id, shape.textbox_next_shape_id)

        # Update maximum shape Id used so next import operation will use it as new base.
        max_shape_id += 1
        context.dst_doc.set_next_shape_id(max_shape_id)

    def update_shapes(self) -> None:
        self.update_shape_ids()
        self.update_dml_textbox_ids()

        self._NodeImporter__imported_shapes.clear()
        self._NodeImporter__dml_txbx_by_txbx_id.clear()
        self._NodeImporter__dml_linked_txbx_by_lnk_id.clear()

    def update_tx_bx_next_shape_id(self, dml: ShapeBase, lnkItems: SortedIntegerListGeneric[ShapeBase]) -> None:
        from aspose.words_foss.model.drawing.core import shapeattr


        context = self._NodeImporter__context
        lnk_count = lnkItems.count
        lnk_txbx_id = dml.textbox_id
        new_next_id = context.dst_doc.get_next_shape_id()
        dml.shape_pr[shapeattr.TextboxNextShapeId] = new_next_id

        for i in range(lnk_count):
            lnk_tx_bx = lnkItems.get_by_index(i)

            # Case when textbox sequence number is invalid.
            if lnk_tx_bx.linked_textbox_seq > i + 1:
                lnk_txbx_id = 0
                lnk_tx_bx.linked_textbox_seq = 0
                dml.shape_pr[shapeattr.TextboxNextShapeId] = 0

            lnk_tx_bx.linked_textbox_id = lnk_txbx_id
            lnk_tx_bx.shape_pr[shapeattr.ShapeId] = new_next_id

            if i < lnk_count - 1:
                new_next_id = context.dst_doc.get_next_shape_id() if lnk_txbx_id > 0 else 0
                lnk_tx_bx.shape_pr[shapeattr.TextboxNextShapeId] = new_next_id


from inspect import getattr_static as _static

NodeImporter_partial_part_5.import_node = _api.keywords(_static(NodeImporter_partial_part_5, 'import_node'), False, [['srcNode', 'isImportChildren'], ['srcNode', 'isImportChildren', 'nodeCloningListener']])
