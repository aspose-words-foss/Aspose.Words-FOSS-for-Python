from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fielddatabasedatatable import FieldDatabaseDataTable

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.mailmerge.fielddatabase import FieldDatabase


class IFieldDatabaseProvider(ABC):
    @abstractmethod
    def get_query_result(self, fileName: str, connection: str, query: str, field: "FieldDatabase") -> FieldDatabaseDataTable:
        raise NotImplementedError