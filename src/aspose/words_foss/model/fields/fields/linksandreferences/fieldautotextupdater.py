from __future__ import annotations

from typing import overload

from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionformatresult import FieldUpdateActionFormatResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.fieldutil import build_field_result_node_range
    from aspose.words_foss.model.fields.fields.linksandreferences.ifieldautotextcode import IFieldAutoTextCode
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    FieldUpdateActionFormatResult = _lazy_import(globals(), 'FieldUpdateActionFormatResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionformatresult', 'FieldUpdateActionFormatResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    build_field_result_node_range = _lazy_import(globals(), 'build_field_result_node_range', 'aspose.words_foss.model.fields.fieldutil', 'build_field_result_node_range')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')


class FieldAutoTextUpdater:
    def __init__(self, field: Field, fieldCode: IFieldAutoTextCode) -> None:
        self.__field: Field = field
        self.__field_code: IFieldAutoTextCode = fieldCode

    def copy_first_paragraph_attrs(self, result: NodeRange, modifier: INodeModifier) -> None:
        if result.is_in_same_ancestor(NodeType.Paragraph):
            return

        source_para = result.start.node.get_ancestor(NodeType.Paragraph)
        if source_para is not None:
            source_para = modifier.modify(source_para, source_para, False, None)

            result_para = self.__field.start.parent_paragraph
            result_para.para_pr = clone(source_para.para_pr)
            result_para.paragraph_break_run_pr = clone(source_para.paragraph_break_run_pr)

    @overload
    @staticmethod
    def update(field: Field, /) -> FieldUpdateAction: ...
    @overload
    @staticmethod
    def update(self) -> FieldUpdateAction: ...
    @staticmethod
    def update(field: Field = ..., /) -> FieldUpdateAction:
        if not isinstance(field, FieldAutoTextUpdater):
            # static overload: Update(Field field)
            return FieldAutoTextUpdater.update(FieldAutoTextUpdater(field, field))

        # instance overload: Update()
        updater = field
        if not stringutil.has_chars(updater.__field_code.entry_name):
            return FieldUpdateActionInsertErrorMessage(
                updater.__field, "Error! No AutoText entry specified.")

        building_block = updater.__field.updater.auto_text_entry_extractor.extract(
            updater.__field_code.entry_name)
        if building_block is None:
            return None

        with updater.__field.update_context.remove_old_result_safe():
            result = build_field_result_node_range(
                building_block.first_section, building_block.last_section)
            modifier = ExternalDocumentModifier(
                result.document, updater.__field.fetch_document(),
                ImportFormatMode.UseDestinationStyles)
            NodeCopier.copy(
                result, updater.__field.end, modifier, None,
                NodeCopierOptions.UseSourceStartAncestorPr | NodeCopierOptions.CloneNode)
            updater.copy_first_paragraph_attrs(result, modifier)

        return FieldUpdateActionFormatResult(updater.__field)