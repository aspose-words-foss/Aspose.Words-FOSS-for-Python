from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.tables.table import Table
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseformatattributes import FieldDatabaseFormatAttributes
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabasetableformat import FieldDatabaseTableFormat
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseutils import FieldDatabaseUtils
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldresult.noderangefieldresult import NodeRangeFieldResult
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldDatabaseFormatAttributes = _lazy_import(globals(), 'FieldDatabaseFormatAttributes', 'aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseformatattributes', 'FieldDatabaseFormatAttributes')
    FieldDatabaseTableFormat = _lazy_import(globals(), 'FieldDatabaseTableFormat', 'aspose.words_foss.model.fields.fields.mailmerge.fielddatabasetableformat', 'FieldDatabaseTableFormat')
    FieldDatabaseUtils = _lazy_import(globals(), 'FieldDatabaseUtils', 'aspose.words_foss.model.fields.fields.mailmerge.fielddatabaseutils', 'FieldDatabaseUtils')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRangeFieldResult = _lazy_import(globals(), 'NodeRangeFieldResult', 'aspose.words_foss.model.fields.fieldresult.noderangefieldresult', 'NodeRangeFieldResult')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fielddatabasedatarow import FieldDatabaseDataRow
    from aspose.words_foss.model.fields.fielddatabasedatatable import FieldDatabaseDataTable
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.styles.tablestyle import TableStyle


class FieldDatabase_partial_part_1:
    def build_table(self, dataTable: FieldDatabaseDataTable) -> Table:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        dataTable = self.trim_records(dataTable)
        if len(dataTable.rows) == 0:
            return None

        table = Table(self.document)

        if self.insert_headings:
            FieldDatabase.insert_heading_row(dataTable, table)

        for row in dataTable.rows:
            FieldDatabase.insert_data_row(row, table)

        self.format_table(table)

        return table

    @property
    def connection(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__connection_switch
        )

    @connection.setter
    def connection(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch(
            FieldDatabase._FieldDatabase__connection_switch, value
        )

    @property
    def file_name(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__file_name_switch
        )

    @file_name.setter
    def file_name(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch(
            FieldDatabase._FieldDatabase__file_name_switch, value
        )

    @property
    def first_record(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__first_record_switch
        )

    @first_record.setter
    def first_record(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch_as_int_32(
            FieldDatabase._FieldDatabase__first_record_switch, value
        )

    @property
    def format_attributes(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__format_attributes_switch
        )

    @format_attributes.setter
    def format_attributes(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch_as_int_32(
            FieldDatabase._FieldDatabase__format_attributes_switch, value
        )

    @property
    def format_attributes_core(self) -> FieldDatabaseFormatAttributes:
        format_attributes = formatterpal.try_parse_int(self.format_attributes)
        if format_attributes == -2147483648:
            return FieldDatabaseFormatAttributes.None_
        return FieldDatabaseFormatAttributes(format_attributes)

    def format_table(self, table: Table) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        table_format = self.table_format_core
        attributes = self.format_attributes_core

        style = None
        if attributes != FieldDatabaseFormatAttributes.None_:
            style_map = FieldDatabase._FieldDatabase__table_format_to_style_map
            if table_format in style_map:
                style_identifier = style_map[table_format]
                style = self.document.styles.get_by_sti(style_identifier, True)

        FieldDatabase.FieldDatabaseTableStyleApplier.apply(
            table, style, table_format, attributes
        )

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        if (
            switchName == FieldDatabase._FieldDatabase__insert_headings_switch
            or switchName == FieldDatabase._FieldDatabase__insert_once_on_mail_merge_switch
        ):
            return FieldSwitchType.Flag
        if (
            switchName == FieldDatabase._FieldDatabase__format_attributes_switch
            or switchName == FieldDatabase._FieldDatabase__connection_switch
            or switchName == FieldDatabase._FieldDatabase__file_name_switch
            or switchName == FieldDatabase._FieldDatabase__first_record_switch
            or switchName == FieldDatabase._FieldDatabase__table_format_switch
            or switchName == FieldDatabase._FieldDatabase__query_switch
            or switchName == FieldDatabase._FieldDatabase__last_record_switch
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @staticmethod
    def insert_data_row(row: FieldDatabaseDataRow, table: Table) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        FieldDatabase.insert_row(table, row.values)

    @staticmethod
    def insert_heading_row(dataTable: FieldDatabaseDataTable, table: Table) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        FieldDatabase.insert_row(table, dataTable.column_names)

    @property
    def insert_headings(self) -> bool:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.has_switch(
            FieldDatabase._FieldDatabase__insert_headings_switch
        )

    @insert_headings.setter
    def insert_headings(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch(
            FieldDatabase._FieldDatabase__insert_headings_switch, value
        )

    @property
    def insert_once_on_mail_merge(self) -> bool:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.has_switch(
            FieldDatabase._FieldDatabase__insert_once_on_mail_merge_switch
        )

    @insert_once_on_mail_merge.setter
    def insert_once_on_mail_merge(self, value: bool) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch(
            FieldDatabase._FieldDatabase__insert_once_on_mail_merge_switch, value
        )

    @staticmethod
    def insert_row(table: Table, cellTexts: list[str]) -> None:
        row = Row(table.document)
        table.rows.add(row)
        for cellText in cellTexts:
            cell = Cell(table.document)
            row.cells.add(cell)
            paragraph = Paragraph(cell.document)
            cell.paragraphs.add(paragraph)
            paragraph.runs.add(
                Run(cell.document, cellText if cellText is not None else "")
            )

    @property
    def last_record(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__last_record_switch
        )

    @last_record.setter
    def last_record(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch_as_int_32(
            FieldDatabase._FieldDatabase__last_record_switch, value
        )

    @property
    def query(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__query_switch
        )

    @query.setter
    def query(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch(
            FieldDatabase._FieldDatabase__query_switch, value
        )

    @property
    def table_format(self) -> str:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        return self.field_code_cache.get_switch_argument_as_string(
            FieldDatabase._FieldDatabase__table_format_switch
        )

    @table_format.setter
    def table_format(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase

        self.field_code_cache.set_switch_as_int_32(
            FieldDatabase._FieldDatabase__table_format_switch, value
        )

    @property
    def table_format_core(self) -> FieldDatabaseTableFormat:
        table_format = formatterpal.try_parse_int(self.table_format)
        if table_format == -2147483648:
            return FieldDatabaseTableFormat.None_
        return FieldDatabaseTableFormat(table_format)

    def trim_records(self, dataTable: FieldDatabaseDataTable) -> FieldDatabaseDataTable:
        first_record = formatterpal.try_parse_int(self.first_record)
        last_record = formatterpal.try_parse_int(self.last_record)
        return FieldDatabaseUtils.trim_records(dataTable, first_record, last_record)

    def update_core(self) -> FieldUpdateAction:
        provider = self.fetch_document().field_options.field_database_provider
        if provider is None:
            return None

        query_result = provider.get_query_result(
            self.file_name, self.connection, self.query, self
        )

        if query_result is None:
            return FieldUpdateActionInsertErrorMessage(
                self, "Error! Cannot open data source."
            )

        table = self.build_table(query_result)
        if table is not None:
            return FieldUpdateActionApplyResult(
                self, NodeRangeFieldResult(NodeRange(table, table)), False
            )
        return FieldUpdateActionApplyResult(self, "")