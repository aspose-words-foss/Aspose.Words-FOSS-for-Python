class HtmlParsedDoctypeId:
    def __init__(self, value: str, correct: bool) -> None:
        self.__value: str = value
        self.__correct: bool = correct

    @property
    def correct(self) -> bool:
        return self.__correct

    @property
    def value(self) -> str:
        return self.__value