from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.saving.saveoptions import SaveOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class WordML2003SaveOptions(SaveOptions):

    @property
    def save_format(self) -> SaveFormat:
        return SaveFormat.WordML

    @save_format.setter
    def save_format(self, value: SaveFormat) -> None:
        if value != SaveFormat.WordML:
            raise ArgumentException("An invalid SaveFormat for this options type was chosen.")