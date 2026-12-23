class HtmlOptionElementInfo:
    def __init__(self, text: str, value: str, isSelected: bool) -> None:
        self.__text: str = text
        self.__value: str = value
        self.__is_selected: bool = isSelected

    @property
    def is_selected(self) -> bool:
        return self.__is_selected

    @is_selected.setter
    def is_selected(self, value: bool) -> None:
        self.__is_selected = value

    @property
    def text(self) -> str:
        return self.__text

    @text.setter
    def text(self, value: str) -> None:
        self.__text = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value