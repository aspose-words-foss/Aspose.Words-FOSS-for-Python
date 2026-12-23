# generated from process group webextensionstoretype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WebExtensionStoreType(IntEnum):

    SP_CATALOG = 0
    SPCatalog = SP_CATALOG
    OMEX = 1
    SP_APP = 2
    SPApp = SP_APP
    EXCHANGE = 3
    Exchange = EXCHANGE
    FILE_SYSTEM = 4
    FileSystem = FILE_SYSTEM
    REGISTRY = 5
    Registry = REGISTRY
    EX_CATALOG = 6
    ExCatalog = EX_CATALOG
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WebExtensionStoreType.name = _api.names({'DEFAULT': 'Default', 'EX_CATALOG': 'ExCatalog', 'EXCHANGE': 'Exchange', 'FILE_SYSTEM': 'FileSystem', 'REGISTRY': 'Registry', 'SP_APP': 'SPApp', 'SP_CATALOG': 'SPCatalog'})
