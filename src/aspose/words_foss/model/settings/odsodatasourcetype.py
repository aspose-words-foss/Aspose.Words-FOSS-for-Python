# generated from process group odsodatasourcetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OdsoDataSourceType(IntEnum):

    TEXT = 0
    Text = TEXT
    DATABASE = 1
    Database = DATABASE
    ADDRESS_BOOK = 2
    AddressBook = ADDRESS_BOOK
    DOCUMENT1 = 3
    Document1 = DOCUMENT1
    DOCUMENT2 = 4
    Document2 = DOCUMENT2
    NATIVE = 5
    Native = NATIVE
    EMAIL = 6
    Email = EMAIL
    NONE = 7
    None_ = NONE
    LEGACY = 8
    Legacy = LEGACY
    MASTER = 9
    Master = MASTER
    DEFAULT = 7
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OdsoDataSourceType.name = _api.names({'ADDRESS_BOOK': 'AddressBook', 'DATABASE': 'Database', 'DEFAULT': 'Default', 'DOCUMENT1': 'Document1', 'DOCUMENT2': 'Document2', 'EMAIL': 'Email', 'LEGACY': 'Legacy', 'MASTER': 'Master', 'NATIVE': 'Native', 'NONE': 'None_', 'TEXT': 'Text'})
