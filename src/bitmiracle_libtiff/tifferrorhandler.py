from __future__ import annotations

import sys
from collections.abc import Sequence
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from bitmiracle_libtiff.tiff import Tiff


class TiffErrorHandler:
    """Receiver of the messages LibTiff.NET gives to its error handler.

    The ported project derives from this class and overrides the four methods, so the
    package calls them positionally: ``args`` is one sequence parameter, not ``*args``.
    For each message the plain method is called first, then its ``_ext`` twin; ``format``
    is the finished text and ``args`` is an empty tuple.

    By default the plain methods write ``method: format`` to ``sys.stderr`` and the
    ``_ext`` methods do nothing, so a message reaches the console once.
    """

    def error_handler(self, tif: Tiff | None, method: str, format: str, args: Sequence[Any]) -> None:
        print(f"{method}: {format}", file=sys.stderr)

    def error_handler_ext(
        self, tif: Tiff | None, client_data: Any, method: str, format: str, args: Sequence[Any]
    ) -> None:
        return None

    def warning_handler(self, tif: Tiff | None, method: str, format: str, args: Sequence[Any]) -> None:
        print(f"{method}: {format}", file=sys.stderr)

    def warning_handler_ext(
        self, tif: Tiff | None, client_data: Any, method: str, format: str, args: Sequence[Any]
    ) -> None:
        return None
