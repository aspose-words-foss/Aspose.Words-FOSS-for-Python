class DmlConnection:
    def __init__(self) -> None:
        self.__id: int = 0
        self.__idx: int = 0

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def index(self) -> int:
        return self.__idx

    @index.setter
    def index(self, value: int) -> None:
        self.__idx = value