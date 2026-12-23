from typing import overload
from aspose.words_foss import _public_api as _api  # integrate_port public_api


class ChartMultilevelValue:
    @overload
    def __init__(self, level1: str, level2: str, level3: str, /) -> None: ...
    @overload
    def __init__(self, level1: str, level2: str, /) -> None: ...
    @overload
    def __init__(self, level1: str, /) -> None: ...
    def __init__(self, level1: str, level2: str = ..., level3: str = ..., /) -> None:
        self.__level_1 = level1
        self.__level_2 = None if level2 is ... else level2
        self.__level_3 = None if level3 is ... else level3

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        elif obj is self:
            return True
        elif type(obj) is not type(self):
            return False

        value = obj
        return (
            (value.level_1 == self.level_1)
            and (value.level_2 == self.level_2)
            and (value.level_3 == self.level_3)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = 0

        if self.__level_1 is not None:
            hash_value = (hash_value * 31 + hash(self.__level_1)) & 0xFFFFFFFF

        if self.__level_2 is not None:
            hash_value = (hash_value * 31 + hash(self.__level_2)) & 0xFFFFFFFF

        if self.__level_3 is not None:
            hash_value = (hash_value * 31 + hash(self.__level_3)) & 0xFFFFFFFF

        if hash_value >= 0x80000000:
            hash_value -= 0x100000000

        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def level_1(self) -> str:
        return self.__level_1

    @property
    def level_2(self) -> str:
        return self.__level_2

    @property
    def level_3(self) -> str:
        return self.__level_3

    level1 = level_1
    level2 = level_2
    level3 = level_3


from inspect import getattr_static as _static

ChartMultilevelValue.__init__ = _api.keywords(_static(ChartMultilevelValue, '__init__'), False, [['level1', 'level2', 'level3'], ['level1', 'level2'], ['level1']])
