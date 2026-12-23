from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base.language import Language
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.bidi.constantbidiparagraphleveloverride import ConstantBidiParagraphLevelOverride
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.fields.fieldarea import FieldArea
    from aspose.words_foss.model.fields.fieldoldresultnodecollection import FieldOldResultNodeCollection
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    ConstantBidiParagraphLevelOverride = _lazy_import(globals(), 'ConstantBidiParagraphLevelOverride', 'aspose.foundation.bidi.constantbidiparagraphleveloverride', 'ConstantBidiParagraphLevelOverride')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    FieldArea = _lazy_import(globals(), 'FieldArea', 'aspose.words_foss.model.fields.fieldarea', 'FieldArea')
    FieldOldResultNodeCollection = _lazy_import(globals(), 'FieldOldResultNodeCollection', 'aspose.words_foss.model.fields.fieldoldresultnodecollection', 'FieldOldResultNodeCollection')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.foundation.bidi.ibidiparagraphleveloverride import IBidiParagraphLevelOverride
    from aspose.words_foss.model.fields.fieldresult.fieldresultapplier import FieldResultApplier
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy
    from aspose.words_foss.model.fields.fieldcode.ifieldargument import IFieldArgument
    from aspose.words_foss.model.nodes.node import Node


class Field_partial_part_1:
    def build_result_applier(self, result: str) -> FieldResultApplier:
        from aspose.words_foss.model.fields.fieldresult.textresultapplier import TextResultApplier

        return TextResultApplier(self, result)

    def ensure_separator(self, force: bool) -> None:
        if self.has_separator:
            return

        from aspose.words_foss.model.fields import fieldutil

        if force or (fieldutil.get_separator_presence(self.type_) != FieldSeparatorPresence.Never):
            # The separator is missed for some reason, insert it.
            separator = FieldSeparator(self.end.document, RunPr(), self.start.field_type)
            self.end.insert_previous(separator)

            self._Field__bundle.separator = separator
            self.end.set_has_separator(True)

            if self.is_updating:
                self.update_context.notify_field_area_changed(FieldArea.Code)
        else:
            # This field cannot have a result, throw.
            raise InvalidOperationException("Cannot set result of a field that does not have a separator.")

    @staticmethod
    def first_or_default_inline_node(nodes: list[Node]) -> Inline:
        if nodes is None:
            return None

        for node in nodes:
            if isinstance(node, Inline):
                return node

        return None

    def get_bidi_embedding_level(self) -> bool:
        # BIDI embedding level of most of the fields depends on field start's RTL attribute.
        field_type = self.type_
        if field_type == FieldType.FieldPage or field_type == FieldType.FieldNumPages:
            if self.is_in_header_footer:
                return self.get_page_and_num_pages_bidi_embedding_level_source()
            return self.start.parent_paragraph.paragraph_format.bidi
        if field_type == FieldType.FieldPageRef:
            return self.start.parent_paragraph.paragraph_format.bidi
        return self.start.run_pr.bidi.resolve_fetch_inherited_run_attr_with_null(self.start, fontattr.Bidi)

    def get_bidi_paragraph_level_override(self) -> IBidiParagraphLevelOverride:
        resolved_bidi = self.get_bidi_embedding_level()
        return ConstantBidiParagraphLevelOverride.get_instance(resolved_bidi)

    def get_child_fields_update_strategy_in_argument(self, argument: IFieldArgument) -> FieldUpdateStrategy:
        raise NotSupportedException()

    @overload
    def get_field_code(self) -> str: ...
    @overload
    def get_field_code(self, includeChildFieldCodes: bool, /) -> str: ...
    def get_field_code(self, includeChildFieldCodes: bool = ..., /) -> str:
        if includeChildFieldCodes is ...:
            includeChildFieldCodes = True
        return self._Field__bundle.get_field_code(includeChildFieldCodes)

    def get_field_code_range(self) -> NodeRange:
        if self.is_removed:
            return NodeRange.Void
        return NodeRange(self.start, False, self.field_code_end, False)

    def get_field_range(self) -> NodeRange:
        if self.is_removed:
            return NodeRange.Void
        return NodeRange(self.start, self.end)

    def get_field_result_range(self) -> NodeRange:
        if self.is_removed or not self.has_separator:
            return NodeRange.Void
        return NodeRange(self.separator, False, self.end, False)

    def get_page_and_num_pages_bidi_embedding_level_source(self) -> bool:

        if self.start.font.bidi:
            return True

        if not self.format.general_formats.has_format(GeneralFormat.MergeFormat):
            return False

        inline = self.first_or_default_inline_node(self.old_result_nodes)
        if inline is not None:
            return inline.font.bidi
        return self.start.parent_paragraph.paragraph_format.bidi

    def get_update_stage(self) -> FieldUpdateStage:
        from aspose.words_foss.model.fields import fieldutil

        if fieldutil.requires_layout_document_on_update(self.type_):
            return FieldUpdateStage.DeferredUpdateLayout
        return FieldUpdateStage.MainLoop

    @property
    def is_removed(self) -> bool:
        if self.start.parent_node is None:
            return True

        if self.end.parent_node is None:
            return True

        # The field is considered as not removed if there is common start and end ancestor
        # (even if the common ancestor itself is removed), i.e. we can traverse from start to end.
        return self.start.get_topmost_ancestor() is not self.end.get_topmost_ancestor()

    @property
    def is_unlinkable(self) -> bool:
        if self.type_ in (
            FieldType.FieldIndexEntry,
            FieldType.FieldTOCEntry,
            FieldType.FieldRefDoc,
            FieldType.FieldEquation,
            FieldType.FieldSymbol,
            FieldType.FieldBarcode,
            FieldType.FieldFormCheckBox,
            FieldType.FieldTOAEntry,
            FieldType.FieldPrivate,
            FieldType.FieldAdvance,
            FieldType.FieldBidiOutline,
        ):
            return False
        return not self.is_removed

    @property
    def locale_id(self) -> int:
        code = self.field_code_cache
        return code.language_id_bi if code.bidi else code.language_id

    @locale_id.setter
    def locale_id(self, value: int) -> None:
        language = Language(value)
        if language == Language.LanguageNotSet or not localeclassifier.is_defined(language):
            raise ArgumentException("Not a valid LCID: " + str(value))

        code = self.field_code_cache
        if localeclassifier.is_arabic(value) or localeclassifier.is_hebrew(value):
            code.language_id_bi = value
            code.bidi = True
        else:
            code.language_id = value
            code.bidi = False

    def need_store_old_result_nodes(self) -> bool:
        from aspose.words_foss.model.fields import fieldutil

        if fieldutil.get_separator_presence(self.type_) == FieldSeparatorPresence.Never:
            return False

        if self.field_code_cache.has_parse_error:
            return False

        # At the moment there is only one case, when storing of the field result is necessary.
        # It is the format merging. But may be it would be useful in some other scenarios.
        return self.format.general_formats.has_format(GeneralFormat.MergeFormat)

    def notify_child_field_updated(self, argument: IFieldArgument) -> None:
        pass

    @property
    def old_result_nodes(self) -> list[Node]:
        return self._Field__old_result_nodes.range

    @property
    def result(self) -> str:
        return self.get_result(False)

    @result.setter
    def result(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")

        self.ensure_separator(False)
        self.store_old_result_nodes_if_needed()

        result_applier = self.build_result_applier(value)
        result_applier.apply_result()

        self.remove_stored_old_result_nodes()

    def store_old_result_nodes_if_needed(self) -> None:
        if self.need_store_old_result_nodes():
            self._Field__old_result_nodes = FieldOldResultNodeCollection.create(self)
        else:
            self._Field__old_result_nodes = None

        if self._Field__old_result_nodes is not None:
            separator = self.separator
            if separator is not None and separator.parent_paragraph is not None:
                self.old_result_start_paragraph = separator.parent_paragraph.clone(False)

            end = self.end
            if end is not None and end.parent_paragraph is not None:
                self.old_result_end_paragraph = end.parent_paragraph.clone(False)

    def to_string(self) -> str:
        return "{0}|{1}|{2}-{3}".format(
            self.type_.name,
            hash(self),
            self.start.get_node_id(),
            self.end.get_node_id(),
        )

    @property
    def type_(self) -> FieldType:
        return self.start.field_type

    @overload
    def update(self) -> None: ...
    @overload
    def update(self, ignoreMergeFormat: bool, /) -> None: ...
    def update(self, ignoreMergeFormat: bool = ..., /) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if ignoreMergeFormat is ...:
            ignoreMergeFormat = False

        if self.is_updating:
            raise InvalidOperationException("The field is being updated already.")

        merge_format = False
        if ignoreMergeFormat:
            merge_format = self.format.general_formats.has_format(GeneralFormat.MergeFormat)
            self.format.general_formats.add_or_remove(GeneralFormat.MergeFormat, False)

        # This update is performed with the topmost context.
        FieldUpdater.update_field(self)

        if ignoreMergeFormat:
            self.format.general_formats.add_or_remove(GeneralFormat.MergeFormat, merge_format)

    def update_core(self) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult

        value = self.updater.data_providers.get_value(self)
        if value is not None:
            return FieldUpdateActionApplyResult(self, value)
        return None


from inspect import getattr_static as _static

Field_partial_part_1.get_field_code = _api.keywords(_static(Field_partial_part_1, 'get_field_code'), False, [[], ['includeChildFieldCodes']])
Field_partial_part_1.update = _api.keywords(_static(Field_partial_part_1, 'update'), False, [[], ['ignoreMergeFormat']])
