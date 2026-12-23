from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.fields.field import Field
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')


class FieldContext:
    def __init__(self, field: Field) -> None:
        self.__field = field

    def document_contains_bookmark(self, bookmarkName: str) -> bool:
        # SPEED Get a bookmark from a cache.
        return fieldutil.get_cached_bookmark(self.__field, bookmarkName) is not None

    @property
    def field(self) -> Field:
        return self.__field

    @property
    def parent_cell(self) -> Cell:
        return self.__field.start.get_ancestor(NodeType.Cell)

    @property
    def parent_table(self) -> Table:
        cell = self.parent_cell
        return None if cell is None else cell.parent_table