from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.references.cellposition import CellPosition


class ICellRange(ABC):
    @property
    @abstractmethod
    def always_evaluate_cell_text(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def empty_cell_value(self) -> Constant:
        raise NotImplementedError

    @property
    @abstractmethod
    def end(self) -> "CellPosition":
        raise NotImplementedError

    @property
    @abstractmethod
    def is_one_cell(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_rectangular(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def start(self) -> "CellPosition":
        raise NotImplementedError