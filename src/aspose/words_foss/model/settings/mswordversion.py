# generated from process group mswordversion
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MsWordVersion(IntEnum):

    WORD2000 = 0
    Word2000 = WORD2000
    WORD2002 = 1
    Word2002 = WORD2002
    WORD2003 = 2
    Word2003 = WORD2003
    WORD2007 = 3
    Word2007 = WORD2007
    WORD2010 = 4
    Word2010 = WORD2010
    WORD2013 = 5
    Word2013 = WORD2013
    WORD2016 = 6
    Word2016 = WORD2016
    WORD2019 = 7
    Word2019 = WORD2019

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MsWordVersion.name = _api.names({'WORD2000': 'Word2000', 'WORD2002': 'Word2002', 'WORD2003': 'Word2003', 'WORD2007': 'Word2007', 'WORD2010': 'Word2010', 'WORD2013': 'Word2013', 'WORD2016': 'Word2016', 'WORD2019': 'Word2019'})
