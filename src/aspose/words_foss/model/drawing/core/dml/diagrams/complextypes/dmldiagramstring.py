class DmlDiagramString:
    def __init__(self) -> None:
        self.__lang: str = ""
        self.__value: str = ""

    @property
    def language(self) -> str:
        return self.__lang

    @language.setter
    def language(self, value: str) -> None:
        self.__lang = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value