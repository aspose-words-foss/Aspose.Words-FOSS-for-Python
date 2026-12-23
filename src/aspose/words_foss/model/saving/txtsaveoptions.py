from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.saving.txtsaveoptionsbase import TxtSaveOptionsBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.txtlistindentation import TxtListIndentation
    from aspose.words_foss.model.saving.txtofficemathexportmode import TxtOfficeMathExportMode
    from dotnet.exceptions import ArgumentException
else:
    TxtListIndentation = _lazy_import(globals(), 'TxtListIndentation', 'aspose.words_foss.model.saving.txtlistindentation', 'TxtListIndentation')
    TxtOfficeMathExportMode = _lazy_import(globals(), 'TxtOfficeMathExportMode', 'aspose.words_foss.model.saving.txtofficemathexportmode', 'TxtOfficeMathExportMode')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class TxtSaveOptions(TxtSaveOptionsBase):
    def __init__(self) -> None:
        super().__init__()
        self.__list_indentation: TxtListIndentation = TxtListIndentation()
        self.__add_bidi_marks: bool = False
        self.__max_characters_per_line: int = 0
        self.__office_math_export_mode: TxtOfficeMathExportMode = TxtOfficeMathExportMode(0)
        self.__preserve_table_layout: bool = False
        self.__simplify_list_labels: bool = False

    @property
    def add_bidi_marks(self) -> bool:
        return self.__add_bidi_marks

    @add_bidi_marks.setter
    def add_bidi_marks(self, value: bool) -> None:
        self.__add_bidi_marks = value

    @property
    def list_indentation(self) -> TxtListIndentation:
        return self.__list_indentation

    @property
    def max_characters_per_line(self) -> int:
        return self.__max_characters_per_line

    @max_characters_per_line.setter
    def max_characters_per_line(self, value: int) -> None:
        self.__max_characters_per_line = value

    @property
    def office_math_export_mode(self) -> TxtOfficeMathExportMode:
        return self.__office_math_export_mode

    @office_math_export_mode.setter
    def office_math_export_mode(self, value: TxtOfficeMathExportMode) -> None:
        self.__office_math_export_mode = value

    @property
    def preserve_table_layout(self) -> bool:
        return self.__preserve_table_layout

    @preserve_table_layout.setter
    def preserve_table_layout(self, value: bool) -> None:
        self.__preserve_table_layout = value

    @property
    def save_format(self) -> SaveFormat:
        return SaveFormat.Text

    @save_format.setter
    def save_format(self, value: SaveFormat) -> None:
        if value != SaveFormat.Text:
            raise ArgumentException("An invalid SaveFormat for this options type was chosen.")

    @property
    def simplify_list_labels(self) -> bool:
        return self.__simplify_list_labels

    @simplify_list_labels.setter
    def simplify_list_labels(self, value: bool) -> None:
        self.__simplify_list_labels = value