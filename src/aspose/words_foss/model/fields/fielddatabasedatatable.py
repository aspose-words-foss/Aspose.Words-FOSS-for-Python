from __future__ import annotations

from typing import Any

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fielddatabasedatarow import FieldDatabaseDataRow
else:
    FieldDatabaseDataRow = _lazy_import(globals(), 'FieldDatabaseDataRow', 'aspose.words_foss.model.fields.fielddatabasedatarow', 'FieldDatabaseDataRow')


class FieldDatabaseDataTable:
    def __init__(self, *columnNames: str) -> None:
        self.__column_names: list[str] = list(columnNames)
        self.__rows: list[FieldDatabaseDataRow] = []

    @property
    def column_names(self) -> list[str]:
        return self.__column_names

    @staticmethod
    def create_from(dataTable: Any) -> FieldDatabaseDataTable:
        column_names: list[str] = [""] * len(dataTable.columns)
        for i in range(len(dataTable.columns)):
            column_names[i] = dataTable.columns[i].column_name

        result = FieldDatabaseDataTable(*column_names)

        for data_row in dataTable.rows:
            result.rows.append(FieldDatabaseDataRow.create_from(data_row))

        return result

    @property
    def rows(self) -> list[FieldDatabaseDataRow]:
        return self.__rows