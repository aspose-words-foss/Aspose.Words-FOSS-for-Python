from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import systempal
else:
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')


def fetch_resource_stream(fullResourceName: str) -> typing.IO[bytes]:
    from aspose.words_foss.model.document.document import Document
    return systempal.fetch_resource_stream(fullResourceName, Document)