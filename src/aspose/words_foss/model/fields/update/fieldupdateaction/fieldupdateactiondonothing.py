from __future__ import annotations
from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class FieldUpdateActionDoNothing(FieldUpdateAction):

    def __init__(self, field: Field) -> None:
        super().__init__(field)

    def perform(self) -> None:
        # Do nothing.
        pass