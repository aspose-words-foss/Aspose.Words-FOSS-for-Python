from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')


class DrawingMLIdValidator:

    def __init__(self) -> None:
        self.__drawing_ml_id_manager: UniqueIdManager | None = None
        self.__drawind_mls: list[ShapeBase] = []
        self.__next_txbx: dict[int, list[ShapeBase]] = {}

    def collect_next_txbx(self, dml: ShapeBase) -> None:

        if dml.textbox_next_shape_id == 0:
            return

        next_id = dml.textbox_next_shape_id

        if next_id not in self.__next_txbx:
            self.__next_txbx[next_id] = []

        self.__next_txbx[next_id].append(dml)

    @property
    def drawing_ml_id_manager(self) -> UniqueIdManager:
        if self.__drawing_ml_id_manager is None:
            self.__drawing_ml_id_manager = UniqueIdManager()

        return self.__drawing_ml_id_manager

    @staticmethod
    def get_next_txbx(dml: ShapeBase, shapes: IntToObjDictionary[ShapeBase]) -> ShapeBase:

        return shapes[dml.textbox_next_shape_id] if dml.textbox_next_shape_id > 0 else None

    @staticmethod
    def invalidate_next_txbx(dml: ShapeBase) -> None:

        dml.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)
        warningutil.warn(
            dml.document.warning_callback,
            WarningType.MinorFormattingLoss,
            WarningSource.Validator,
            warningstrings.InvalidTextboxLink,
            dml.id,
        )

    @staticmethod
    def process_linked_txbx_id(
        dmlShapes: IntToObjDictionary[ShapeBase],
        dmlLinkedShapes: dict[int, SortedIntegerListGeneric[ShapeBase]],
    ) -> None:

        for dml in dmlShapes.values:
            lnk_items = dictionaryextension.get_value_or_null(dmlLinkedShapes, dml.textbox_id)

            # Skip identifiers updating for not linked shapes.
            if lnk_items is None:
                continue

            DrawingMLIdValidator.update_txbx_id(dml, lnk_items, dml.document)

    @staticmethod
    def update_linked_textboxes(
        txbx: ShapeBase,
        lnkItems: SortedIntegerListGeneric[ShapeBase],
        doc: DocumentBase,
    ) -> None:
        from aspose.words_foss.model.drawing.shape import Shape


        txbx_id = txbx.textbox_id
        next_id = int(txbx.shape_pr[shapeattr.TextboxNextShapeId])

        for i in range(lnkItems.count):
            next_textbox: Shape = lnkItems.get_by_index(i)

            next_textbox.linked_textbox_id = txbx_id
            next_textbox.shape_pr.set_attr(shapeattr.ShapeId, next_id)

            next_fallback_shape = next_textbox.fallback_shape
            if next_fallback_shape is not None:
                next_fallback_shape.shape_pr.set_attr(shapeattr.ShapeId, next_id)

            # The last linked textbox in chain does not have TextboxNextShapeId set.
            if i < (lnkItems.count - 1):
                next_id = doc.get_next_shape_id()
                next_textbox.shape_pr.set_attr(shapeattr.TextboxNextShapeId, next_id)
                if next_fallback_shape is not None:
                    next_fallback_shape.shape_pr.set_attr(shapeattr.TextboxNextShapeId, next_id)

    def update_next_txbx_id(self, prevId: int, newNextId: int) -> None:
        if prevId not in self.__next_txbx:
            return

        dmls = self.__next_txbx[prevId]

        # Replace reference for first shape in the sequence.
        dml = dmls[0]
        dml.textbox_next_shape_id = newNextId

        # Another shapes have duplicate relationships.
        # This code for resilience purposes, on this step it is necessary to resolve
        # invalid relations between textboxes.
        for _ in range(1, len(dmls)):
            DrawingMLIdValidator.invalidate_next_txbx(dml)

        # Remove items with updated references.
        del self.__next_txbx[prevId]

    @staticmethod
    def update_txbx_id(
        dml: ShapeBase,
        lnkItems: SortedIntegerListGeneric[ShapeBase],
        doc: DocumentBase,
    ) -> None:

        # Update to unique value.
        if dml.textbox_id > 0:
            dml.textbox_id = doc.get_next_dml_text_box_id()

        # Assign unique number from document level to avoid intersection of the values.
        current_id = doc.map_shape_to_range(doc.get_next_shape_id(dml), lnkItems.count)
        next_id = doc.get_next_shape_id()

        dml.shape_pr.set_attr(shapeattr.ShapeId, current_id)
        dml.shape_pr.set_attr(shapeattr.TextboxNextShapeId, next_id)

        # Set values in fallback shape.
        if dml.fallback_shape is not None:
            dml.fallback_shape.shape_pr.set_attr(shapeattr.ShapeId, current_id)
            dml.fallback_shape.shape_pr.set_attr(shapeattr.TextboxNextShapeId, next_id)

        DrawingMLIdValidator.update_linked_textboxes(dml, lnkItems, doc)

    def validate(self) -> None:
        shapes = IntToObjDictionary()
        # Stores textboxes to recover links after VML to DML conversion.
        broken_txbx = IntToObjDictionary()

        for dml in self.__drawind_mls:
            # WORDSNET-17926 ShapeId might be missing.
            # Assign any value it will be validated below anyway.
            prev_id = (
                int(dml.shape_pr[shapeattr.ShapeId])
                if dml.shape_pr.contains(shapeattr.ShapeId)
                else 0
            )

            if dml.is_top_level:
                new_unique_id = self.drawing_ml_id_manager.add_unique_id(prev_id)

                # WORDSNET-7398 MS Word 2010 crashes when id=0,
                # this situation is possible just it test mode but we still need to avoid this.
                dml.shape_pr[shapeattr.ShapeId] = (
                    self.drawing_ml_id_manager.add_unique_id(new_unique_id)
                    if new_unique_id == 0
                    else new_unique_id
                )

            non_visual_pr = dml.dml_node.non_visual_pr
            if non_visual_pr is not None and non_visual_pr.nv_drawing_properties is not None:
                # WORDSNET-13577 wp:docPr->id and wps:cNvPr->id have to be unique within the current document.
                nv_pr = non_visual_pr.nv_drawing_properties

                if dml.is_top_level:
                    # WORDSNET-19042 Set the image id to get the same results when save the same document.
                    nv_pr.id = int(dml.shape_pr[shapeattr.ShapeId])
                else:
                    new_unique_nv_pr_id = self.drawing_ml_id_manager.add_unique_id(nv_pr.id)

                    nv_pr.id = (
                        self.drawing_ml_id_manager.add_unique_id(new_unique_nv_pr_id)
                        if new_unique_nv_pr_id == 0
                        else new_unique_nv_pr_id
                    )

            # It is necessary to update relations between shapes after changes in shape identifiers.
            self.update_next_txbx_id(prev_id, dml.id)

            # Collect textboxes with unassigned identifiers to recover chain on textbox validation.
            if dml.has_textbox and dml.textbox_next_shape_id > 0 and dml.textbox_id == 0 and dml.linked_textbox_id == 0:
                broken_txbx[dml.id] = dml

            if dml.dml_node.dml_node_type == DmlNodeType.WordprocessingShape:
                shapes[dml.id] = dml

        self.validate_txbx(shapes, broken_txbx)

    def validate_txbx(
        self,
        shapes: IntToObjDictionary[ShapeBase],
        brokenTxbx: IntToObjDictionary[ShapeBase],
    ) -> None:

        # Invalidate links to next textbox for shape which has wrong references to it.
        # This code for resilience purposes, on this step it is necessary to resolve
        # invalid relations between textboxes.
        for txbxes in self.__next_txbx.values():
            for txbx in txbxes:
                DrawingMLIdValidator.invalidate_next_txbx(txbx)

        # Here dictionary does not hold valid references to items, so clear it.
        self.__next_txbx.clear()

        # Key is a textbox identifier, value is a sorted collection of the linked textboxes.
        linked_chains: dict[int, SortedIntegerListGeneric[ShapeBase]] = {}

        # Assign identifiers for textboxes and linked textboxes according to relations between shapes.
        # Textbox identifiers and linked textbox identifiers are not assigning during VML to DML conversion.
        for txbx in brokenTxbx.values:
            seq_num = 1
            next_txbx = DrawingMLIdValidator.get_next_txbx(txbx, shapes)
            txbx_id = txbx.document.get_next_dml_text_box_id() if next_txbx is not None else 0

            while next_txbx is not None:
                txbx.textbox_id = txbx_id
                next_txbx.linked_textbox_id = txbx_id
                next_txbx.linked_textbox_seq = seq_num
                seq_num += 1

                if txbx.textbox_id not in linked_chains:
                    linked_chains[txbx.textbox_id] = SortedIntegerListGeneric()

                linked_textboxes = linked_chains[txbx.textbox_id]
                linked_textboxes[next_txbx.linked_textbox_seq] = next_txbx

                next_txbx = DrawingMLIdValidator.get_next_txbx(next_txbx, shapes)

        DrawingMLIdValidator.process_linked_txbx_id(brokenTxbx, linked_chains)

    def visit_drawing_ml(self, drawingML: ShapeBase) -> VisitorAction:
        self.collect_next_txbx(drawingML)
        self.__drawind_mls.append(drawingML)

        return VisitorAction.Continue