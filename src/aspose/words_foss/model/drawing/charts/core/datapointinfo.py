class DataPointInfo:
    def __init__(self, index: int, valueIndex: int, valueLevel: int, isPointReferencedByOtherValues: bool) -> None:
        self.__index = index
        self.__value_index = valueIndex
        self.__value_level = valueLevel
        self.__is_point_referenced_by_other_values = isPointReferencedByOtherValues

    @property
    def index(self) -> int:
        return self.__index

    @property
    def is_point_referenced_by_other_values(self) -> bool:
        return self.__is_point_referenced_by_other_values

    @property
    def value_index(self) -> int:
        return self.__value_index

    @value_index.setter
    def value_index(self, value: int) -> None:
        self.__value_index = value

    @property
    def value_level(self) -> int:
        return self.__value_level