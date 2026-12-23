from __future__ import annotations

from typing import Any


class FieldDatabaseDataRow:
    def __init__(self, *values: str) -> None:
        self.__values: list[str] = list(values)

    @staticmethod
    def create_from(dataRow: Any) -> FieldDatabaseDataRow:
        values: list[str] = []
        for value in dataRow.ItemArray:
            values.append(
                ""
                if value is None or type(value).__name__ == "DBNull"
                else str(value)
            )
        return FieldDatabaseDataRow(*values)

    @property
    def values(self) -> list[str]:
        return self.__values