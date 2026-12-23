from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.document.warningstrings import NotSupportedTableDescription, NotSupportedTableTitle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.rw.ole.oleutil import get_ms_word_id
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    DocumentPostLoader = _lazy_import(globals(), 'DocumentPostLoader', 'aspose.words_foss.model.validation.documentpostloader', 'DocumentPostLoader')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    get_ms_word_id = _lazy_import(globals(), 'get_ms_word_id', 'aspose.words_foss.rw.ole.oleutil', 'get_ms_word_id')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DocumentValidator_partial_part_3:
    def check_iso_properties(self, table: Table) -> None:
        # Table.Title and Table.Description are supported only by ISO/IEC 29500 DOCX formats.
        # The properties are not taken directly from table to not affect styles by Table.FetchFirstRowAttr.
        # (The Table style is added into document styles if none yet after calling table.Title or table.Description.)
        if table.first_row is None:
            return

        table_pr = table.first_row.table_pr
        save_info = self._DocumentValidator__save_info
        if ((not stringutil.has_chars(table_pr.title)
                and not stringutil.has_chars(table_pr.description))
                or (not save_info.is_pre_iso_transitional_word_format()
                    and save_info.save_format != SaveFormat.Odt
                    and save_info.save_format != SaveFormat.Ott)):
            return

        if save_info.is_ooxml_format and not self.is_user_defined_compliance:
            # Enforce format to ISO.
            document = save_info.Document
            if document.compliance_info is None:
                document.compliance_info = OoxmlComplianceInfo()
            document.compliance_info.mark_as_iso_transitional()
        else:
            # Generate warnings.
            if stringutil.has_chars(table_pr.title):
                self.warn_of_unsupported_by_format(WarningType.DataLoss, NotSupportedTableTitle)
            if stringutil.has_chars(table_pr.description):
                self.warn_of_unsupported_by_format(WarningType.DataLoss, NotSupportedTableDescription)

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        self._DocumentValidator__field_validator.visit_field_end(fieldEnd)

        # WORDSNET-16333 Convert EQ field to OfficeMath if required.
        if fieldEnd.field_type == FieldType.FieldEquation:
            self._DocumentValidator__eq_field_converter.convert(fieldEnd.get_field())

        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        # Normally, OLE objects are shapes and not stored in fields in the model.
        # There are only a few cases where linked OLE objects are stored in a field.
        # Because these are linked objects only, add them to AllOleObjects.
        ole_object = fieldSeparator.ole_object
        if ole_object is not None:
            self._DocumentValidator__save_info.AllOleObjects[get_ms_word_id(ole_object)] = ole_object.data

        self._DocumentValidator__field_validator.visit_field_separator(fieldSeparator)
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        if fieldStart.field_type == FieldType.FieldHyperlink:
            self.force_showing_placeholder_if_needed()

        self._DocumentValidator__field_validator.visit_field_start(fieldStart)
        return VisitorAction.Continue

    def visit_form_field(self, formField: FormField) -> VisitorAction:
        self.force_showing_placeholder_if_needed()

        self._DocumentValidator__field_validator.visit_form_field(formField)

        return VisitorAction.Continue

    def visit_group_shape_end(self, groupShape: GroupShape) -> VisitorAction:
        return self._DocumentValidator__shape_validator.visit_group_shape_end(groupShape)

    def visit_group_shape_start(self, groupShape: GroupShape) -> VisitorAction:
        self._DocumentValidator__rsid_table.add(groupShape.run_pr.rsid_r)

        return self._DocumentValidator__shape_validator.visit_group_shape_start(
            groupShape, self._DocumentValidator__story_type_stack)

    def visit_office_math_end(self, officeMath: OfficeMath) -> VisitorAction:
        self._DocumentValidator__office_math_to_shape_converter.visit_office_math_end(officeMath, self)
        return self._DocumentValidator__math_validator.visit_office_math_end(officeMath)

    def visit_office_math_start(self, officeMath: OfficeMath) -> VisitorAction:
        result = self._DocumentValidator__office_math_to_shape_converter.visit_office_math_start(officeMath, self)
        # Only do validation of OfficeMath node if we didn't turn it into a shape.
        if result != VisitorAction.SkipThisNode:
            return self._DocumentValidator__math_validator.visit_office_math_start(officeMath)
        return result

    def visit_shape_end(self, shape: Shape) -> VisitorAction:
        result = self._DocumentValidator__shape_validator.visit_shape_end(shape)

        self._DocumentValidator__story_type_stack.pop(shape.story_type)
        return result

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        if shape.markup_language == ShapeMarkupLanguage.Dml:
            self.force_showing_placeholder_if_needed()

            # WORDSNET-24308 Update compliance to properly write required namespaces.
            if self._DocumentValidator__save_info.is_ooxml_format:
                if shape.run_pr.alternate_content is not None:
                    OoxmlComplianceInfo.mark_as_has_drawing_extensions(
                        self._DocumentValidator__save_info.Document)

        result = self._DocumentValidator__shape_validator.visit_shape_start(
            shape, self._DocumentValidator__story_type_stack)

        if result == VisitorAction.Continue:
            self._DocumentValidator__story_type_stack.push(shape.story_type)

        self._DocumentValidator__rsid_table.add(shape.run_pr.rsid_r)

        return result

    def visit_table_end(self, table: Table) -> VisitorAction:
        # Do not re-calculate table grid until adjacent tables are joined.
        result = VisitorAction.Continue
        combined_table = self._DocumentValidator__table_merger.join_adjacent_tables_discard_grids(table)
        if combined_table is not None:
            # WORDSNET-21630 Update table layout before direct attributes will be saved to "SysDirectAttrs".
            DocumentPostLoader.update_nested_table_grids(combined_table, self.nested_tables, False)

            # WORDSNET-5262 Expander should be invoked at table end to preserve any resilience corrections made (for example WORDSNET-905).
            table_formatting_expander = dictionaryextension.get_value_or_null(
                self._DocumentValidator__table_formatting_expanders, combined_table.document)

            if table_formatting_expander is not None:
                table_formatting_expander.expand(combined_table)

            # WORDSNET-20640 Validate vertical position of the table.
            # Note, Word does this for all legacy formats, except of RTF.
            save_info = self._DocumentValidator__save_info
            if save_info.is_legacy_format and (save_info.save_format != SaveFormat.Rtf):
                from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
                DocumentValidator.validate_table_vertical_position(combined_table)

            result = self._DocumentValidator__table_validator.visit_table_end(combined_table)

        return result

    def visit_table_start(self, table: Table) -> VisitorAction:
        self.check_iso_properties(table)

        table.fix_nested_table_layout()

        return self._DocumentValidator__table_validator.visit_table_start(table)

    @property
    def visits_deleted_nodes(self) -> bool:
        return False

    def warn_of_unsupported_settings(self, doc: DocumentBase) -> None:
        doc_pr = doc.doc_pr
        save_info = self._DocumentValidator__save_info
        save_format = save_info.save_format

        # [MS-DOCX] settings
        if save_info.is_pre_iso_transitional_word_format():
            if doc_pr.DiscardImageEditingData:
                self.warn_of_unsupported_setting("discardImageEditingData")

            if doc_pr.DefaultImageDpi > 0:
                self.warn_of_unsupported_setting("defaultImageDpi")

            if doc_pr.ChartTrackingRefBased:
                self.warn_of_unsupported_setting("chartTrackingRefBased")

            if stringutil.has_chars(doc_pr.DocumentSetId):
                self.warn_of_unsupported_setting("w15:docId")

            if stringutil.has_chars(doc_pr.DocId):
                self.warn_of_unsupported_setting("w14:docId")

        if save_format == SaveFormat.WordML:
            if doc_pr.DoNotAutoCompressPictures:
                self.warn_of_unsupported_setting("doNotAutoCompressPictures")

            if doc_pr.RemoveDateAndTime:
                self.warn_of_unsupported_setting("removeDateAndTime")
        elif save_format == SaveFormat.Rtf:
            if doc_pr.DoNotAutoCompressPictures:
                self.warn_of_unsupported_setting_by_aw("doNotAutoCompressPictures")

            if doc_pr.RemoveDateAndTime:
                self.warn_of_unsupported_setting_by_aw("removeDateAndTime")

        if save_info.is_legacy_format:
            if doc_pr.UpdateFields:
                self.warn_of_unsupported_setting("updateFields")

            if doc_pr.ForceUpgrade:
                self.warn_of_unsupported_setting("forceUpgrade")