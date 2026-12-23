from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.validation.drawingmlidvalidator import DrawingMLIdValidator
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.drawing.core.shapezordersorter import ShapeZOrderSorter
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    DocumentBase = _lazy_import(globals(), 'DocumentBase', 'aspose.words_foss.model.document.documentbase', 'DocumentBase')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DrawingMLIdValidator = _lazy_import(globals(), 'DrawingMLIdValidator', 'aspose.words_foss.model.validation.drawingmlidvalidator', 'DrawingMLIdValidator')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    ShapeZOrderSorter = _lazy_import(globals(), 'ShapeZOrderSorter', 'aspose.words_foss.model.drawing.core.shapezordersorter', 'ShapeZOrderSorter')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.styles.style import Style


class NrxDocumentReaderBase_partial_part_2:
    def add_style_id_to_istd_mapping(self, styleId: object, istd: int) -> None:
        self._NrxDocumentReaderBase__style_id_to_istd[styleId] = istd

    def add_to_dml_textboxes_map(self, dml: ShapeBase) -> None:
        if dml is None:
            return

        if dml.dml_node.dml_node_type != DmlNodeType.WordprocessingShape:
            return

        # Some textbox does not contain "TextboxId".
        shape = dml
        if shape.text_box is not None and dml.linked_textbox_id == 0:
            self._NrxDocumentReaderBase__dml_txbx_by_index[len(self._NrxDocumentReaderBase__dml_txbx_by_index)] = shape

        if dml.textbox_id > 0:
            self._NrxDocumentReaderBase__dml_text_boxes[dml.textbox_id] = dml

        if dml.linked_textbox_id > 0:
            if dml.linked_textbox_id not in self._NrxDocumentReaderBase__dml_linked_textboxes:
                self._NrxDocumentReaderBase__dml_linked_textboxes[dml.linked_textbox_id] = SortedIntegerListGeneric()

            linked_textboxes = dictionaryextension.get_value_or_null(
                self._NrxDocumentReaderBase__dml_linked_textboxes, dml.linked_textbox_id)
            linked_textboxes[dml.linked_textbox_seq] = dml

    def add_to_shape_map(self, shapeId: str, shape: ShapeBase) -> None:
        self._NrxDocumentReaderBase__shape_original_ids_map[shapeId] = shape

        # Collect all shapes in order to iterate through them regardless duplicate shape names.
        self._NrxDocumentReaderBase__all_shapes.append(shape)

    def add_to_z_order_list(self, shape: ShapeBase) -> None:
        if self._NrxDocumentReaderBase__is_in_header_footer:
            self._NrxDocumentReaderBase__z_order_list_header.append(shape)
        else:
            self._NrxDocumentReaderBase__z_order_list_main.append(shape)

    @staticmethod
    def convert_toggles(style: Style, key: int) -> None:
        value = style.run_pr[key]

        if value == AttrBoolEx.True_ or value == AttrBoolEx.False_:
            inherited_value = style.fetch_inherited_run_attr(key)
            style.run_pr.set_attr(
                key,
                AttrBoolEx.Same if value == inherited_value else AttrBoolEx.Toggle)

    def get_shape_by_id(self, shapeId: str) -> ShapeBase:
        return dictionaryextension.get_value_or_null(
            self._NrxDocumentReaderBase__shape_original_ids_map, shapeId)

    def get_shape_type_pr(self, id: str) -> ShapePr:
        if id.startswith("#"):
            id = id[1:]

        templates = self._NrxDocumentReaderBase__shape_templates
        if stringutil.has_chars(id) and id in templates:
            return templates[id]
        return None

    def process_broken_txbx_chain(self, lnkItems: SortedIntegerListGeneric[ShapeBase], lnkTxbxId: int) -> None:

        if len(self._NrxDocumentReaderBase__dml_txbx_by_index) > lnkTxbxId:
            txbx = self._NrxDocumentReaderBase__dml_txbx_by_index[lnkTxbxId]
            # Identifiers were not changed for current shape, so do it.
            DrawingMLIdValidator.update_txbx_id(txbx, lnkItems, self.document)

    def read_textbox_content(self, shape: ShapeBase) -> bool:
        raise NotImplementedError

    def resolve_doc_pr_styles(self) -> None:
        if stringutil.has_chars(self.ClickAndTypeStyleId):
            istd = self.resolve_style_id_to_istd(self.ClickAndTypeStyleId, -1)
            if istd >= 0:
                self.document.doc_pr.ClickTypeParaStyleIstd = istd

        if stringutil.has_chars(self.DefaultTableStyleId):
            istd = self.resolve_style_id_to_istd(self.DefaultTableStyleId, -1)
            if istd >= 0:
                self.document.doc_pr.DefaultTableStyleIstd = istd

    def resolve_duplicate_shape_ids(self) -> None:
        id_map: dict[int, ShapeBase] = {}
        duplicate_id_shapes: list[ShapeBase] = []

        for shape in self._NrxDocumentReaderBase__all_shapes:
            if shape.id in id_map:
                duplicate_id_shapes.append(shape)
            else:
                id_map[shape.id] = shape

        for duplicate_id_shape in duplicate_id_shapes:
            self.set_shape_unique_id(duplicate_id_shape, id_map)
            id_map[duplicate_id_shape.id] = duplicate_id_shape

    def resolve_style_id_to_istd(self, styleId: object, defaultIstd: int) -> int:
        return dictionaryextension.get_value_or_default(
            self._NrxDocumentReaderBase__style_id_to_istd, styleId, defaultIstd)

    @staticmethod
    def set_shape_unique_id(shape: ShapeBase, idMap: dict[int, ShapeBase]) -> None:
        # Shape ID should be in some particular range to be correctly processed in the document (see the method
        # DocumentBase.HaveSameIdMap).
        divider = DocumentBase.MapDivider
        # C# integer division truncates toward zero.
        quotient = abs(shape.id) // divider
        if shape.id < 0:
            quotient = -quotient
        id = quotient * divider

        while id in idMap:
            id += 1

        shape.id = id

    @staticmethod
    def setup_level(level: ListLevel, numberFormat: str, tabStop: int, leftIndent: int, firstLineIndent: int) -> None:
        level.number_style = NumberStyle.Arabic
        level.number_format = numberFormat
        tab_stops = TabStopCollection()
        tab_stops.add(TabStop(tabStop * 20, TabAlignment.List, TabLeader.None_))
        level.para_pr.tab_stops = tab_stops
        level.para_pr.left_indent = leftIndent
        level.para_pr.first_line_indent = firstLineIndent

    def update_connectors(self) -> None:
        for idref, rule in self.ConnectorRules.items():
            rule_shape = dictionaryextension.get_value_or_null(
                self._NrxDocumentReaderBase__shape_original_ids_map, idref[1:])

            # Shape is connector, assign rule to it.
            if rule_shape is not None:
                # Rule can be defined for shape names so update them as well.
                shape_a = dictionaryextension.get_value_or_null(
                    self._NrxDocumentReaderBase__shape_original_ids_map, rule.ShapeAIdRaw[1:])
                if shape_a is not None:
                    rule.ShapeAId = shape_a.id

                shape_b = dictionaryextension.get_value_or_null(
                    self._NrxDocumentReaderBase__shape_original_ids_map, rule.ShapeBIdRaw[1:])
                if shape_b is not None:
                    rule.ShapeBId = shape_b.id

                rule_shape.shape_pr.set_attr(shapeattr.ConnectorRule, rule)

    def update_dml_next_shape_ids(self) -> None:
        # WORDSNET-13866 Processing textbox identifiers algorithm was changed.
        # Assign unique identifiers and try to link shapes by index.
        DrawingMLIdValidator.process_linked_txbx_id(
            self._NrxDocumentReaderBase__dml_text_boxes,
            self._NrxDocumentReaderBase__dml_linked_textboxes)

        for lnk_items in self._NrxDocumentReaderBase__dml_linked_textboxes.values():
            # If linked textboxes collection exist then it is mean that collection
            # contains at least one value, so take it.
            first_lnk = lnk_items.get_by_index(0)
            prev_txbx_id = first_lnk.linked_textbox_id

            txbx = self._NrxDocumentReaderBase__dml_text_boxes[prev_txbx_id]
            if txbx is None:
                self.process_broken_txbx_chain(lnk_items, prev_txbx_id)

    def update_textbox_next_shape_ids(self) -> None:
        # Collect link target to avoid shape to be multiple link target.
        link_target_ids = HashSetGeneric()

        for shape in self._NrxDocumentReaderBase__all_shapes:
            next_shape_id = shape.shape_pr[shapeattr.Sys_TextboxNextShapeIdRaw]

            if stringutil.has_chars(next_shape_id):
                # Shape refers to itself, do nothing.
                if shape.name == next_shape_id:
                    continue

                next_shape = dictionaryextension.get_value_or_null(
                    self._NrxDocumentReaderBase__shape_original_ids_map, next_shape_id)
                if next_shape is not None and not link_target_ids.contains(next_shape.id):
                    shape.set_shape_attr_internal(shapeattr.TextboxNextShapeId, next_shape.id)
                    if shape.id != next_shape.id:
                        link_target_ids.add(next_shape.id)

                # If no appropriate shape found the link will be broken, i.e no NextShapeId will be written.

    @overload
    def update_z_orders(self) -> None: ...
    @overload
    def update_z_orders(zOrderList: list[ShapeBase], /) -> None: ...
    def update_z_orders(self, zOrderList: list[ShapeBase] = ..., /) -> None:
        from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase

        if isinstance(self, NrxDocumentReaderBase):
            # The instance form updates both lists.
            NrxDocumentReaderBase.update_z_orders(self._NrxDocumentReaderBase__z_order_list_header)
            NrxDocumentReaderBase.update_z_orders(self._NrxDocumentReaderBase__z_order_list_main)
            return

        # The static form: the list arrives as self.
        z_order_list = self
        if len(z_order_list) == 0:
            return

        ShapeZOrderSorter.sort(z_order_list)

        for i in range(len(z_order_list)):
            shape = z_order_list[i]
            shape.z_order = i