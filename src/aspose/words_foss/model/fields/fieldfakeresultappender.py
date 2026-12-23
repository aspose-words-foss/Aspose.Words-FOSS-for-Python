from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.manipulation.inodecopierlistener import INodeCopierListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.ifieldfakeresultnodemodifier import IFieldFakeResultNodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')


class FieldFakeResultAppender(INodeCopierListener):

    @overload
    def __init__(self, refField: Field, /) -> None: ...
    @overload
    def __init__(self, refField: Field, nodeModifier: IFieldFakeResultNodeModifier, /) -> None: ...
    def __init__(self, refField: Field, nodeModifier: IFieldFakeResultNodeModifier = ..., /) -> None:
        if nodeModifier is ...:
            nodeModifier = None
        self.__ref_field: Field = refField
        self.__node_modifier: IFieldFakeResultNodeModifier = nodeModifier
        self.__clones_to_sources_map: dict[FieldStart, FieldStart] = None
        self.__clones: list[Node] = None

    def append_fake_results_for_clones(self) -> None:
        if not self.has_clones:
            return

        for node in self.__clones:
            clone = node
            # Ensure that the tracked clone has been added to a document as its addition could be rejected
            # by INodeModifier implementation. Skip the clone in this case.
            if self.is_node_detached_from_document(clone):
                continue

            # At the moment only FORMDROPDOWN fields are processed.
            # Convert the check below to a switch statement if you are about to support other field types here.
            self.append_field_form_drop_down_fake_result(clone)

    def append_fake_results_for_clones_by_sources(self) -> None:
        if not self.has_clones_to_sources_map:
            return

        for clone, source in self.__clones_to_sources_map.items():
            # Ensure that the tracked clone has been added to a document as its addition could be rejected
            # by INodeModifier implementation. Skip the clone in this case.
            if self.is_node_detached_from_document(clone):
                continue

            # At the moment only LISTNUM, AUTONUM, AUTONUMOUT and AUTONUMLGL fields are supported.
            # Convert the check below to a switch statement if you are about to support other field types here.
            self.append_field_num_fake_result(source, clone)

    @staticmethod
    def append_field_form_drop_down_fake_result(clone: FieldStart) -> None:
        # Get the form field. Do nothing, if it is missing.
        form_field = clone.form_field
        if form_field is None:
            return

        builder = DocumentBuilder(clone.fetch_document())
        builder.move_to(clone)

        # Write the form field's result. It seems like MS Word uses LTR embedding here all the time.
        FieldTextHelper.write_text_bidi_aware(builder, form_field.result, False)

    def append_field_num_fake_result(self, source: FieldStart, clone: FieldStart) -> None:
        # Ensure that the source field start and the cloned one belong to the same document.

        runs = FieldNumUtil.get_fake_result_list(source, self.__ref_field)
        for run in runs:
            if self.__node_modifier is not None:
                self.__node_modifier.modify(run)

            clone.insert_previous(run)

    def collect_clone(self, clone: Node) -> None:
        if not self.has_clones:
            # Create on the first demand.
            self.__clones = []

        self.__clones.append(clone)

    def collect_clone_and_source(self, source: FieldStart, clone: FieldStart) -> None:
        root_source = None
        if not self.has_clones_to_sources_map:
            # Create on the first demand.
            self.__clones_to_sources_map = {}
        else:
            # We may deal with a clone of a tracked clone provided by INodeModifier implementation for example.
            # So let's check if this is the case and use a root source (i.e. a source of the source) if it is.
            root_source = dictionaryextension.get_value_or_null(self.__clones_to_sources_map, source)

        self.__clones_to_sources_map[clone] = root_source if root_source is not None else source

    @property
    def has_clones(self) -> bool:
        return self.__clones is not None

    @property
    def has_clones_to_sources_map(self) -> bool:
        return self.__clones_to_sources_map is not None

    @staticmethod
    def is_node_detached_from_document(node: Node) -> bool:
        return node.is_removed

    def notify_node_cloned(self, source: Node, clone: Node) -> None:
        # Process field starts only.
        if source.node_type != NodeType.FieldStart:
            return

        # Do not process removed fields.
        source_field_start = source
        if source_field_start.is_delete_revision:
            return

        if source_field_start.field_type == FieldType.FieldFormDropDown:
            # Do not process FORMDROPDOWN fields inside TOCs' results.
            if self.__ref_field.type_ != FieldType.FieldTOC:
                self.collect_clone(clone)
        elif FieldNumUtil.is_field_num(source_field_start.field_type):
            self.collect_clone_and_source(source_field_start, clone)

    def notify_node_range_copied(self, sourceRange: NodeRange, insertedRange: NodeRange) -> None:
        self.append_fake_results_for_clones()
        self.append_fake_results_for_clones_by_sources()