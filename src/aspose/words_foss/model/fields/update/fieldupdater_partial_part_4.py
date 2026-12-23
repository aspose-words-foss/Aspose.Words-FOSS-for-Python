from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.model.fields.update.fielddisplayrangetype import FieldDisplayRangeType
    from aspose.words_foss.model.fields.update.fielddisplayresult import FieldDisplayResult
    from aspose.words_foss.model.fields.update.fieldupdateresults import FieldUpdateResults
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.fieldutil import is_field_result_invisible
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    FieldDisplayRangeType = _lazy_import(globals(), 'FieldDisplayRangeType', 'aspose.words_foss.model.fields.update.fielddisplayrangetype', 'FieldDisplayRangeType')
    FieldDisplayResult = _lazy_import(globals(), 'FieldDisplayResult', 'aspose.words_foss.model.fields.update.fielddisplayresult', 'FieldDisplayResult')
    FieldUpdateResults = _lazy_import(globals(), 'FieldUpdateResults', 'aspose.words_foss.model.fields.update.fieldupdateresults', 'FieldUpdateResults')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    is_field_result_invisible = _lazy_import(globals(), 'is_field_result_invisible', 'aspose.words_foss.model.fields.fieldutil', 'is_field_result_invisible')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fielddisplaycontext import FieldDisplayContext
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer
    from aspose.words_foss.model.nodes.node import Node


class FieldUpdater_partial_part_4:
    @overload
    def add_topmost_fields_to_update(self, node: Node, /) -> None: ...

    @overload
    def add_topmost_fields_to_update(self, nodes: list[Node], /) -> None: ...

    def add_topmost_fields_to_update(self, node: Node | list[Node], /) -> None:
        from aspose.words_foss.model.document.documentbase import DocumentBase
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if isinstance(node, list):
            helper = FieldUpdater.AddTopmostFieldHelper(self, NullableBool.NotDefined)
            helper.extract(node)
            return

        is_topmost = NullableBool.True_ if isinstance(node, DocumentBase) else NullableBool.NotDefined
        helper = FieldUpdater.AddTopmostFieldHelper(self, is_topmost)
        helper.extract(node)

    def defer_remove(self, field: Field) -> None:
        # Deferred removal is available only for fields which results are invisible.
        # Otherwise, it would corrupt the layout.

        # Create on the first demand.
        if self._FieldUpdater__deferred_fields_to_remove is None:
            self._FieldUpdater__deferred_fields_to_remove = []

        self._FieldUpdater__deferred_fields_to_remove.append(field)

    @staticmethod
    def get_field_display_result(field: Field, displayContext: FieldDisplayContext, isTopmostField: NullableBool) -> FieldDisplayResult:
        result = FieldUpdater_partial_part_4.get_field_display_result_core(field, displayContext, isTopmostField)

        # Forcibly call EndFieldUpdate if it was not called inside the invocation above.
        # This can happen if the fake result was used or the field does not have a separator.
        if field.is_updating:
            from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

            FieldUpdater.end_update_field(field.update_context, field.updater)

        return result

    @overload
    @staticmethod
    def get_field_display_result_core(field: Field, displayContext: FieldDisplayContext, isTopmostField: NullableBool, /) -> FieldDisplayResult: ...

    @overload
    @staticmethod
    def get_field_display_result_core(field: Field, updateResults: FieldUpdateResults, /) -> FieldDisplayResult: ...

    @staticmethod
    def get_field_display_result_core(field: Field, displayContext: FieldDisplayContext | FieldUpdateResults, isTopmostField: NullableBool = ..., /) -> FieldDisplayResult:
        if isinstance(displayContext, FieldUpdateResults):
            update_results = displayContext
        else:

            # WORDSNET-18421 This handles situation when a FWR field contains a FCL field.
            from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

            update_results = FieldUpdater.update_field(field, displayContext, isTopmostField)

        fake_result = field.get_fake_result()
        if fake_result is not None:
            return FieldDisplayResult(fake_result, FieldDisplayRangeType.FakeResult)

        # WORDSNET-6779 Ignore field without separator that somehow reached this point.
        if not field.has_separator:
            return None

        # If there was no actual update, return null to signalize no nodes were changed.
        if update_results == FieldUpdateResults.None_:
            return None

        if is_field_result_invisible(field):
            return None

        if field.is_removed or (update_results & FieldUpdateResults.FieldCodeChanged) != 0:
            return FieldDisplayResult(field.get_field_range(), FieldDisplayRangeType.WholeField)

        return FieldDisplayResult(field.get_field_result_range(), FieldDisplayRangeType.FieldResult)

    @overload
    @staticmethod
    def remove_fields(node: Node, /, *fieldTypes: FieldType) -> None: ...

    @overload
    @staticmethod
    def remove_fields(container: FieldUpdateContextContainer, fieldTypes: list[FieldType], /) -> None: ...

    @staticmethod
    def remove_fields(node: Node | FieldUpdateContextContainer, /, *fieldTypes: FieldType | list[FieldType]) -> None:
        if len(fieldTypes) == 1 and isinstance(fieldTypes[0], list):
            # The container overload: remove the fields of every context, recursing into the others.
            container = node
            field_types = fieldTypes[0]
            for context in container:
                if context.field.type_ in field_types:
                    # Remove the field. Do not process child contexts since their fields are to be removed either.
                    context.field.remove()
                else:
                    # Process child contexts.
                    FieldUpdater_partial_part_4.remove_fields(context, field_types)
            return

        if len(fieldTypes) == 0:
            return

        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        # We should build an update tree before fields' removal, FieldReplacer to be capable to determine
        # whether a particular field should be escaped while its removal.
        updater = FieldUpdater(node.fetch_document())
        updater.add_topmost_fields_to_update(node)
        FieldUpdater_partial_part_4.remove_fields(updater, list(fieldTypes))

    @staticmethod
    def update_dirty_fields(node: Node) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        updater = FieldUpdater(node.fetch_document(), False, True)
        updater.ensure_field_update_progress_context()
        FieldUpdater_partial_part_4.update_fields(node, updater)

    @overload
    @staticmethod
    def update_fields(node: Node, /) -> None: ...

    @overload
    @staticmethod
    def update_fields(nodeRange: NodeRange, /) -> None: ...

    @overload
    @staticmethod
    def update_fields(fields: list[Field], /) -> None: ...

    @overload
    @staticmethod
    def update_fields(node: Node, updater: FieldUpdater, /) -> None: ...

    @overload
    @staticmethod
    def update_fields(updater: FieldUpdater, /) -> None: ...

    @staticmethod
    def update_fields(node: Node | NodeRange | list[Field] | FieldUpdater, updater: FieldUpdater = ..., /) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if updater is not ...:
            # UpdateFields(node, updater): add the node's fields, then update them.
            updater.add_topmost_fields_to_update(node)
            updater.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.DeferredUpdateLayout)
            updater.finalize_update_fields()
            return

        if isinstance(node, FieldUpdater):
            # UpdateFields(updater): run the stages of the given updater.
            node.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.DeferredUpdateLayout)
            node.finalize_update_fields()
            return

        if isinstance(node, NodeRange):
            # UpdateFields(nodeRange): update each field of the range in turn.
            from aspose.words_foss.model.fields.fieldextractor import FieldExtractor

            field_coll = FieldExtractor.extract_to_collection(node)
            for field in field_coll:
                FieldUpdater.update_field(field)
            return

        if isinstance(node, list):
            # UpdateFields(fields): one updater for all the fields.
            if len(node) == 0:
                return

            fields_updater = FieldUpdater(node[0].fetch_document())
            fields_updater.ensure_field_update_progress_context()
            for field in node:
                fields_updater.add_topmost_field_to_update(field, NullableBool.NotDefined)
            fields_updater.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.DeferredUpdateLayout)
            fields_updater.finalize_update_fields()
            return

        # UpdateFields(node): one updater for the node's document.
        node_updater = FieldUpdater(node.fetch_document())
        node_updater.ensure_field_update_progress_context()
        node_updater.add_topmost_fields_to_update(node)
        node_updater.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.DeferredUpdateLayout)
        node_updater.finalize_update_fields()

    @staticmethod
    def update_fields_before_save(node: Node) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        updater = FieldUpdater(node.fetch_document(), True, False)
        updater.ensure_field_update_progress_context()
        FieldUpdater_partial_part_4.update_fields(node, updater)

    def update_fields_repeatedly(self, nodes: list[Node]) -> None:
        self.add_topmost_fields_to_update(nodes)
        self.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.MainLoop)
        self.remove_deferred_fields()

    def update_fields_repeatedly_finalize(self) -> None:
        self.update_fields_by_stages(FieldUpdateStage.DeferredUpdateRef, FieldUpdateStage.DeferredUpdateLayout)
        self.finalize_update_fields()