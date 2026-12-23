class DmlParameter:
    def __init__(self) -> None:
        self.__type: str = None
        self.__value: str = None

    @property
    def type_(self) -> str:
        return self.__type

    @type_.setter
    def type_(self, value: str) -> None:
        self.__type = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value