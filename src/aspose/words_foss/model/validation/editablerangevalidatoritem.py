from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart


class EditableRangeValidatorItem:
    def __init__(self) -> None:
        self.EditableRangeStart: EditableRangeStart = None
        self.EditableRangeEnd: EditableRangeEnd = None
        self.NewId: int = 0

    @property
    def has_end(self) -> bool:
        return self.EditableRangeEnd is not None

    @property
    def has_start(self) -> bool:
        return self.EditableRangeStart is not None

    def remove_editable_range(self) -> None:
        if self.EditableRangeStart is not None:
            if self.EditableRangeStart.parent_node is not None:
                self.EditableRangeStart.remove()
            self.EditableRangeStart = None

        if self.EditableRangeEnd is not None:
            if self.EditableRangeEnd.parent_node is not None:
                self.EditableRangeEnd.remove()
            self.EditableRangeEnd = None

    def set_new_id(self) -> None:
        if self.EditableRangeStart is not None:
            self.EditableRangeStart.id = self.NewId
        if self.EditableRangeEnd is not None:
            self.EditableRangeEnd.id = self.NewId