from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.saveinfo import SaveInfo
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    DocumentBase = _lazy_import(globals(), 'DocumentBase', 'aspose.words_foss.model.document.documentbase', 'DocumentBase')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')


class ShapeIdGenerator:
    def __init__(self, saveInfo: SaveInfo) -> None:
        self.__save_info: SaveInfo = saveInfo
        self.__body_shapes: list[ShapeBase] = []
        self.__header_shapes: list[ShapeBase] = []
        self.__previous_shape_ids: dict[int, ShapeBase] = {}
        self.__all_shapes: list[ShapeBase] = []
        self.__object_ids: HashSetGeneric[int] = HashSetGeneric()
        self.__connectors: list[ShapeBase] = []

        # Visit picture bullet shapes as they need ids too.
        lists = saveInfo.Document.lists
        i = 0
        while i < lists.picture_bullet_count:
            shape = lists.get_picture_bullet(i)
            self.visit_shape(shape, False)
            i += 1

    def end_document(self) -> None:
        shape_id = ShapeBase.MainDrawingPatriarchShapeId + 1

        background_shape = self.__save_info.Document.background_shape
        if background_shape is not None:
            background_shape.id = shape_id
            shape_id += 1

        for shape in self.__body_shapes:
            self.update_shape_ids(shape, shape_id)
            shape_id += 1

        # Now we know last id used for the shapes in the body, we can generate ids for shapes in the headers/footers.
        # Shape ids are in segments, find the beginning of a next segment.
        header_drawing_patriarch_shape_id = mathutil.round_up(shape_id, ShapeBase.ShapeIdClusterSize)
        shape_id = header_drawing_patriarch_shape_id + 1

        for shape in self.__header_shapes:
            self.update_shape_ids(shape, shape_id)
            shape_id += 1

        # WORDSNET-5295 Update footnote separator's shape id.
        # AM. I believe this collection should be small so it won't be expensive task.
        for separator in self.__save_info.Document.footnote_separators:
            # Update each shape in footnote separators.
            for shape in separator.get_child_nodes(NodeType.Shape, True):
                self.update_shape_ids(shape, shape_id)
                shape_id += 1

        self.update_next_shape_ids()
        self.update_connectors()

    def ensure_unique_ole_id(self, shape: ShapeBase) -> None:
        embedded_object = shape.embedded_object
        if embedded_object is None:
            return

        # AM. I think non unique id will not be occurred too often so algorithm as simple as possible.
        while self.__object_ids.contains(embedded_object.id):
            embedded_object.id += 1

        self.__object_ids.add(embedded_object.id)

    @staticmethod
    def have_same_document_part(shape1: ShapeBase, shape2: ShapeBase) -> bool:
        is_body1 = (shape1.get_ancestor(NodeType.HeaderFooter) is None)
        is_body2 = (shape2.get_ancestor(NodeType.HeaderFooter) is None)

        return is_body1 == is_body2

    def update_connectors(self) -> None:
        for connector_shape in self.__connectors:
            connector_rule = connector_shape.shape_pr[shapeattr.ConnectorRule]

            shape_a = dictionaryextension.get_value_or_null(self.__previous_shape_ids, connector_rule.ShapeAId)
            shape_b = dictionaryextension.get_value_or_null(self.__previous_shape_ids, connector_rule.ShapeBId)

            if shape_a is None or shape_b is None:
                # If there is any problem remove connector rule.
                warningutil.warn_data_loss(
                    self.__save_info.Document.warning_callback,
                    WarningSource.Validator,
                    warningstrings.InvalidConnectorRule,
                    connector_shape.id)
                connector_shape.shape_pr.remove(shapeattr.ConnectorRule)
            else:
                # Update shape ids.
                connector_rule.ShapeAId = shape_a.id
                connector_rule.ShapeBId = shape_b.id

                # Collect connectors for writing.
                shape_body = connector_shape.get_ancestor(NodeType.Body)

                if shape_body is not None:
                    self.__save_info.ConnectorsBody.append(connector_shape)
                else:
                    self.__save_info.ConnectorsHdr.append(connector_shape)

    def update_next_shape_ids(self) -> None:
        link_target: HashSetGeneric[int] = HashSetGeneric()
        for shape in self.__all_shapes:
            old_next_shape_id = shape.textbox_next_shape_id
            # Remove the old linked shape id value so any broken links will be cleared.
            shape.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)

            if old_next_shape_id != 0:
                next_shape = dictionaryextension.get_value_or_null(self.__previous_shape_ids, old_next_shape_id)

                # TestDefect815. TextboxNextShapeId contains Id of missed shape.
                if next_shape is not None:
                    # TestJira9154. Shape in Header is linked to shape in Body.
                    if link_target.contains(next_shape.id) or not ShapeIdGenerator.have_same_document_part(shape, next_shape):
                        warningutil.warn_data_loss(
                            self.__save_info.Document.warning_callback,
                            WarningSource.Validator,
                            warningstrings.InvalidTextboxLink,
                            shape.id)
                    else:
                        shape.textbox_next_shape_id = next_shape.id

                        # Store the linked shape ids so this info can be accessible by the writers.
                        self.__save_info.LinkedShapeIds.add(shape.id)
                        self.__save_info.LinkedShapeIds.add(next_shape.id)

                        link_target.add(next_shape.id)

    def update_shape_ids(self, shape: ShapeBase, id: int) -> None:
        # AM. I read TextboxTxId for unit testing. Remove it before saving.
        shape.remove_shape_attr_internal(shapeattr.TextboxTxid)

        # WORDSNET-10647 Shapes both belongs to headers but NextShapeId equal to 1025.
        # Such value belongs to body shape in general and Word ignores such link.
        if not DocumentBase.have_same_id_map(shape.id, shape.textbox_next_shape_id):
            shape.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)

        # Before renumbering shapes we can encounter shapes with duplicate id. This can happen for example during
        # shape cloning. In this case only the first shape will be stored so only the first shape will be linked.
        # Further shapes with duplicate ids will simply be assigned new ids and will not be linked.
        # WORDSNET-14369 We can ignore picture bullet shapes.
        # WORDSNET-27492 Prefer textboxes to be able to resolve TextboxNextShapeId.
        is_first_or_textbox_preferred = (
            shape.id not in self.__previous_shape_ids
            or (not self.__previous_shape_ids[shape.id].is_text_box and shape.is_text_box)
        )
        if is_first_or_textbox_preferred and shape.parent_node is not None:
            self.__previous_shape_ids[shape.id] = shape

        self.__all_shapes.append(shape)

        # Finally set the new shape id.
        shape.id = id

        # We store the map of id->shape in SaveInfo so this can be accessible for writers.
        self.__save_info.Shapes[id] = shape

    @staticmethod
    def validate_fluently(shape: ShapeBase) -> None:

        # AM. Word sometimes has TextboxNextShapeId attribute referred for shape itself and sometimes not.
        # In order to reduce new golds needs to be accepted and simplify code I set this attribute only if shape is actually linked.
        if shape.id == shape.textbox_next_shape_id:
            shape.remove_shape_attr_internal(shapeattr.TextboxNextShapeId)

    def visit_shape(self, shape: ShapeBase, isInHeaderFooter: bool) -> None:
        if isInHeaderFooter:
            self.__header_shapes.append(shape)
        else:
            self.__body_shapes.append(shape)

        # Collect all connectors.
        if shape.shape_pr[shapeattr.ConnectorRule] is not None:
            self.__connectors.append(shape)

        # Verify OleObject Id is unique.
        if shape.is_ole:
            self.ensure_unique_ole_id(shape)