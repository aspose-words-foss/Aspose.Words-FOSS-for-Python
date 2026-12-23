from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common import randomutil
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')


class UniqueIdManager:
    def __init__(self) -> None:
        self.__used_ids: HashSetGeneric[int] = HashSetGeneric()

    def add_unique_id(self, id: int) -> int:
        result = id

        if not self.__used_ids.add(id):
            result = self.add_unique_id(self.generate_integer())

        return result

    @staticmethod
    def generate_integer() -> int:
        # andrnosk: WORDSNET-7613 Return only positive values, because for example MS Word 2010 does not allow negative ID for DrawingML.
        code = randomutil.guid_hash_code(randomutil.new_guid()) & 0xFFFFFFFF
        if code >= 0x80000000:
            code -= 0x100000000
        return abs(code)

    def get_unique_id(self) -> int:
        return self.add_unique_id(self.generate_integer())