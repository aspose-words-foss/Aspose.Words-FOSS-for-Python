class LastParagraphSearchResult:
    def __init__(self) -> None:
        self.__result = None

    @property
    def result(self) -> "Paragraph":
        return self.__result

    @result.setter
    def result(self, value: "Paragraph") -> None:
        self.__result = value