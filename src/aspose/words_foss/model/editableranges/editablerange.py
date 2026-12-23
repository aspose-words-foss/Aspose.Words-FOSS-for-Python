from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangefinder import EditableRangeFinder
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.editableranges.editortype import EditorType
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    EditableRangeFinder = _lazy_import(globals(), 'EditableRangeFinder', 'aspose.words_foss.model.editableranges.editablerangefinder', 'EditableRangeFinder')
    EditorType = _lazy_import(globals(), 'EditorType', 'aspose.words_foss.model.editableranges.editortype', 'EditorType')


class EditableRange:
    def __init__(self, editableRangeStart: EditableRangeStart) -> None:
        if editableRangeStart is None:
            raise ArgumentNullException("editableRangeStart")
        self.__editable_range_start: EditableRangeStart = editableRangeStart
        self.__editable_range_end: EditableRangeEnd = None

    @property
    def editable_range_end(self) -> EditableRangeEnd:
        if self.__editable_range_end is None:
            self.__editable_range_end = EditableRangeFinder.find_editable_range_end(
                self.__editable_range_start.document, self.id)
        return self.__editable_range_end

    @property
    def editable_range_start(self) -> EditableRangeStart:
        return self.__editable_range_start

    @property
    def editor_group(self) -> EditorType:
        return self.__editable_range_start.editor_group

    @editor_group.setter
    def editor_group(self, value: EditorType) -> None:
        self.__editable_range_start.editor_group = value
        self.__editable_range_start.single_user = ""

    @property
    def id(self) -> int:
        return self.__editable_range_start.id

    def remove(self) -> None:
        self.__editable_range_start.remove()
        self.editable_range_end.remove()

    @property
    def single_user(self) -> str:
        return self.__editable_range_start.single_user

    @single_user.setter
    def single_user(self, value: str) -> None:
        self.__editable_range_start.single_user = value
        self.__editable_range_start.editor_group = EditorType.Unspecified


from inspect import getattr_static as _static

EditableRange.__init__ = _api.keywords(_static(EditableRange, '__init__'), False, [['editableRangeStart']])
