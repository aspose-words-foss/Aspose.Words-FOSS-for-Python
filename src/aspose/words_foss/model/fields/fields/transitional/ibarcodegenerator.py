from __future__ import annotations
import typing
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.transitional.barcodeparameters import BarcodeParameters


class IBarcodeGenerator(ABC):
    @abstractmethod
    def get_barcode_image(self, parameters: BarcodeParameters) -> typing.IO[bytes]:
        raise NotImplementedError

    @abstractmethod
    def get_old_barcode_image(self, parameters: BarcodeParameters) -> typing.IO[bytes]:
        raise NotImplementedError