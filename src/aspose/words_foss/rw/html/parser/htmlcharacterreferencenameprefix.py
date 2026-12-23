

class HtmlCharacterReferenceNamePrefix:
    def __init__(self) -> None:
        self.__characters: str = ""
        self.__is_final: bool = True

    @property
    def characters(self) -> str:
        return self.__characters

    @characters.setter
    def characters(self, value: str) -> None:
        self.__characters = value

    @property
    def is_final(self) -> bool:
        return self.__is_final

    @is_final.setter
    def is_final(self, value: bool) -> None:
        self.__is_final = value