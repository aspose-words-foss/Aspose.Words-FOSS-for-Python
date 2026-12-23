from __future__ import annotations

from bitmiracle_libtiff import TiffErrorHandler
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from bitmiracle_libtiff import Tiff


class TiffDummyErrorHandler(TiffErrorHandler):
    def error_handler(self, tif: Tiff, method: str, format: str, *args: object) -> None:
        pass

    def error_handler_ext(self, tif: Tiff, clientData: object, method: str, format: str, *args: object) -> None:
        pass

    def warning_handler(self, tif: Tiff, method: str, format: str, *args: object) -> None:
        pass

    def warning_handler_ext(self, tif: Tiff, clientData: object, method: str, format: str, *args: object) -> None:
        pass