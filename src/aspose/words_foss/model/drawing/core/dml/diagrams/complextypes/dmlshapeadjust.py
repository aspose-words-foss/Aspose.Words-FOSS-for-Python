class DmlShapeAdjust:
    def __init__(self) -> None:
        self.__handle_index: int = 0
        self.__value: float = 0.0

    @property
    def handle_index(self) -> int:
        return self.__handle_index

    @handle_index.setter
    def handle_index(self, value: int) -> None:
        self.__handle_index = value

    @property
    def value(self) -> float:
        return self.__value

    @value.setter
    def value(self, value: float) -> None:
        self.__value = value