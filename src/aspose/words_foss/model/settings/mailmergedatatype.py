# generated from process group mailmergedatatype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MailMergeDataType(IntEnum):

    NONE = -1
    None_ = NONE
    TEXT_FILE = 0
    TextFile = TEXT_FILE
    DATABASE = 1
    Database = DATABASE
    SPREADSHEET = 2
    Spreadsheet = SPREADSHEET
    QUERY = 3
    Query = QUERY
    ODBC = 4
    Odbc = ODBC
    NATIVE = 5
    Native = NATIVE
    DEFAULT = -1
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MailMergeDataType.name = _api.names({'DATABASE': 'Database', 'DEFAULT': 'Default', 'NATIVE': 'Native', 'NONE': 'None_', 'ODBC': 'Odbc', 'QUERY': 'Query', 'SPREADSHEET': 'Spreadsheet', 'TEXT_FILE': 'TextFile'})
