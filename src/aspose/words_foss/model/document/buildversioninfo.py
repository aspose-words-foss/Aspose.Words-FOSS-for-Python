from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.assemblyconstants import AssemblyConstants
else:
    AssemblyConstants = _lazy_import(globals(), 'AssemblyConstants', 'aspose.words_foss.assemblyconstants', 'AssemblyConstants')


def product() -> str:
    return AssemblyConstants.Product


def version() -> str:
    return AssemblyConstants.Version